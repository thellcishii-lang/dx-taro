#!/usr/bin/env python3
"""お母さんのライスカレー 全国市町村店ページ生成。

tools/municipalities.csv の全市町村について
curry/<pref-slug>/<city-slug>/index.html を生成し、
curry/index.html（都道府県一覧）、curry/<pref-slug>/index.html、
sitemap.xml の curry エントリを更新する。
店名は「お母さんのライスカレー〇〇店」（〇〇は市町村名から市/町/村/区を落とした形。例: 川越市→川越店）。
共有CSS/JSは curry/assets/、画像は /base/assets/ を共用する。
町ごとに中身が変わるよう、地元の具材・店の場所の言い回し・
リード文・お客さんの声・営業時間などを市町村コードで決定的に変える。
"""
import csv
import hashlib
import html
import os
import re
import urllib.parse
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "tools", "municipalities.csv")
OUT = os.path.join(ROOT, "curry")
SITE = "https://dx-taro.com"
GTM = "GTM-MV2Q72HJ"

# 地方ごとの地元の具材（今日の鍋に入る地場もの）
REGION_INGREDIENTS = {
    "北海道": [("じゃがいも", "男爵とキタアカリ。ほくほく感が違います"), ("玉ねぎ", "北見の大地で育った甘い玉ねぎ"), ("にんじん", "色の濃い、甘みにんじん"), ("とうもろこし", "夏は甘さが鍋に溶けます")],
    "東北": [("ねぎ", "鍋の季節に欠かせない太ねぎ"), ("白菜", "霜に当たって甘くなった白菜"), ("りんご", "すりおろして少しだけ。家の味になります"), ("じゃがいも", "煮崩れしにくい、しっかりした芋")],
    "関東": [("葉付き大根", "朝掘り。カレーにも合うんです"), ("ほうれん草", "根元の赤い甘いやつ"), ("ねぎ", "焼いても鍋でも主役級"), ("小松菜", "シャキッと新鮮な地場もの")],
    "中部": [("白菜", "鍋に、漬物に。冬の主役"), ("レタス", "付け合わせに朝採りのシャキシャキ"), ("にんじん", "高原の寒暖差が甘さを育てます"), ("玉ねぎ", "じっくり炒めると甘さが出ます")],
    "近畿": [("九条ねぎ", "香りの良さは別格です"), ("水菜", "付け合わせにさっぱりと"), ("たけのこ", "春の知らせ。鍋に入れると食感が楽しい"), ("玉ねぎ", "淡路の甘い玉ねぎ")],
    "中国": [("レモン", "食後の水に一絞り。瀬戸内の香り"), ("白菜", "甘みのある冬白菜"), ("ねぎ", "薬味から鍋まで万能"), ("じゃがいも", "ほくほくの地場もの")],
    "四国": [("なす", "艶々。揚げてトッピングに"), ("ゆず", "香りが立つ、冬の名脇役"), ("さつまいも", "ねっとり甘い鳴門の味"), ("にんじん", "色の濃い、甘みにんじん")],
    "九州・沖縄": [("さつまいも", "紅はるかの甘さは格別"), ("ゴーヤー", "夏の付け合わせに。苦みがクセになります"), ("玉ねぎ", "甘みの強い玉"), ("にんじん", "甘みにんじん")],
}
# 店の場所の言い回し（町ごとに変える）
SCENES = [
    "{city}の商店街の角",
    "{city}駅前の通り沿い",
    "{city}の市場通りの真ん中",
    "{city}の路地を入ったところ",
    "{city}のバス停の目の前",
    "{city}の昔ながらの商店街",
]
LEADS = [
    "隠し味なし、裏技なし、シェフもなし。市販のルーを、箱の裏に書いてある通りに作るだけ。それが、{short}店の自慢です。",
    "{city}で暮らす人の台所みたいなカレー屋です。ルーは日替わり、看板で発表。ワンコインでお腹いっぱいどうぞ。",
    "普通のカレーを、普通に作って、ワンコイン。{city}の今日のお昼は、ここで決まりです。",
    "「今日のルーは何？」と聞かれたら、看板を見てください。{short}店の楽しみは、日替わりのルーです。",
    "高い材料を使えば美味しくなるのは当たり前。普通の材料で、普通に美味しいのが一番むずかしい。{short}店は毎日、真剣に普通です。",
    "学校帰りの子も、仕事帰りの人も。{city}で「ただいま」と言えるカレー屋を目指しています。",
]
LOCAL_TEXT = [
    "{pref}{city}の季節は、鍋の中身で分かります。地場のものは地場で。{ingredient}をはじめ、その時期いちばん旨いものを具に使います。",
    "{city}のまわりで育った野菜は、鮮度が違います。{ingredient}など、{region}の恵みを中心に、今日の鍋を仕込みます。",
    "遠くから運ぶより、近くで採れたものを。{pref}{short}店では{ingredient}といった地元の味を大切にしています。",
    "{city}の台所は、季節で献立が決まります。{ingredient}の時期は短いからこそ、鍋に出たら即お知らせします。",
    "畑から鍋までが短いのが地場の強み。{pref}の{ingredient}は、採れたての香りがそのまま残っています。",
]
VOICES = [
    ("常連さん", "週に3回は来ます。火曜のジャワカレーが一番好きで、とんかつをのせるのが自分の決まりです。"),
    ("お子さん連れのお母さん", "土曜の甘口の日は、子どもが自分のお小遣いで払えるのがうれしい。おまけのゼリーに大喜びです。"),
    ("近くの会社員", "ワンコインでこの量は助かります。麦茶おかわり自由なのも、夏は本当にありがたい。"),
    ("学生さん", "大盛りにしても600円。テスト期間の昼ごはんは、だいたいここです。"),
    ("商店街のお店の人", "お母さんたちの声が聞こえると、商店街が元気になります。看板の字も上手なんですよ。"),
    ("初めて来た人", "普通のカレーって、こんなに美味しかったっけ、と思いました。家の味を思い出します。"),
    ("年配のお客さん", "辛すぎず、量もちょうどいい。福神漬け大盛り無料なのも、昔の食堂みたいで懐かしい。"),
    ("カレーうどん目当ての人", "冬のカレーうどんが楽しみで。どろっとしたルーにうどんが絡んで、たまりません。"),
]
TOPPING_REC = [
    ("とんかつ +250円", "注文を受けてから揚げます。出来上がりはカツカレー。サクッという音まで、ごちそうです。"),
    ("唐揚げ（3個） +200円", "揚げたてをのせます。子どもに人気のトッピングです。"),
    ("とろけるチーズ +120円", "熱いルーの上でとろけます。辛い日の味方です。"),
    ("ゆで卵 +80円", "普通のゆで卵。でも、それがいいんです。"),
    ("コロッケ +130円", "ほくほくのコロッケを崩しながら食べるのが通の食べ方。"),
    ("ウインナー（2本） +150円", "パリッとした食感が、カレーに合います。"),
]
FRAMES = [
    ("4030f83a8797b23a.webp", "写真：昭和な台所の大きな鍋で、具がゴロゴロ入ったカレーが湯気を立てて煮えている",
     "STEP 1 / 5", "まず、大きな鍋でコトコト。", "じゃがいも・にんじん・玉ねぎ・お肉。具は普通の大きさで、弱火でゆっくり煮込みます。"),
    ("eaff22c01b78b1a3.webp", "写真：煮えた野菜の鍋に、家庭用8個入りトレーのルーを1個取り出して入れるところ",
     "STEP 2 / 5", "ルーは、市販のものをそのまま。", "箱の裏に書いてある通りの分量で。隠し味は入れません。それが約束です。"),
    ("5c4112928f31b7fd.webp", "写真：お玉から、ごはんの山へカレーをたっぷりかけているところ",
     "STEP 3 / 5", "ごはんに、たっぷりかける。", "盛りが少ないと、お母さんが自分で許せません。気持ち多めに盛ります。"),
    ("1d93c0e0be506b7f.webp", "写真：揚げたてのとんかつをトングでライスカレーにのせているところ",
     "STEP 4 / 5", "揚げたて、のせます。", "みちこお母さんのとんかつは、注文を受けてから揚げます。サクッという音まで、ごちそうです。"),
    ("9d8560c63c40a243.webp", "写真：湯気の立つ、具がゴロゴロ入った普通のライスカレー", "", "", ""),
]
MENU_FLOW_IMGS = ["9d8560c63c40a243.webp", "5c4112928f31b7fd.webp", "1d93c0e0be506b7f.webp",
                  "4030f83a8797b23a.webp", "eaff22c01b78b1a3.webp", "70eabf6f381c0252.webp",
                  "3acd9457e246a5fb.webp", "f30981352a42a6b7.webp"]
MOTHERS = [
    ("店主・鍋の番人", "よしこお母さん 68歳", "「食べな食べな。遠慮は無用。」",
     "創業者。カレーの味見は1日3回、必ずごはんで。盛りが少ないと自分で許せないタイプで、大盛りを頼んでいない人の皿にも気持ち多めに盛る癖があります。"),
    ("ルー係・看板書き", "けいこお母さん 62歳", "「今日のルーは看板に書いといたよ」",
     "毎朝、店頭の看板を書き換える人。字がとても上手で、看板目当てに写真を撮るお客さんも。ルーの在庫管理も完璧です。"),
    ("揚げ物係", "みちこお母さん 59歳", "「とんかつ、今揚がったよ！熱いから気をつけて」",
     "とんかつと唐揚げの専門。揚げたての音で混雑状況が分かるそうです。カウンターの子どもに、こっそり唐揚げを1個おまけするのが日課（店主公認）。"),
    ("レジ・物販コーナー係", "さちこお母さん 55歳", "「今日のルー、家用にも持ってく？」",
     "最年少なのに一番しっかり者。物販コーナーの棚づくりと、常連さんの「いつもの」を全部覚えているのが自慢です。"),
]
SHOP_ITEMS = [
    ("ハウス食品", "バーモントカレー 甘口", "230g・12皿分。土曜の甘口鍋はこれ。お子様カレーにも。", "320円"),
    ("ハウス食品", "バーモントカレー 中辛", "230g・12皿分。月曜の主役。家のカレーの、ど真ん中。", "320円"),
    ("ハウス食品", "ジャワカレー 辛口", "207g・10皿分。火曜より一段辛くしたい日に。汗かきます。", "340円"),
    ("エスビー食品", "ゴールデンカレー 中辛", "198g・10皿分。木曜の味、そのまま。スパイスの香りが立つ。", "330円"),
    ("ハウス食品", "こくまろカレー 中辛", "140g・8皿分。水曜のコク。少人数のご家庭にちょうどいい量。", "260円"),
    ("漬物", "福神漬け（国産）", "150g。お店で出しているのと同じもの。赤いやつです。", "280円"),
    ("漬物", "らっきょう甘酢漬け", "130g。カレーの相方。ポリポリどうぞ。", "300円"),
    ("衣料", "お母さんの割烹着", "スタッフと同じ白い割烹着。家で着れば気分はお母さん。", "2,400円"),
]
ROUX_ROWS = [
    (1, "月曜", "バーモントカレー", "中辛", "週の始まりは、まろやかに。りんごとハチミツの甘み。"),
    (2, "火曜", "ジャワカレー", "中辛", "キリッと辛口寄り。大人の火曜日。"),
    (3, "水曜", "こくまろカレー", "中辛", "コク深め。週の真ん中のごほうび。"),
    (4, "木曜", "ゴールデンカレー", "中辛", "スパイスしっかり。昔ながらの洋食屋の味。"),
    (5, "金曜", "とろけるカレー", "中辛", "なめらかで優しい。1週間おつかれさま。"),
    (6, "土曜", "バーモントカレー", "甘口＆中辛の2鍋の日", "お子様連れの日。甘口の鍋も炊きます。"),
    (0, "日曜", "お休み", "定休日", "お母さんたちも休みます。また月曜日に。"),
]


def h_int(key, salt=""):
    return int(hashlib.sha256((key + salt).encode()).hexdigest()[:8], 16)


def pick(pool, key, salt, n):
    return sorted(pool, key=lambda x: h_int(key, salt + str(x)))[:n]


def esc(s):
    return html.escape(s, quote=True)

# 県内で短縮すると同名になる7組は、区分を残す（釧路市店/釧路町店など）。
KEEP_SUFFIX = {
    ("北海道", "釧路市"), ("北海道", "釧路町"),
    ("福井県", "越前市"), ("福井県", "越前町"),
    ("長野県", "松川町"), ("長野県", "松川村"),
    ("岐阜県", "白川町"), ("岐阜県", "白川村"),
    ("広島県", "府中市"), ("広島県", "府中町"),
    ("高知県", "土佐市"), ("高知県", "土佐町"),
    ("高知県", "四万十市"), ("高知県", "四万十町"),
}

def short_name(city, pref=None):
    """店名用: 川越市→川越（末尾の市/町/村/区を落とす）。
    県内で同名になる7組（KEEP_SUFFIX）だけ区分を残す。"""
    if (pref, city) in KEEP_SUFFIX:
        return city
    return re.sub(r"(市|町|村|区)$", "", city) or city



def head(title, desc, canonical):
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://dx-taro.com/base/assets/9d8560c63c40a243.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/curry/assets/curry.css">
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM}');</script>
<!-- End Google Tag Manager -->
</head>
<body>
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
"""


# 今日のルーの上に、角度をつけて文字が流れ続ける赤い帯
_BAND_PHRASE = ('<span>普通のカレーを、普通に作って、<em>ワンコイン。</em></span><i>◆</i>'
                '<span>ルーは日替わり、看板で発表</span><i>◆</i>'
                '<span>麦茶は無料・おかわり自由</span><i>◆</i>'
                '<span>今日のルー、そのまま買えます</span><i>◆</i>')
ROUX_BAND = ('<div class="season-band-wrap" aria-hidden="true">'
             '<div class="season-band"><div class="season-band-in">'
             + _BAND_PHRASE * 3 + _BAND_PHRASE * 3 +
             '</div></div></div>')

# メニューの上に、画像だけが流れ続ける横帯（マウスを当てると止まる）
_FLOW_IMGS = "".join(
    f'<figure class="flow-card"><img src="/base/assets/{img}" alt="" loading="lazy"></figure>'
    for img in MENU_FLOW_IMGS)
FLOW_BAND = ('<div class="flow-band-wrap" aria-hidden="true">'
             '<div class="flow-band"><div class="flow-band-in">'
             + _FLOW_IMGS + _FLOW_IMGS +
             '</div></div></div>')

# 物販コーナーの上の、じぶんでサイト作成の帯（まる八の緑の帯と同じ形）
IMA_SEC = """<section class="ima-sec"><p class="ima-kick">じぶんでサイト作成なら、飲食店向けに</p><h2>ポスレジ機能　モバイルオーダー<br>予約機能　メニュー表作成機能</h2><p class="ima-lead">売り上げAI分析機能など、飲食店に必要な機能満載！</p><p style="margin:36px 0 0"><a href="https://dx-taro.com/builder/" target="_blank" rel="noopener" style="display:inline-block;background:#ff5a00;color:#fff;font-weight:900;font-size:clamp(17px,2.4vw,22px);padding:18px 38px;border-radius:999px;text-decoration:none;box-shadow:0 10px 30px rgba(0,0,0,.35)">詳しくは　じぶんでサイト作成のページで　→</a></p></section>"""
RED_TAPE = """<a class="dx-red-tape" href="https://dx-taro.com/builder/" target="_blank" rel="noopener"><span class="dx-red-tape-in"><span class="dx-red-tape-half"><span>このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i>◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i></span><span class="dx-red-tape-half" aria-hidden="true"><span>このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i>◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i></span></span></a>"""

FOOTER = """<p class="dx-madewith" style="margin:0;padding:16px 20px;background:#f7f7f5;color:#555;font-size:12.5px;line-height:1.8;text-align:center">このサイトは<a href="https://dx-taro.com/builder/" style="color:#e65100;text-decoration:underline">じぶんでサイト作成</a>で作ったサイトとなります。じぶんでサイト作成では、今までのノーコードツールで作れなかったようなこんなサイトまで自在に作る事が可能です。</p>
<footer class="dxfoot"><div class="dx-tape"><div>AGNOSTIC AI ◆ DX-TARO. ◆ 業務のDX化を、AIで加速させる ◆ AIに頼むだけ ◆ AI-DXシステム ◆ AGNOSTIC AI ◆ DX-TARO. ◆ 業務のDX化を、AIで加速させる ◆ AIに頼むだけ ◆ AI-DXシステム ◆ AGNOSTIC AI ◆ DX-TARO. ◆ 業務のDX化を、AIで加速させる ◆ AIに頼むだけ ◆ AI-DXシステム ◆ AGNOSTIC AI ◆ DX-TARO. ◆ 業務のDX化を、AIで加速させる ◆ AIに頼むだけ ◆ AI-DXシステム ◆ </div></div><div class="dx-vtape">AGNOSTIC AI ◆ DX-TARO. ◆ AI-DX SYSTEM ◆ 業務のDX化を、AIで加速させる ◆ AGNOSTIC AI ◆ DX-TARO. ◆ AI-DX SYSTEM ◆ 業務のDX化を、AIで加速させる ◆ AGNOSTIC AI ◆ DX-TARO. ◆ AI-DX SYSTEM ◆ 業務のDX化を、AIで加速させる ◆ AGNOSTIC AI ◆ DX-TARO. ◆ AI-DX SYSTEM ◆ 業務のDX化を、AIで加速させる ◆ </div><div class="dxf-rings" aria-hidden="true">
          <div class="dxf-rings-in" id="jarvis">
            <svg class="dxf-rings-svg" viewBox="0 0 600 600" fill="none">
              <g class="dxf-ring-a">
                <circle cx="300" cy="300" r="288" stroke="rgba(87,200,255,.4)" stroke-width="1.5" stroke-dasharray="4 14" />
                <circle cx="300" cy="300" r="288" stroke="rgba(255,164,31,.9)" stroke-width="3" stroke-dasharray="70 1738" stroke-linecap="round" />
              </g>
              <g class="dxf-ring-b">
                <circle cx="300" cy="300" r="258" stroke="rgba(255,150,40,.45)" stroke-width="10" stroke-dasharray="26 42 90 42" />
                <circle cx="300" cy="300" r="244" stroke="rgba(140,200,255,.32)" stroke-width="1.5" stroke-dasharray="2 9" />
              </g>
              <g class="dxf-ring-c">
                <circle cx="300" cy="300" r="196" stroke="rgba(255,164,31,.6)" stroke-width="2" stroke-dasharray="150 60 30 60" />
                <circle cx="300" cy="12" r="4" fill="#57c8ff" />
                <circle cx="588" cy="300" r="4" fill="#ffa41f" />
              </g>
            <g class="dxf-ring-b"><circle cx="300" cy="300" r="272" stroke="rgba(255,180,80,.5)" stroke-width="4" stroke-dasharray="8 18 40 18"/><circle cx="300" cy="300" r="228" stroke="rgba(255,140,40,.55)" stroke-width="7" stroke-dasharray="18 30 70 30"/></g><g class="dxf-ring-a"><circle cx="300" cy="300" r="210" stroke="rgba(140,200,255,.35)" stroke-width="1.5" stroke-dasharray="3 10"/><circle cx="300" cy="300" r="176" stroke="rgba(255,190,90,.65)" stroke-width="5" stroke-dasharray="34 22 12 22"/></g><g class="dxf-ring-c"><circle cx="300" cy="300" r="152" stroke="rgba(255,150,40,.5)" stroke-width="9" stroke-dasharray="22 36 58 36"/><circle cx="300" cy="300" r="128" stroke="rgba(255,210,130,.7)" stroke-width="2" stroke-dasharray="90 40 20 40"/></g></svg>
            <div class="dxf-core"></div><div class="dxf-pulse"></div></div></div><div class="dx-in"><a class="dx-logo" href="https://dx-taro.com/" target="_blank" rel="noopener"><span class="dx-bars"><i></i><i></i><i></i><i></i></span><span class="dx-name">DX<em>-</em>taro<em class="dot">.</em></span></a><p class="dx-tag">AIと話すだけで、<br>ホームページ公開。</p><p class="dx-links"><a href="https://dx-taro.com/builder/" target="_blank" rel="noopener" class="b1">じぶんでサイト作成 →</a><a href="https://dx-taro.com/base/" target="_blank" rel="noopener" class="b2">Base一覧 →</a><a href="https://dx-taro.com/parts/" target="_blank" rel="noopener" class="b3">部品カタログ →</a></p><p class="dx-note">運営：Everyone's合同会社　｜　お問い合わせ：admin@agent-partners.space<br>※このページはDX-taroのサイト見本をもとに作られた架空の店舗ページです。実在の店舗ではありません。</p></div></footer>
<script src="/curry/assets/curry.js"></script>
</body>
</html>
"""


def store_page(row, neighbors):
    pref, city, region = row["prefecture"], row["municipality"], row["region"]
    slug = row["slug"]
    key = row["jis_code"]
    short = short_name(city, pref)
    store = f"お母さんのライスカレー{short}店"
    ingredients = REGION_INGREDIENTS.get(region, REGION_INGREDIENTS["関東"])
    rotated = ingredients[h_int(key, "rot") % len(ingredients):] + ingredients[:h_int(key, "rot") % len(ingredients)]
    scene = SCENES[h_int(key, "scene") % len(SCENES)].format(city=city, short=short)
    lead = LEADS[h_int(key, "lead") % len(LEADS)].format(city=city, short=short)
    local = LOCAL_TEXT[h_int(key, "local") % len(LOCAL_TEXT)].format(
        pref=pref, city=city, short=short, region=region, ingredient=rotated[0][0])
    canonical = f"{SITE}/curry/{slug}/"
    title = f"{store}｜{pref}{city}のカレー屋 ― 普通のカレーを、普通に作って、ワンコイン"
    desc = (f"{pref}{city}のカレー屋「{store}」。市販のルーを箱の裏通りに作る、日替わりワンコイン500円のライスカレー。"
            f"今日のルーの看板、メニュー、物販コーナー。{rotated[0][0]}など{region}の地場の具も鍋に入ります。")

    frames = ""
    for img, alt, step, big, small in FRAMES:
        cap = ""
        if big:
            cap = (f'<div class="cap"><span class="step">{esc(step)}</span>'
                   f'<p class="big">{esc(big)}</p>'
                   f'<p class="small">{esc(small)}</p></div>')
        frames += (f'<div class="frame"><img src="/base/assets/{img}" alt="{esc(alt)}">'
                   f'<div class="shade"></div>{cap}</div>\n')

    voice_cards = "".join(
        f'<div class="card"><h3>{esc(who)}</h3><p>「{esc(text)}」</p></div>\n'
        for who, text in pick(VOICES, key, "voices", 3))
    ingredient_cards = "".join(
        f'<div class="card"><h3>{esc(n)}</h3><p>{esc(d)}。{esc(pref)}の旬として、{esc(short)}店の鍋に入ります。</p></div>\n'
        for n, d in rotated)
    topping = TOPPING_REC[h_int(key, "topping") % len(TOPPING_REC)]
    shop_cards = "".join(
        f'<div class="shop-card"><div class="maker">{esc(maker)}</div><h3>{esc(name)}</h3>'
        f'<p>{esc(note)}</p><div class="pr">{esc(pr)}<small>（税込）</small></div></div>\n'
        for maker, name, note, pr in pick(SHOP_ITEMS, key, "shop", 6))
    mother_cards = "".join(
        f'<div class="card"><h3>{esc(role)}</h3><p><strong>{esc(name)}</strong><br>{esc(quote)}</p><p>{esc(text)}</p></div>\n'
        for role, name, quote, text in MOTHERS)
    roux_rows = "".join(
        f'<tr data-dow="{dow}"><th>{esc(day)}</th><td><strong>{esc(roux)}</strong></td>'
        f'<td>{esc(hot)}</td><td>{esc(note)}</td></tr>\n'
        for dow, day, roux, hot, note in ROUX_ROWS)

    open_hour = ["11:00", "11:00", "10:30", "11:30"][h_int(key, "open") % 4]
    close_hour = ["19:00", "20:00", "18:30", "19:30"][h_int(key, "close") % 4]

    ticker_items = ("<span>● 今日のルーは看板で発表</span><span>● ライスカレー500円 ワンコイン・税込</span>"
                    f"<span>● {esc(short)}店、今日も普通に営業中</span><span>● 麦茶は無料・おかわり自由</span>"
                    "<span>● 今日のルー、そのまま買えます</span>")
    neighbor_links = "".join(
        f'<a href="/curry/{n["slug"]}/">お母さんのライスカレー{esc(short_name(n["municipality"], n["prefecture"]))}店</a>' for n in neighbors)

    return head(title, desc, canonical) + f"""<div class="scrub" id="scrub">
<div class="scrub-stage"><div><a class="claim-chip claim-chip--scrub" href="#claim"><span class="cc-first">先着1店だけ</span><span>このURL、引き継げます</span><span class="cc-arrow">↓</span></a></div>
{frames}<div class="final" id="scrubFinal"><div>
<span class="badge">📅 <span data-today>本日</span> ― {esc(pref)}{esc(city)}</span>
<h1>普通のカレーを、<br>普通に作って、ワンコイン。</h1>
<p class="lead">{esc(store)}。{esc(lead)}</p>
<div class="cta"><a class="btn btn-red" href="#menu">メニューを見る</a><a class="btn btn-ghost" href="#roux">今日のルー</a></div>
</div></div>
<div class="hint" id="scrubHint">SCROLL ↓</div>
<div class="progress" aria-hidden="true"><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i></div>
</div>
</div>
<header class="site"><div class="noren">
<div class="mark">母</div>
<div><div class="name">{esc(store)}</div><div class="sub">{esc(pref)}{esc(city)} ― {esc(scene)}</div></div>
<nav class="main" aria-label="メインメニュー">
<a href="#menu">メニュー</a><a href="#roux">今日のルー</a><a href="#shop">物販コーナー</a><a href="#mothers">お母さんたち</a><a href="#info">店舗情報</a>
</nav></div></header>
<div class="ticker" aria-hidden="true"><div class="ticker-in">{ticker_items}{ticker_items}</div></div>
<main>
<section id="signboard-sec">
<div class="signboard" role="img" aria-label="店頭の看板の再現：今日のルーをお知らせします">
<div class="sb-date" id="sbDate">—</div>
<div class="sb-label" id="sbLabel">今日のルーは</div>
<div class="sb-roux" id="sbRoux">バーモントカレー</div>
<div class="sb-note" id="sbNote">箱の裏通りに、普通に作りました</div>
<div><span class="sb-stamp" id="sbStamp">中辛</span></div>
</div>
<p class="signboard-cap">▲ {esc(scene)}の店先に出ている看板と、まったく同じ内容です。前を通れば分かります。</p>
</section>
<section id="concept">
<div class="sec-head"><span class="no">CONCEPT</span><h2>やっぱり日本人はこれが好き！</h2></div>
<p class="sec-lead">隠し味なし、裏技なし、シェフもなし。市販のルーを、箱の裏に書いてある通りに作るだけ。それが、{esc(short)}店の自慢です。</p>
<div class="cards">
<div class="card"><h3>正直 01 ― ルーは市販のもの</h3><p>お店で使っているルーと、物販コーナーで売っているルーは同じもの。家でも同じ味が作れます。</p></div>
<div class="card"><h3>正直 02 ― 具は普通の大きさ</h3><p>じゃがいも・にんじん・玉ねぎ・お肉。{esc(rotated[0][0])}など地場のものも入ります。ゴロゴロ入って、食べごたえがあります。</p></div>
<div class="card"><h3>正直 03 ― ワンコインを守ります</h3><p>500円で出すために、品数は少なく、席数も少なく。無理のない範囲で、長く続けられる店にします。</p></div>
</div>
<div class="note"><p style="margin:0">店主のことば：<b>「高い材料を使えば美味しくなるのは当たり前。普通の材料で、普通に美味しいのが一番むずかしいのよ」</b>——だから毎日、真剣に普通です。</p></div>
</section>
{FLOW_BAND}
<section id="menu">
<div class="sec-head"><span class="no">MENU</span><h2>メニュー</h2></div>
<p class="sec-lead">品数は少なくていいんです。カレーと、トッピングと、飲み物少し。迷う時間があったら、その分ゆっくり食べてください。</p>
<div class="morning">
<div class="big-price"><span class="yen">500円</span><span><strong>お母さんのライスカレー</strong><br>ごはん・福神漬け・麦茶付き。ワンコイン、税込、おつりなしでどうぞ。</span></div>
<ul class="menu-list" style="margin-top:16px">
<li><span class="nm">大盛り</span><small>ごはん1.5倍。お腹いっぱい食べなさい。</small><span class="p">+100円</span></li>
<li><span class="nm">小盛り</span><small>ごはん少なめ。ルーも気持ち少なめ。</small><span class="p">450円</span></li>
<li><span class="nm">ルー大盛り</span><small>ごはんは普通、ルーだけ多め。通の頼み方。</small><span class="p">+100円</span></li>
<li><span class="nm">お子様カレー</span><small>甘口の日だけ。おまけのゼリー付き。</small><span class="p">350円</span></li>
<li><span class="nm">カレーうどん（冬季のみ）</span><small>どろっとしたライスカレーのルーにうどんを入れた、絡まる美味しさ。</small><span class="p">600円</span></li>
<li><span class="nm">麦茶</span><small>おかわり自由。遠慮しないでください。</small><span class="p">無料</span></li>
<li><span class="nm">ラッシー</span><small>辛い日の味方。自家製ヨーグルト使用。</small><span class="p">200円</span></li>
<li><span class="nm">ラムネ</span><small>瓶のやつです。夏の風物詩。</small><span class="p">150円</span></li>
</ul>
</div>
<div class="cards">
<div class="card"><h3>{esc(short)}店のおすすめトッピング</h3><p><strong>{esc(topping[0])}</strong><br>{esc(topping[1])}</p></div>
<div class="card"><h3>トッピングいろいろ</h3><p>とんかつ +250円／唐揚げ（3個） +200円／ゆで卵 +80円／とろけるチーズ +120円／ウインナー（2本） +150円／コロッケ +130円／らっきょう（5粒） +50円／福神漬け大盛り 無料</p></div>
<div class="card"><h3>揚げたてをお出しします</h3><p>とんかつ・唐揚げは注文を受けてから揚げるので、混雑時は少しお時間をいただきます。出来上がりはカツカレー。看板はあくまでワンコインの普通のカレーです。</p></div>
</div></section>
{ROUX_BAND}
<section id="roux">
<div class="sec-head"><span class="no">TODAY'S ROUX</span><h2>今日のルー</h2></div>
<p class="sec-lead">ルーは曜日ごとに決まっています。でもたまに、お母さんの気まぐれで変わります。最終確認は{esc(short)}店の店頭の看板で。看板が正解です。</p>
<table class="roux-table">
{roux_rows}</table>
</section>
{IMA_SEC}{RED_TAPE}
<section id="shop">
<div class="sec-head"><span class="no">SHOP CORNER</span><h2>物販コーナー「今日のルー、買えます」</h2></div>
<p class="sec-lead">レジ横の小さな棚が物販コーナーです。お店で使っているのと、まったく同じルー。「今日の味、家でも作りたい」——その言葉が一番うれしいんです。</p>
<div class="shop-grid">
{shop_cards}</div>
<p class="sec-lead">※ 物販は店頭のみ。「今日食べたルーと同じのください」が一番簡単な頼み方です。</p>
</section>
<section id="local">
<div class="sec-head"><span class="no">LOCAL</span><h2>{esc(city)}の台所から、地元の具</h2></div>
<p class="sec-lead">{esc(local)}</p>
<div class="cards">
{ingredient_cards}</div></section>
<section id="mothers">
<div class="sec-head"><span class="no">OUR MOTHERS</span><h2>お母さんたち</h2></div>
<p class="sec-lead">スタッフは全員、強めのアフロの被り物に割烹着とエプロンという「昭和のお母さんスタイル」で統一しています。声は大きいけど、怒ってません。そういう声なんです。</p>
<div class="owner">
<div class="photo"><img src="/base/assets/3acd9457e246a5fb.webp" alt="お母さんたちが並ぶ店内" loading="lazy"></div>
<div class="voice">
<div class="who">よしこ・けいこ・みちこ・さちこ<small>全員アフロ強め、エプロン常備、声量は標準装備</small></div>
<blockquote><p>「ちゃんと食べた？」と聞く気持ちと、帰り際に「気をつけてね」と言う気持ちは、本物のお母さんと同じつもりでやっています。</p></blockquote>
<ul class="mekiki">
<li><span class="k">約束</span><span><strong>売り切れたら閉めます。</strong>その日に作った分だけ。閉店時間が早い日は「売り切れ」の札が出ています。</span></li>
<li><span class="k">約束</span><span><strong>子どもの「ただいま」を歓迎します。</strong>学校帰りに寄れる店でありたい。お子様カレーは甘口の日に、お小遣いで払える値段にしています。</span></li>
</ul>
</div>
</div>
<div class="cards">
{mother_cards}</div></section>
<section id="voices">
<div class="sec-head"><span class="no">VOICES</span><h2>お客さんの声</h2></div>
<div class="cards">
{voice_cards}</div></section>
<section id="info">
<div class="sec-head"><span class="no">SHOP INFO</span><h2>店舗情報</h2></div>
<div class="morning"><ul class="info-list">
<li><span>店名</span>{esc(store)}</li>
<li><span>所在地</span>{esc(pref)}{esc(city)}内（{esc(scene)}）</li>
<li><span>営業時間</span>{open_hour} 〜 {close_hour}（売り切れ次第、早じまいあり）</li>
<li><span>定休日</span>日曜日</li>
<li><span>席数</span>カウンター6席・テーブル2卓</li>
<li><span>お支払い</span>現金・交通系IC・各種QR決済</li>
</ul></div></section>
<section id="faq">
<div class="sec-head"><span class="no">FAQ</span><h2>よくある質問</h2></div>
<div class="faq">
<details><summary>ルーは本当に市販のものなんですか？</summary><p>はい。{esc(short)}店の物販コーナーで売っているのと、まったく同じルーです。箱の裏通りに作っています。</p></details>
<details><summary>予約はできますか？</summary><p>お食事はご来店順です。物販コーナーのお取り置きは、前日までにご連絡ください。</p></details>
<details><summary>子ども連れでも大丈夫ですか？</summary><p>土曜は甘口と中辛の2鍋の日。お子様カレー（350円・おまけのゼリー付き）は、甘口の日にどうぞ。</p></details>
<details><summary>テイクアウトはできますか？</summary><p>できます。容器代はいただきません。麦茶は店内でどうぞ。</p></details>
<details><summary>売り切れたらどうなりますか？</summary><p>その日に作った分だけなので、売り切れたら閉めます。「売り切れ」の札が出ていたら、また明日どうぞ。</p></details>
</div></section>
<section id="contact">
<div class="sec-head"><span class="no">CONTACT</span><h2>お問い合わせ</h2></div>
<p class="sec-lead">お電話は置いていないお店です。ご質問・お取り置き・団体さんのご相談は、こちらからお願いします。返信は2営業日以内を目安に、さちこお母さんがお返しします。</p>
<div class="morning">
<form id="contactForm" data-store="{esc(store)}" novalidate>
<div class="f-grid">
<div class="f-field"><label for="cfName">お名前<span class="req">必須</span></label>
<input id="cfName" name="name" type="text" autocomplete="name" required placeholder="山田 花子"></div>
<div class="f-field"><label for="cfMail">メールアドレス<span class="req">必須</span></label>
<input id="cfMail" name="email" type="email" autocomplete="email" required placeholder="hanako@example.jp"></div>
<div class="f-field f-full"><label for="cfKind">お問い合わせの種類</label>
<select id="cfKind" name="kind">
<option>メニュー・今日のルーについて</option>
<option>物販コーナー・お取り置き</option>
<option>団体・貸し切り相談</option>
<option>取材・その他のご連絡</option>
</select></div>
<div class="f-field f-full"><label for="cfMsg">メッセージ<span class="req">必須</span></label>
<textarea id="cfMsg" name="message" required placeholder="例：土曜日に子ども2人と行きます。甘口はありますか？"></textarea></div>
</div>
<button type="submit" class="btn btn-red" style="margin-top:18px;width:100%">問い合わせする</button>
<div class="form-done form-error" id="formError" role="alert">お名前・メールアドレス・メッセージを入力してください。</div>
<div class="form-done" id="formDone" role="status">送信しました。ありがとうございます。返信は2営業日以内を目安にお送りします。</div>
</form>
</div></section>
<section>
<div class="claim" id="claim">
<p class="claim-kick">1つの商圏に1店だけ</p>
<h2>この店、あなたのお店に引き継げます。</h2>
<p>「{esc(city)}　カレー屋」で検索して、このページが出てきましたか。「お母さんのライスカレー」は、DX-taroのサイト見本をもとに作られた架空の店舗ページです。今ご覧になられたということは検索で目に入ったということかと思います。このように「じぶんでサイト作成」でサイトを作るとドメインパワーでSEO対策が簡単に万全にすることが可能です。じぶんでサイト作成を使うとこのURLをそのまま引き継ぐことが可能です。店名やサイトもじぶんの思いのままに変更できます。また、この「お母さんのライスカレー」で店名そのままやることも可能です。ただし「お母さんのライスカレー〇〇店」でお願いします。市販のルーを、箱の裏通りに作る。コンセプトもここに書かれているので簡単に始められますね！</p>
<p class="claim-price">ライトプラン月額3,800円（税別）で、引き継ぎの追加料金はありません。</p>
<ol class="claim-steps">
<li>申し込みのときに、このURLを書いてください（下のボタンで自動で入ります）</li>
<li>契約後、このURLをあなたのお店のページのURLとしてご利用頂けます。</li>
<li>導入後はAIと話して、店名もメニューも自由に編集できます。</li>
</ol>
<p class="claim-url">{canonical}</p>
<p><a class="btn btn-red" href="https://dx-taro.web.app/signup?claim={urllib.parse.quote(canonical, safe='')}">このURLで申し込む</a></p>
<p class="claim-note">※ 近くで同じ名前が並ばないよう、お母さんのライスカレーでの出店は1つの商圏に1店だけにします。申し込みだけでは反映されません。仮置きもされませんので、後から申し込んだ方が先に決済された場合、取れない場合がございますので、申し込み後に速やかに決済される事をおすすめ致します。</p>
</div></section>
<section>
<div class="sec-head"><span class="no">NEARBY</span><h2>{esc(pref)}のお母さんのライスカレー</h2></div>
<div class="neighbors">{neighbor_links}<a href="/curry/{row['prefecture_slug']}/">{esc(pref)}の全店舗</a></div>
</section>
</main>
""" + FOOTER


def pref_page(pref, pref_slug, rows):
    canonical = f"{SITE}/curry/{pref_slug}/"
    title = f"お母さんのライスカレー {pref}の店舗一覧｜全{len(rows)}市町村"
    desc = f"お母さんのライスカレーの{pref}全{len(rows)}市町村の店舗ページ一覧。普通のカレーを、普通に作って、ワンコイン。"
    items = "".join(f'<li><a href="/curry/{r["slug"]}/">お母さんのライスカレー{esc(short_name(r["municipality"], r["prefecture"]))}店</a></li>\n' for r in rows)
    return head(title, desc, canonical) + f"""<header class="site"><div class="noren">
<div class="mark">母</div>
<div><div class="name">お母さんのライスカレー {esc(pref)}</div><div class="sub">全{len(rows)}市町村に、お母さんのライスカレー。</div></div>
<nav class="main"><a href="/curry/">全国の店舗一覧</a><a href="/builder/">じぶんでサイト作成</a></nav>
</div></header>
{RED_TAPE}
<main>
<section><div class="sec-head"><span class="no">STORES</span><h2>{esc(pref)}の店舗一覧</h2></div>
<p class="sec-lead">{esc(pref)}の全{len(rows)}市町村に、お母さんのライスカレーの店ページがあります。お住まいの市町村の店をどうぞ。</p>
<ul class="index-list">
{items}</ul></section>
</main>
""" + FOOTER


def index_page(prefs, total):
    canonical = f"{SITE}/curry/"
    title = f"お母さんのライスカレー 全国の店舗一覧｜全{total}市町村"
    desc = f"お母さんのライスカレーは全国{total}市町村に店ページを持つ架空のカレー屋です。普通のカレーを、普通に作って、ワンコイン。"
    items = "".join(
        f'<li><a href="/curry/{slug}/">{esc(pref)}（{len(rows)}店）</a></li>\n'
        for pref, slug, rows in prefs)
    return head(title, desc, canonical) + f"""<header class="site"><div class="noren">
<div class="mark">母</div>
<div><div class="name">お母さんのライスカレー 全国</div><div class="sub">全国{total}市町村に、お母さんのライスカレー。</div></div>
<nav class="main"><a href="/base/">Base一覧</a><a href="/builder/">じぶんでサイト作成</a></nav>
</div></header>
{RED_TAPE}
<main>
<section><div class="sec-head"><span class="no">ALL STORES</span><h2>全国の店舗一覧</h2></div>
<p class="sec-lead">お母さんのライスカレーは、全国{total}市町村すべてに店ページがある架空のカレー屋です。市販のルーを、箱の裏通りに作る。日替わり、ワンコイン。あなたの市町村のお母さんのライスカレーをどうぞ。</p>
<ul class="index-list">
{items}</ul></section>
<section><div class="note">
<h2 style="font-size:22px">お母さんのライスカレーについて</h2>
<p>この全国展開は、DX-taro「じぶんでサイト作成」の見本（Base）であるお母さんのライスカレーを、全国の市町村に広げたものです。各市町村のページは、1つの商圏に1店だけ、そのURLのまま本物のお店のページに引き継げます。店名そのままの場合は「お母さんのライスカレー〇〇店」でお願いします。ライトプラン月額3,800円（税別）で、引き継ぎの追加料金はありません。申し込みのときに、引き継ぎたいページのURLを書いてください。</p>
<p><a class="btn btn-red" href="/builder/">じぶんでサイト作成を見る</a></p>
</div></section>
</main>
""" + FOOTER


def main():
    rows = list(csv.DictReader(open(CSV_PATH, encoding="utf-8")))
    assert len(rows) == 1741, len(rows)
    prefs = OrderedDict()
    for r in rows:
        prefs.setdefault(r["prefecture_slug"], (r["prefecture"], []))[1].append(r)

    urls = [f"{SITE}/curry/"]
    total_bytes = 0
    for pref_slug, (pref, prows) in prefs.items():
        urls.append(f"{SITE}/curry/{pref_slug}/")
        for i, r in enumerate(prows):
            neighbors = [prows[(i + k) % len(prows)] for k in (1, 2, 3, 4, 5, 6) if len(prows) > 1]
            page = store_page(r, neighbors)
            path = os.path.join(OUT, r["slug"], "index.html")
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(page)
            total_bytes += len(page.encode())
            urls.append(f"{SITE}/curry/{r['slug']}/")
        ppath = os.path.join(OUT, pref_slug, "index.html")
        with open(ppath, "w", encoding="utf-8") as f:
            f.write(pref_page(pref, pref_slug, prows))

    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_page([(p, s, rs) for s, (p, rs) in prefs.items()], len(rows)))

    # sitemap: curry エントリを差し替え
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    sm = re.sub(r"<url><loc>https://dx-taro\.com/curry/[^<]*</loc></url>\n?", "", sm)
    entries = "".join(f"<url><loc>{u}</loc></url>\n" for u in urls)
    sm = sm.replace("</urlset>", entries + "</urlset>")
    with open(sm_path, "w", encoding="utf-8") as f:
        f.write(sm)

    print(f"stores={len(rows)} prefs={len(prefs)} urls={len(urls)} "
          f"avg_page={total_bytes // len(rows)}B total_html={total_bytes / 1048576:.1f}MB")


if __name__ == "__main__":
    main()
