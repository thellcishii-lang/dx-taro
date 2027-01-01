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
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo_common
import future_common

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
    ("近所の会社員・40代", "昼に500円で済むのが本当に助かる。しかも毎日ルーが違うから、飽きない。看板を見て『今日はジャワか』と入るのが日課になりました"),
    ("子連れのお母さん・30代", "土曜の甘口の日は子どもが大喜び。おまけのゼリーと、お母さんたちの『食べな食べな』で、実家に帰ったみたいな気分になります"),
    ("一人暮らしの学生・20代", "家のカレーの味がするんです。自炊の参考に、帰りに今日のルーを買って帰ることも。箱の裏通りに作れば、同じ味になりました"),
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
    ("4030f83a8797b23a.webp", "{city}で仕入れたジャガイモ入りのカレーライス",
     "STEP 1 / 5", "まず、大きな鍋でコトコト。", "じゃがいも・にんじん・玉ねぎ・お肉。具は普通の大きさで、弱火でゆっくり煮込みます。"),
    ("eaff22c01b78b1a3.webp", "{city}じゃなくとも売ってるジャワカレーで作ったカレーライス",
     "STEP 2 / 5", "ルーは、市販のものをそのまま。", "箱の裏に書いてある通りの分量で。隠し味は入れません。それが約束です。"),
    ("5c4112928f31b7fd.webp", "{city}で仕入れたにんじん入りのカレーライス",
     "STEP 3 / 5", "ごはんに、たっぷりかける。", "盛りが少ないと、お母さんが自分で許せません。気持ち多めに盛ります。"),
    ("1d93c0e0be506b7f.webp", "{city}で仕入れた豚肉で揚げたてのサクッとトンカツ",
     "STEP 4 / 5", "揚げたて、のせます。", "みちこお母さんのとんかつは、注文を受けてから揚げます。サクッという音まで、ごちそうです。"),
    ("9d8560c63c40a243.webp", "{city}で仕入れた玉ねぎ入りのカレーライス", "", "", ""),
]
MENU_FLOW_IMGS = ["9d8560c63c40a243.webp", "5c4112928f31b7fd.webp", "1d93c0e0be506b7f.webp",
                  "4030f83a8797b23a.webp", "eaff22c01b78b1a3.webp", "70eabf6f381c0252.webp",
                  "3acd9457e246a5fb.webp", "f30981352a42a6b7.webp"]
MOTHERS = [
    ("店主・鍋の番人", "よしこお母さん 68歳", "「食べな食べな。遠慮は無用。」",
     "創業者。カレーの味見は1日3回、必ずごはんで。盛りが少ないと自分で許せないタイプで、大盛りを頼んでいない人の皿にも気持ち多めに盛る癖があります。",
     "声の大きさ ★★★★★／おまけ ★★★★★／担当：全部"),
    ("ルー係・看板書き", "けいこお母さん 62歳", "「今日のルーは看板に書いといたよ」",
     "毎朝、店頭の看板を書き換える人。字がとても上手で、看板目当てに写真を撮るお客さんも。ルーの在庫管理も完璧で、曜日ごとの仕入れは彼女の頭の中にあります。",
     "字の上手さ ★★★★★／段取り ★★★★☆／担当：ルー・看板"),
    ("揚げ物係", "みちこお母さん 59歳", "「とんかつ、今揚がったよ！熱いから気をつけて」",
     "とんかつと唐揚げの専門。揚げたての音で混雑状況が分かるそうです。カウンターの子どもに、こっそり唐揚げを1個おまけするのが日課（店主公認）。",
     "揚げ物の腕 ★★★★★／おまけ ★★★★☆／担当：トッピング"),
    ("レジ・物販コーナー係", "さちこお母さん 55歳", "「今日のルー、家用にも持ってく？」",
     "最年少なのに一番しっかり者。物販コーナーの棚づくりと、常連さんの「いつもの」を全部覚えているのが自慢。レジの電卓を叩く速さは店内一です。",
     "記憶力 ★★★★★／電卓 ★★★★★／担当：レジ・物販"),
]
SHOP_ITEMS = [
    ("ハウス食品", "バーモントカレー 甘口", "230g・12皿分。土曜の甘口鍋はこれ。お子様カレーにも。", "320円", "amakuchi", "在庫あり"),
    ("ハウス食品", "バーモントカレー 中辛", "230g・12皿分。月曜の主役。家のカレーの、ど真ん中。", "320円", "chukara", "在庫あり"),
    ("ハウス食品", "ジャワカレー 辛口", "207g・10皿分。火曜より一段辛くしたい日に。汗かきます。", "340円", "karakuchi", "残りわずか"),
    ("エスビー食品", "ゴールデンカレー 中辛", "198g・10皿分。木曜の味、そのまま。スパイスの香りが立つ。", "330円", "chukara", "在庫あり"),
    ("ハウス食品", "こくまろカレー 中辛", "140g・8皿分。水曜のコク。少人数のご家庭にちょうどいい量。", "260円", "chukara", "在庫あり"),
    ("漬物", "福神漬け（国産）", "150g。お店で出しているのと同じもの。赤いやつです。", "280円", "sonota", "在庫あり"),
    ("漬物", "らっきょう甘酢漬け", "130g。カレーの相方。ポリポリどうぞ。", "300円", "sonota", "在庫あり"),
    ("衣料", "お母さんの割烹着", "スタッフと同じ白い割烹着。家で着れば気分はお母さん。", "2,400円", "sonota", "サイズ M・L"),
]
ROUX_ROWS = [
    (1, "月曜", "バーモントカレー", "中辛", "●●○○○", "週の始まりは、まろやかに。りんごとハチミツの甘み。"),
    (2, "火曜", "ジャワカレー", "中辛", "●●●○○", "キリッと辛口寄り。大人の火曜日。"),
    (3, "水曜", "こくまろカレー", "中辛", "●●○○○", "コク深め。週の真ん中のごほうび。"),
    (4, "木曜", "ゴールデンカレー", "中辛", "●●●○○", "スパイスしっかり。昔ながらの洋食屋の味。"),
    (5, "金曜", "とろけるカレー", "中辛", "●●○○○", "なめらかで優しい。1週間おつかれさま。"),
    (6, "土曜", "バーモントカレー", "甘口＆中辛の2鍋の日", "●○○○○", "お子様連れの日。甘口の鍋も炊きます。"),
    (0, "日曜", "お休み", "定休日", "—", "お母さんたちも休みます。また月曜日に。"),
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



def head(title, desc, canonical, contact=False, keywords=None):
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{f'<meta name="keywords" content="{esc(keywords)}">' + chr(10) if keywords else ""}<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://dx-taro.com/base/assets/9d8560c63c40a243.webp?v=20261221">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/dx-taro-icon.ico?v=20261227" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/dx-taro-icon-192.png?v=20261227">
<link rel="icon" type="image/png" sizes="48x48" href="/dx-taro-icon-48.png?v=20261227">
<link rel="icon" type="image/svg+xml" href="/dx-taro-icon.svg?v=20261227">
<link rel="icon" type="image/png" sizes="32x32" href="/dx-taro-icon-32.png?v=20261227">
<link rel="apple-touch-icon" href="/dx-taro-apple-touch-icon.png?v=20261227">
<link rel="stylesheet" href="/curry/assets/curry.css?v=20261226e">
{"""<link rel="stylesheet" href="/assets/contact-modal.css?v=20261226b">""" if contact else ""}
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
_FLOW_ALT = {
    "9d8560c63c40a243.webp": "%%CITY%%で仕入れた玉ねぎ入りのカレーライス",
    "5c4112928f31b7fd.webp": "%%CITY%%で仕入れたにんじん入りのカレーライス",
    "1d93c0e0be506b7f.webp": "%%CITY%%で仕入れた豚肉で揚げたてのサクッとトンカツ",
    "4030f83a8797b23a.webp": "%%CITY%%で仕入れたジャガイモ入りのカレーライス",
    "eaff22c01b78b1a3.webp": "%%CITY%%じゃなくとも売ってるジャワカレーで作ったカレーライス",
    "70eabf6f381c0252.webp": "%%CITY%%のカレー屋の物販コーナーのルー棚",
    "3acd9457e246a5fb.webp": "%%CITY%%のカレー屋のお母さんたちが並ぶ店内",
    "f30981352a42a6b7.webp": "%%CITY%%で仕入れた豚肉入りのカレーライス",
}
_FLOW_IMGS = "".join(
    f'<figure class="flow-card"><img src="/base/assets/{img}?v=20261221" alt="{_FLOW_ALT[img]}" loading="lazy" decoding="async"></figure>'
    for img in MENU_FLOW_IMGS)
FLOW_BAND = ('<div class="flow-band-wrap" aria-hidden="true">'
             '<div class="flow-band"><div class="flow-band-in">'
             + _FLOW_IMGS + _FLOW_IMGS +
             '</div></div></div>')

# 物販コーナーの下、画像だけが流れ続ける2本目の横帯（決めた版の構成）
_FLOW2_IMGS_LIST = ["4030f83a8797b23a.webp", "9d8560c63c40a243.webp", "5c4112928f31b7fd.webp",
                    "1d93c0e0be506b7f.webp", "70eabf6f381c0252.webp", "3acd9457e246a5fb.webp",
                    "f30981352a42a6b7.webp", "eaff22c01b78b1a3.webp"]
_FLOW2_IMGS = "".join(
    f'<figure class="flow-card"><img src="/base/assets/{img}?v=20261221" alt="{_FLOW_ALT[img]}" loading="lazy" decoding="async"></figure>'
    for img in _FLOW2_IMGS_LIST)
FLOW_BAND2 = ('<div class="flow-band-wrap" aria-hidden="true">'
              '<div class="flow-band"><div class="flow-band-in">'
              + _FLOW2_IMGS + _FLOW2_IMGS +
              '</div></div></div>')

# 緑の帯の下に、左を高くして斜めに流す赤テープ（まる八と同じ文言・形）
_AD_PHRASE = "今や、スマホを持ってない人を探す方が大変な時代に今だに広告に頼ってませんか？　◆　自身のサイトが、ただの名刺代わりではなく、最高の広告枠として活用できる時代が到来！"
AD_TAPE = ('<a class="dx-red-tape" href="https://dx-taro.com/builder/" target="_blank" rel="noopener" '
           'style="margin-top:34px;margin-bottom:10px;width:104vw;margin-left:calc(50% - 52vw);transform:rotate(2deg);box-shadow:0 10px 24px rgba(168,22,22,.35)">'
           '<span class="dx-red-tape-in" style="animation-duration:46s">'
           f'<span class="dx-red-tape-half"><span>{_AD_PHRASE}</span><i>◆</i><span aria-hidden="true">{_AD_PHRASE}</span><i aria-hidden="true">◆</i></span>'
           f'<span class="dx-red-tape-half" aria-hidden="true"><span aria-hidden="true">{_AD_PHRASE}</span><i>◆</i><span aria-hidden="true">{_AD_PHRASE}</span><i aria-hidden="true">◆</i></span>'
           '</span></a>')

# 物販コーナーの上の、じぶんでサイト作成の帯（まる八の緑の帯と同じ形）
IMA_SEC = """<section class="ima-sec" style="padding-bottom:28px"><p class="ima-kick">じぶんでサイト作成なら、飲食店向けに</p><h2>ポスレジ機能　モバイルオーダー<br>予約機能　メニュー表作成機能</h2><p class="ima-lead">売り上げAI分析機能など、飲食店に必要な機能満載！</p><p style="margin:36px 0 0"><a href="https://dx-taro.com/builder/" target="_blank" rel="noopener" style="display:inline-block;background:#ff5a00;color:#fff;font-weight:900;font-size:clamp(17px,2.4vw,22px);padding:18px 38px;border-radius:999px;text-decoration:none;box-shadow:0 10px 30px rgba(0,0,0,.35)">詳しくは　じぶんでサイト作成のページで　→</a></p><p style="margin:28px auto 0;max-width:760px;font-size:clamp(15px,2vw,18px);line-height:1.9;font-weight:700">コンシェルジュ機能搭載でAIに繋げば、AIがすべて誘導。誰でも簡単にサイトが作れます！</p></section>"""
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
            <div class="dxf-core"></div><div class="dxf-pulse"></div></div></div><div class="dx-in"><a class="dx-logo" href="https://dx-taro.com/" target="_blank" rel="noopener"><span class="dx-bars"><i></i><i></i><i></i><i></i></span><span class="dx-name">DX<em>-</em>taro<em class="dot">.</em></span></a><p class="dx-tag">AIと話すだけで、<br>ホームページ公開。</p><p class="dx-links"><a href="https://dx-taro.com/builder/" target="_blank" rel="noopener" class="b1">じぶんでサイト作成 →</a><a href="https://dx-taro.com/base/" target="_blank" rel="noopener" class="b2">Base一覧 →</a><a href="https://dx-taro.com/parts/" target="_blank" rel="noopener" class="b3">部品カタログ →</a></p><p class="dx-note">運営：Everyone's合同会社<br>※このページはDX-taroのサイト見本をもとに作られた架空の店舗ページです。実在の店舗ではありません。</p></div></footer>
<script src="/curry/assets/curry.js?v=20261226e"></script>
</body>
</html>
"""


CONTACT_BUTTON = '<button type="button" class="dx-contact-open-btn" data-contact-source="curry" data-open-contact>問い合わせする</button>'
CONTACT_MODAL = '<div class="dx-contact-modal" id="dxContactModal" data-contact-source="curry" data-contact-store="お母さんのライスカレー" role="dialog" aria-modal="true" aria-labelledby="dxContactTitle" aria-hidden="true"><div class="dx-contact-sheet"><button type="button" class="dx-contact-close" data-close-contact aria-label="閉じる">×</button><form id="dxContactForm" novalidate><h3 id="dxContactTitle">お問い合わせ</h3><p class="dx-contact-sub">ルー・物販・このページの引き継ぎのご相談はこちらから。返信は2営業日以内を目安にお送りします。</p><label>お名前<span class="dx-contact-req">必須</span></label><input name="name" type="text" autocomplete="name"><label>メールアドレス<span class="dx-contact-req">必須</span></label><input name="email" type="email" autocomplete="email"><label>お問い合わせの種類</label><select name="kind"><option>ルー・物販について</option><option>店舗・営業について</option><option>このページの引き継ぎ・その他</option></select><label>メッセージ<span class="dx-contact-req">必須</span></label><textarea name="message"></textarea><input class="dx-contact-honeypot" name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true"><div class="dx-contact-err" id="dxContactErr" role="alert"></div><button class="dx-contact-submit" type="submit">問い合わせする</button></form><div class="dx-contact-done" id="dxContactDone"><div class="big">✉️</div><h3>送信しました。ありがとうございます。</h3><p class="dx-contact-sub" style="margin-top:10px">返信は2営業日以内を目安にお送りします。</p><button type="button" class="dx-contact-open-btn" data-contact-source="curry" data-close-contact>閉じる</button></div></div></div>'
# シリーズ入口（トップ／都道府県）用: 問い合わせモーダル付きフッター
FOOTER_CONTACT = FOOTER.replace("</body>", CONTACT_MODAL +
    '<script src="/assets/contact-modal.js?v=20261226b"></script></body>')
SIGNUP_BTN = ('<a class="btn btn-red" href="https://dx-taro.web.app/signup?plan=light">'
              'ライトプランで申し込む</a>')
PREF_CTA = f"""<section style="max-width:880px;margin:0 auto;padding:8px 20px 56px;text-align:center">
<h2 style="font-size:22px">この県の市町村ページ、あなたのお店に引き継げます。</h2>
<p>各市町村のページは1つの商圏に1店だけ、そのURLのまま本物のお店のページに引き継げます。ライトプラン月額3,800円（税別）で、引き継ぎの追加料金はありません。申し込みのときに、引き継ぎたいページのURLを書いてください。</p>
<p>{SIGNUP_BTN} {CONTACT_BUTTON}</p>
</section>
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
    title = f"{store}｜{pref}{city}のカレー屋 ― 普通のカレーライスをワンコインで"
    desc = (f"{pref}{city}のカレー屋・食堂「{store}」。{city}でカレーやランチをお探しなら、"
            f"お近くのカレー専門店として普通のカレーライスを普通に作ってワンコインでどうぞ。"
            f"お母さんの味のカレーライスを、毎日気軽に食べられます。")
    keywords = f"お母さんのライスカレー、{pref}、{city}、カレー屋、食堂、カレー、ライスカレー、カレーライス、カレー専門店、ワンコイン、ランチ"

    frames = ""
    for fi, (img, alt, step, big, small) in enumerate(FRAMES):
        cap = ""
        if big:
            cap = (f'<div class="cap"><span class="step">{esc(step)}</span>'
                   f'<p class="big">{esc(big)}</p>'
                   f'<p class="small">{esc(small)}</p></div>')
        frames += (f'<div class="frame"><img src="/base/assets/{img}?v=20261221" alt="{esc(alt.format(city=city))}" decoding="async" loading="eager"{' fetchpriority="high"' if fi == 0 else '' }>'
                   f'<div class="shade"></div>{cap}</div>\n')

    voice_cards = "".join(
        f'<div class="card"><h3>{esc(who)}</h3><p>「{esc(text)}」</p></div>\n'
        for who, text in VOICES)
    ingredient_cards = "".join(
        f'<div class="card"><h3>{esc(n)}</h3><p>{esc(d)}。{esc(pref)}の旬として、{esc(short)}店の鍋に入ります。</p></div>\n'
        for n, d in rotated)
    topping = TOPPING_REC[h_int(key, "topping") % len(TOPPING_REC)]
    shop_cards = "".join(
        f'<div class="shop-card" data-cat="{esc(cat)}"><div class="maker">{esc(maker)}</div><h3>{esc(name)}</h3>'
        f'<p>{esc(note)}</p><div class="pr">{esc(pr)}<small>（税込）</small></div>'
        f'<div class="stock">{esc(stock)}</div></div>\n'
        for maker, name, note, pr, cat, stock in SHOP_ITEMS)
    mother_cards = "".join(
        f'<div class="card"><h3>{esc(role)}</h3><p><strong>{esc(name)}</strong><br>{esc(quote)}</p><p>{esc(text)}</p>'
        f'<p class="mother-stars">{esc(stars)}</p></div>\n'
        for role, name, quote, text, stars in MOTHERS)
    roux_rows = "".join(
        f'<tr data-dow="{dow}"><th>{esc(day)}</th><td><strong>{esc(roux)}</strong></td>'
        f'<td>{esc(hot)}<br><span class="spice">{esc(spice)}</span></td><td>{esc(note)}</td></tr>\n'
        for dow, day, roux, hot, spice, note in ROUX_ROWS)

    open_hour = ["11:00", "11:00", "10:30", "11:30"][h_int(key, "open") % 4]
    close_hour = ["19:00", "20:00", "18:30", "19:30"][h_int(key, "close") % 4]

    ticker_items = ("<span>● 今日のルーは看板で発表</span><span>● ライスカレー500円 ワンコイン・税込</span>"
                    f"<span>● {esc(short)}店、今日も普通に営業中</span><span>● 麦茶は無料・おかわり自由</span>"
                    "<span>● 今日のルー、そのまま買えます</span>")
    neighbor_links = "".join(
        f'<a href="/curry/{n["slug"]}/">{esc(n["municipality"])}のカレー屋｜お母さんのライスカレー{esc(short_name(n["municipality"], n["prefecture"]))}店</a>' for n in neighbors)

    return head(title, desc, canonical, keywords=keywords) + f"""<div class="scrub" id="scrub">
<div class="scrub-stage"><div><a class="claim-chip claim-chip--scrub" href="#claim"><span class="cc-first">先着1店だけ</span><span>このURL、引き継げます</span><span class="cc-arrow">↓</span></a></div>
{frames}<div class="final" id="scrubFinal"><div>
<span class="badge">📅 <span data-today>本日</span> ― {esc(pref)}{esc(city)}</span>
<h1>{esc(short)}で、普通のカレーライスを<br>ワンコインで！</h1>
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
<a href="#menu">メニュー</a><a href="#roux">今日のルー</a><a href="#shop">物販コーナー</a><a href="#mothers">お母さんたち</a><a href="#about">お店について</a><a href="#access">アクセス</a><a href="#contact">お問い合わせ</a>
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
<figure class="hero-photo"><img src="/base/assets/9d8560c63c40a243.webp?v=20261221" alt="{esc(city)}じゃなくとも仕入れられるバーモンドカレーで作ったカレーライス" decoding="async" loading="eager"><figcaption>今日のカレー（イメージ）。じゃがいも、にんじん、玉ねぎ、お肉。以上です。</figcaption></figure>
</section>
<section id="concept">
<div class="sec-head"><span class="no">CONCEPT</span><h2>やっぱり日本人はこれが好き！</h2></div>
<p class="sec-lead">特別なルーや具材は一切使いません。箱の裏に書いてある通りに作ります。アレンジもしません。日本人はこれで育ったから、この味を丁寧に作り上げます！</p>
<div class="cards">
<div class="card"><h3>正直 01 ― ルーは市販品です</h3><p>隠しません。今日のルーは店頭の看板と店内の棚に、そのまま書いてあります。バーモントの日もあれば、ジャワの日もあります。お楽しみに。</p></div>
<div class="card"><h3>正直 02 ― 作り方は箱の裏通り</h3><p>水の量も、煮込む時間も、箱の裏の指示通り。余計なことをしないのがコツです。ただし野菜の切り方と火加減だけは、お母さんの腕の見せどころ。</p></div>
<div class="card"><h3>正直 03 ― 具は普通の大きさ</h3><p>じゃがいもはゴロッと、にんじんは輪切り、玉ねぎはくし切り。給食と実家の中間くらいの、誰もが知っているあのカレーです。</p></div>
</div>
<div class="note"><p style="margin:0">店主のことば：<b>「高い材料を使えば美味しくなるのは当たり前。普通の材料で、普通に美味しいのが一番むずかしいのよ」</b>——だから毎日、真剣に普通です。</p></div>
</section>
{FLOW_BAND.replace('%%CITY%%', esc(city))}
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
<li><span class="nm">ホットコーヒー</span><small>食後にどうぞ。普通のコーヒーです。</small><span class="p">200円</span></li>
</ul>
</div>
<div class="topping-sim">
<h3>トッピング・シミュレーター</h3>
<p>タップして盛ってみてください。お会計の目安がその場で分かります。注文は店頭で「これ全部のせて」と言うだけ。</p>
<div class="topping-btns">
<button type="button" class="topping-btn" data-price="250" data-name="とんかつ">とんかつ +250円</button>
<button type="button" class="topping-btn" data-price="200" data-name="唐揚げ（3個）">唐揚げ（3個） +200円</button>
<button type="button" class="topping-btn" data-price="80" data-name="ゆで卵">ゆで卵 +80円</button>
<button type="button" class="topping-btn" data-price="120" data-name="とろけるチーズ">とろけるチーズ +120円</button>
<button type="button" class="topping-btn" data-price="150" data-name="ウインナー（2本）">ウインナー（2本） +150円</button>
<button type="button" class="topping-btn" data-price="130" data-name="コロッケ">コロッケ +130円</button>
<button type="button" class="topping-btn" data-price="0" data-name="福神漬け大盛り">福神漬け大盛り 無料</button>
<button type="button" class="topping-btn" data-price="50" data-name="らっきょう（5粒）">らっきょう（5粒） +50円</button>
</div>
<p class="topping-total">あなたのカレー <strong><span id="toppingTotal">500</span>円（税込）</strong></p>
<p class="topping-note" id="toppingNote">ライスカレー 500円のみ。トッピングなしも立派な完成形です。</p>
<p class="topping-note">※ とんかつ・唐揚げは揚げたてをお出しするので、混雑時は少しお時間をいただきます。「全部のせ」は合計が自動で出ます。遠慮なくどうぞ。</p>
</div></section>
{ROUX_BAND}
<section id="roux">
<div class="sec-head"><span class="no">TODAY'S ROUX</span><h2>今日のルー</h2></div>
<p class="sec-lead">ルーは曜日ごとに決まっています。でもたまに、お母さんの気まぐれで変わります。最終確認は{esc(short)}店の店頭の看板で。看板が正解です。</p>
<table class="roux-table">
{roux_rows}</table>
<div class="cards">
<div class="card"><h3>ハウス食品 バーモントカレー</h3><p>りんごとハチミツのまろやかさ。日本中の「家のカレー」の基準みたいな存在です。甘口はお子様カレーの日にも登場。</p></div>
<div class="card"><h3>ハウス食品 ジャワカレー</h3><p>バーモントの兄弟分で、こちらは大人の辛さ。ローストオニオンの深みがあって、とんかつとの相性が抜群です。</p></div>
<div class="card"><h3>エスビー食品 ゴールデンカレー</h3><p>スパイス感がしっかり立つ、老舗の味。昭和の洋食屋さんを思い出す香りで、常連さんに根強い人気があります。</p></div>
</div>
</section>
{IMA_SEC}{AD_TAPE}{RED_TAPE}
<section id="shop">
<div class="sec-head"><span class="no">SHOP CORNER</span><h2>物販コーナー「今日のルー、買えます」</h2></div>
<p class="sec-lead">レジ横の小さな棚が物販コーナーです。お店で使っているのと、まったく同じルー。「今日の味、家でも作りたい」——その言葉が一番うれしいんです。</p>
<figure class="shop-photo"><img src="/base/assets/70eabf6f381c0252.webp?v=20261221" alt="{esc(city)}のカレー屋の物販コーナーのルー棚" loading="lazy" decoding="async"><figcaption>カウンター6席と、レジ横のルー棚。お会計ついでにどうぞ。</figcaption></figure>
<div class="shop-filters" role="group" aria-label="物販コーナーの絞り込み">
<button type="button" class="shop-filter is-on" data-filter="all">全部</button>
<button type="button" class="shop-filter" data-filter="amakuchi">甘口</button>
<button type="button" class="shop-filter" data-filter="chukara">中辛</button>
<button type="button" class="shop-filter" data-filter="karakuchi">辛口</button>
<button type="button" class="shop-filter" data-filter="sonota">その他</button>
</div>
<div class="shop-grid">
{shop_cards}</div>
<p class="sec-lead">※ 物販は店頭のみ。お取り置きはお問い合わせフォームからどうぞ。「今日食べたルーと同じのください」が一番簡単な頼み方です。</p>
</section>
{FLOW_BAND2.replace('%%CITY%%', esc(city))}
<section id="mothers">
<div class="sec-head"><span class="no">OUR MOTHERS</span><h2>お母さんたち</h2></div>
<p class="sec-lead">スタッフは全員、強めのアフロの被り物に割烹着とエプロン、ひざ下のスカート、白いソックスにサンダルという「昭和のお母さんスタイル」で統一しています。誰か特定のキャラクターではなく、昭和の台所にいた、懐かしいお母さんそのもののイメージです。声は大きいけど、怒ってません。そういう声なんです。</p>
<div class="owner">
<div class="photo"><img src="/base/assets/3acd9457e246a5fb.webp?v=20261221" alt="{esc(city)}のカレー屋のお母さんたちが並ぶ店内" loading="lazy" decoding="async"></div>
<div class="voice">
<div class="who">左から：よしこ、けいこ、みちこ、さちこ<small>全員アフロ強め、エプロン常備、声量は標準装備</small></div>
<blockquote><p>正直に言います：お母さんたちは「お母さんスタイル」のユニフォームを着たスタッフです。本当の親子ではありません。でも「ちゃんと食べた？」と聞く気持ちと、帰り際に「気をつけてね」と言う気持ちは、本物のお母さんと同じつもりでやっています。</p></blockquote>
<ul class="mekiki">
<li><span class="k">約束</span><span><strong>売り切れたら閉めます。</strong>その日に作った分だけ。閉店時間が早い日は「売り切れ」の札が出ています。</span></li>
<li><span class="k">約束</span><span><strong>子どもの「ただいま」を歓迎します。</strong>学校帰りに寄れる店でありたい。お子様カレーは甘口の日に、お小遣いで払える値段にしています。</span></li>
</ul>
</div>
</div>
<div class="cards">
{mother_cards}</div></section>
<section id="about">
<div class="sec-head"><span class="no">ABOUT</span><h2>お店について</h2></div>
<p class="sec-lead">{esc(scene)}にある、カウンター6席とテーブル2つの小さな店です。</p>
<div class="cards">
<div class="card"><h3>1. 値段はワンコインを守ります</h3><p>500円で出すために、品数は少なく、席数も少なく。無理のない範囲で、長く続けられる店にします。</p></div>
<div class="card"><h3>2. 売り切れたら閉めます</h3><p>その日に作った分だけ。閉店時間が早い日は「売り切れ」の札が出ています。ごめんなさい、また明日。</p></div>
<div class="card"><h3>3. 子どもの「ただいま」を歓迎します</h3><p>学校帰りに寄れる店でありたい。お子様カレーは甘口の日に、お小遣いで払える値段にしています。</p></div>
</div>
<div class="note"><p style="margin:0"><strong>はじまりの話</strong><br>店主のよしこが、定年後に「何か近所のためになることがしたい」と始めた店です。料理の腕には自信がありましたが、特別なレシピはありませんでした。ある日、近所の子に言われたんです。「よしこさんのカレー、給食より美味しいけど、家と同じ味がする」。<br>それで決めました。家の味でいい。いや、家の味がいい。市販のルーを堂々と使い、日替わりで楽しんでもらう。看板に今日のルーを大きく書くのは、「今日は何かな」と前を通る人の小さな楽しみになればと思ってのことです。</p></div>
<figure class="about-photo"><img src="/base/assets/3be904c2daac891b.webp?v=20261221" alt="{esc(city)}のカレー屋のお店の外観" loading="lazy" decoding="async"><figcaption>お店の外観。大きな看板と、今日のルーを書いた黒板が目印です。</figcaption></figure>
</section>
<section id="access">
<div class="sec-head"><span class="no">ACCESS</span><h2>アクセス・営業時間</h2></div>
<p class="sec-lead">{esc(pref)}{esc(city)}、{esc(scene)}です。大きな看板と、今日のルーを書いた黒板が目印です。</p>
<div class="morning"><ul class="info-list">
<li><span>店名</span>{esc(store)}</li>
<li><span>所在地</span>{esc(pref)}{esc(city)}内（{esc(scene)}）</li>
<li><span>営業時間</span>{open_hour} 〜 {close_hour}（売り切れ次第、早じまいあり）</li>
<li><span>定休日</span>日曜日</li>
<li><span>席数</span>カウンター6席、テーブル2卓（8席）</li>
<li><span>お支払い</span>現金・交通系IC・各種QR決済 ※ワンコインなので現金が一番早いです</li>
<li><span>連絡</span>お電話は置いていません。お問い合わせは下のフォームからお願いします。</li>
</ul>
<p class="sec-lead">駐車場はありません。近隣のコインパーキングをご利用ください。自転車は店頭のスペースへどうぞ。</p></div>
</section>
<section id="voices">
<div class="sec-head"><span class="no">VOICES</span><h2>お客さんの声</h2></div>
<p class="sec-lead">常連さんも、初めての人も。帰り際のひとことが、この店の給料みたいなものです。</p>
<div class="cards">
{voice_cards}</div></section>
<section id="faq">
<div class="sec-head"><span class="no">FAQ</span><h2>よくある質問</h2></div>
<div class="faq">
<details><summary>本当に市販のルーなんですか？</summary><p>本当に市販品です。今日のルーは店頭の看板と店内の棚に、そのまま書いてあります。隠し味もアレンジもありません。箱の裏通りに、野菜の切り方と火加減だけ丁寧に作っています。</p></details>
<details><summary>予約はできますか？</summary><p>お食事のご予約は受けていません。ご来店順にご案内します。物販コーナーのルーのお取り置きは、お問い合わせフォームから前日までにご連絡ください。</p></details>
<details><summary>子どもと一緒でも大丈夫ですか？</summary><p>大歓迎です。土曜は甘口と中辛の2鍋の日で、お子様カレー（350円・おまけのゼリー付き）があります。学校帰りの「ただいま」も待っています。</p></details>
<details><summary>テイクアウトはできますか？</summary><p>ルーとごはんを分けた容器でお持ち帰りできます。混雑時は少しお時間をいただくことがあります。今日のルーを家で作りたい方は、物販コーナーで同じルーが買えます。</p></details>
<details><summary>売り切れることはありますか？</summary><p>その日に作った分だけなので、売り切れ次第閉店です。閉店時間が早い日は「売り切れ」の札が出ています。ごめんなさい、また明日どうぞ。</p></details>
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
<h2>この店、<br>あなたのお店に引き継げます。</h2>
<p>「{esc(city)}　カレー屋」で検索して、このページが出てきましたか。「お母さんのライスカレー」は、DX-taroのサイト見本をもとに作られた架空の店舗ページです。今ご覧になられたということは検索で目に入ったということかと思います。このように「じぶんでサイト作成」でサイトを作るとドメインパワーでSEO対策が簡単に万全にすることが可能です。じぶんでサイト作成を使うとこのURLをそのまま引き継ぐことが可能です。店名やサイトもじぶんの思いのままに変更できます。また、この「お母さんのライスカレー」で店名そのままやることも可能です。ただし「お母さんのライスカレー〇〇店」でお願いします。市販のルーを、箱の裏通りに作る。コンセプトもここに書かれているので簡単に始められますね！</p>
<p class="claim-price">ライトプラン月額3,800円（税別）で、引き継ぎの追加料金はありません。</p>
<ol class="claim-steps">
<li>申し込みのときに、このURLを書いてください（下のボタンで自動で入ります）</li>
<li>契約後、このURLをあなたのお店のページのURLとしてご利用頂けます。</li>
<li>導入後はAIと話して、店名もメニューも自由に編集できます。</li>
</ol>
<p class="claim-url">{canonical}</p>
<p><a class="btn btn-red" href="https://dx-taro.web.app/signup?claim={urllib.parse.quote(canonical, safe='')}">このURLで申し込む</a></p>
<p><a class="btn claim-btn2" href="/curry/business/">ビジネス視点での考え方はこちら →</a></p>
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
    title = f"{pref}のカレー屋一覧｜お母さんのライスカレー 全{len(rows)}市町村"
    desc = (f"{pref}の「お母さんのライスカレー」のお店一覧。{pref}でカレーやランチをお探しなら、"
            f"お近くのカレー専門店で市町村ごとにご覧ください。普通のカレーライスを普通に作って"
            f"ワンコインでどうぞ。お母さんの味のカレーライスを、毎日気軽に食べられます。")
    keywords = f"お母さんのライスカレー、{pref}、カレー屋、食堂、カレー、ライスカレー、カレーライス、カレー専門店、ワンコイン、ランチ"
    items = "".join(f'<li><a href="/curry/{r["slug"]}/">{esc(r["municipality"])}のカレー屋｜お母さんのライスカレー{esc(short_name(r["municipality"], r["prefecture"]))}店</a></li>\n' for r in rows)
    return head(title, desc, canonical, contact=True, keywords=keywords) + f"""<header class="site"><div class="noren">
<div class="mark">母</div>
<div><div class="name">お母さんのライスカレー {esc(pref)}</div><div class="sub">全{len(rows)}市町村に、お母さんのライスカレー。</div></div>
<nav class="main"><a href="/curry/">全国の店舗一覧</a><a href="/builder/">じぶんでサイト作成</a></nav>
</div></header>
{RED_TAPE}
<main>
<section><div class="sec-head"><span class="no">STORES</span><h1>{esc(pref)}のカレー屋一覧</h1></div>
<p class="sec-lead">{esc(pref)}の全{len(rows)}市町村に、お母さんのライスカレーの店ページがあります。お住まいの市町村の店をどうぞ。</p>
<ul class="index-list">
{items}</ul></section>
{PREF_CTA}</main>
""" + FOOTER_CONTACT


def index_page(prefs, total):
    canonical = f"{SITE}/curry/"
    title = f"全国のカレー屋一覧｜お母さんのライスカレー 全{total}市町村"
    desc = (f"全国のカレー屋一覧。お母さんのライスカレーは全国{total}市町村に店ページを持つ"
            f"架空のカレー屋・食堂です。普通のカレーライスを普通に作ってワンコインでどうぞ。"
            f"お母さんの味のカレーライスを、毎日気軽に食べられます。")
    keywords = "お母さんのライスカレー、全国、カレー屋、食堂、カレー、ライスカレー、カレーライス、カレー専門店、ワンコイン、ランチ"
    items = "".join(
        f'<li><a href="/curry/{slug}/">{esc(pref)}（{len(rows)}店）</a></li>\n'
        for pref, slug, rows in prefs)
    return head(title, desc, canonical, contact=True, keywords=keywords) + f"""<header class="site"><div class="noren">
<div class="mark">母</div>
<div><div class="name">お母さんのライスカレー 全国</div><div class="sub">全国{total}市町村に、お母さんのライスカレー。</div></div>
<nav class="main"><a href="/base/">Base一覧</a><a href="/builder/">じぶんでサイト作成</a></nav>
</div></header>
{RED_TAPE}
<main>
<section><div class="sec-head"><span class="no">ALL STORES</span><h1>全国のカレー屋一覧</h1></div>
<p class="sec-lead">お母さんのライスカレーは、全国{total}市町村すべてに店ページがある架空のカレー屋です。市販のルーを、箱の裏通りに作る。日替わり、ワンコイン。あなたの市町村のお母さんのライスカレーをどうぞ。</p>
<ul class="index-list">
{items}</ul></section>
<section><div class="note">
<h2 style="font-size:22px">お母さんのライスカレーについて</h2>
<p>この全国展開は、DX-taro「じぶんでサイト作成」の見本（Base）であるお母さんのライスカレーを、全国の市町村に広げたものです。各市町村のページは、1つの商圏に1店だけ、そのURLのまま本物のお店のページに引き継げます。店名そのままの場合は「お母さんのライスカレー〇〇店」でお願いします。ライトプラン月額3,800円（税別）で、引き継ぎの追加料金はありません。申し込みのときに、引き継ぎたいページのURLを書いてください。</p>
<p><a class="btn btn-red" href="/builder/">じぶんでサイト作成を見る</a> {SIGNUP_BTN} {CONTACT_BUTTON}</p>
</div></section>
</main>
""" + FOOTER_CONTACT


def business_page():
    return ('<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>このURL、ビジネス視点で見ると。｜お母さんのライスカレー</title>\n<link rel="icon" href="/dx-taro-icon.ico?v=20261227" sizes="any">\n<link rel="icon" type="image/png" sizes="192x192" href="/dx-taro-icon-192.png?v=20261227">\n<link rel="icon" type="image/png" sizes="48x48" href="/dx-taro-icon-48.png?v=20261227">\n<link rel="icon" type="image/svg+xml" href="/dx-taro-icon.svg?v=20261227">\n<link rel="icon" type="image/png" sizes="32x32" href="/dx-taro-icon-32.png?v=20261227">\n<link rel="apple-touch-icon" href="/dx-taro-apple-touch-icon.png?v=20261227">\n<meta name="description" content="お母さんのライスカレーの全国展開ページを、ビジネス視点で見ると。チェーン店が強い中で、検索に出てくるURLと「お母さんのライスカレー」という名前を、月額3,800円（税別）で使える企画の考え方。">\n<link rel="canonical" href="https://dx-taro.com/curry/business/">\n<meta property="og:type" content="website">\n<meta property="og:title" content="このURL、ビジネス視点で見ると。｜お母さんのライスカレー">\n<meta property="og:description" content="検索に出てくるURLと「お母さんのライスカレー」という名前を、月額3,800円（税別）で使える企画を、ビジネス視点で。">\n<meta property="og:url" content="https://dx-taro.com/curry/business/">\n<meta property="og:image" content="https://dx-taro.com/base/assets/9d8560c63c40a243.webp?v=20261221">\n<meta name="twitter:card" content="summary_large_image">\n<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({\'gtm.start\':new Date().getTime(),event:\'gtm.js\'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!=\'dataLayer\'?\'&l=\'+l:\'\';j.async=true;j.src=\'https://www.googletagmanager.com/gtm.js?id=\'+i+dl;f.parentNode.insertBefore(j,f);})(window,document,\'script\',\'dataLayer\',\'GTM-MV2Q72HJ\');</script>\n<style>:root{--main:#be3a1e;--accent:#e8a33d;--cream:#fff8e6;--ink:#3b2410;--line:#ebd6a4;--mark:#ffd9a0}\n*{box-sizing:border-box}body{margin:0;font-family:"Hiragino Kaku Gothic ProN","Noto Sans JP",sans-serif;color:var(--ink);background:var(--cream);line-height:1.9}\nheader{background:var(--main);color:#fff;padding:14px 20px;font-weight:900;letter-spacing:.04em}\nheader small{display:block;font-weight:700;opacity:.85;font-size:12px;letter-spacing:.25em}\nmain{max-width:760px;margin:0 auto;padding:36px 20px 64px}\n.kick{color:var(--accent);font-weight:900;letter-spacing:.3em;font-size:12px}\nh1{font-family:"Hiragino Mincho ProN","Yu Mincho",serif;font-size:clamp(28px,6vw,44px);line-height:1.35;margin:10px 0 18px}\n.lead{font-size:17px;font-weight:700}\nsection{background:#fff;border:1px solid var(--line);border-radius:18px;padding:26px 26px 10px;margin:26px 0}\nh2{font-family:"Hiragino Mincho ProN","Yu Mincho",serif;font-size:23px;line-height:1.45;margin:0 0 12px;color:var(--main)}\n.no{color:var(--accent);font-weight:900;letter-spacing:.25em;font-size:12px}\np{margin:0 0 16px}\nstrong.hl{background:linear-gradient(transparent 62%,var(--mark) 62%)}\n.claim{background:var(--main);color:#fff;border-radius:18px;padding:28px 26px;margin:34px 0}\n.claim h2{color:#fff}.claim .price{font-size:20px;font-weight:900}\n.btn{display:inline-block;background:#fff;color:var(--main);font-weight:900;text-decoration:none;border-radius:999px;padding:12px 26px;margin:8px 0}\n.note{font-size:13px;opacity:.9}\nfooter{text-align:center;font-size:12.5px;color:#666;padding:20px;line-height:1.8}\n.back{font-weight:800;color:var(--main)}\n</style></head>\n<body>\n<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-MV2Q72HJ" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript><header><small>全国展開シリーズ</small>お母さんのライスカレー</header><main>\n<p class="kick">BUSINESS VIEW</p><h1>このURL、ビジネス視点で見ると。</h1><p class="lead">今、街を見渡すとほぼチェーン店で溢れかえっており、そのチェーン店が強い中で、この企画は、様々なビジネス要素を含んだ企画となっております。</p>\n<section><span class="no">01 / SEO</span><h2>検索に出てくるURLを、そのまま使える。</h2><p>まずは、SEOに特化している事で、このURLを使い、その地域での主力なキーワードで上位表示されるところが出て来ます。</p>\n<p>SEOは専門業でも、必ずトップに出しますというのは至難の技。トップでなくとも1ページ目に出てくる事が大切ですが、かなり難しい。これを個々のお店でやるとそもそもドメインに力がないから、より難しい事になります。</p>\n<p>それを、上がってきたドメインを<strong class="hl">月額3,800円</strong>で使えるというのは、経営目線としては最高に価値のあるものです。</p></section><section><span class="no">02 / NAME</span><h2>「お母さんのライスカレー」という名前ごと、使ってしまう。</h2><p>また、冒頭にも書いたように、このチェーン店が強い中で、このURLを使いお店のPRに使うという使い方の他に、この「お母さんのライスカレー」を名前として使ってしまう方法です。</p>\n<p>全国に名前を出している「お母さんのライスカレー」が、全国の地名のカレー検索で上がってきているので、今日はマックにする？ココイチにする？\u3000それとも、お母さんのカレーにする？と、チェーン店と肩を並べるような認知度のお店をやることが可能になります。これはビジネス視点としては非常に強い吸引力となりうると考えられ、その地域で1店舗だけ、という形もそのまま強さになります。さらにこれが月額3,800円で使えるというのは、ビジネス視点で見ても非常に強力ではないでしょうか。</p></section><section><span class="no">03 / FRESH</span><h2>今日のルーを、自分の枠から届ける。</h2><p>また、この3,800円で、その広告枠に、毎日が新鮮な広告を簡単に届けられるようになる。今日のルーも、明日のルーも、その日の朝にサイトへ掲載できます。ブログ記事だって簡単に書けるので、「じぶんでサイト作成」を使えば、もはやSNSを弄るようにサイトを作り上げて行くことが出来ます。</p></section><section><span class="no">04 / VIEW</span><h2>あくまで、1つの視点として。</h2><p>ビジネス視点として考える上での、あくまでも１つの視点としてお伝え出来たらなと思います。</p></section>\n<div class="claim"><h2>先着1店だけ、このURLを引き継げます。</h2>\n<p class="price">ライトプラン月額3,800円（税別）で、引き継ぎの追加料金はありません。</p>\n<p><a class="btn" href="https://dx-taro.com/builder/">じぶんでサイト作成を見る</a></p>\n<p class="note">※ 1つの市町村につき1店だけです。検索順位を保証するものではありません。申し込みだけでは反映されません。仮置きもされませんので、後から申し込んだ方が先に決済された場合、取れない場合がございます。申し込み後に速やかに決済される事をおすすめ致します。</p></div>\n<p><a class="back" href="/curry/">← お母さんのライスカレー 全国の店舗一覧へ</a></p></main>\n<footer>このページは「じぶんでサイト作成」で作ったページです。<br>運営：Everyone\'s合同会社</footer></body></html>').replace(
        "</style></head>",
        '</style><link rel="stylesheet" href="/assets/contact-modal.css?v=20261226b"></head>'
    ).replace(
        '<p><a class="btn" href="https://dx-taro.com/builder/">じぶんでサイト作成を見る</a></p>',
        '<p><a class="btn" href="https://dx-taro.com/builder/">じぶんでサイト作成を見る</a> '
        '<a class="btn" href="https://dx-taro.web.app/signup?plan=light">ライトプランで申し込む</a> '
        + CONTACT_BUTTON + '</p>'
    ).replace(
        "</body>",
        CONTACT_MODAL + '<script src="/assets/contact-modal.js?v=20261226b"></script></body>'
    )


def main():
    rows = list(csv.DictReader(open(CSV_PATH, encoding="utf-8")))
    assert len(rows) == 1741, len(rows)
    prefs = OrderedDict()
    for r in rows:
        prefs.setdefault(r["prefecture_slug"], (r["prefecture"], []))[1].append(r)

    urls = [f"{SITE}/curry/", f"{SITE}/curry/business/"]
    total_bytes = 0
    for pref_slug, (pref, prows) in prefs.items():
        urls.append(f"{SITE}/curry/{pref_slug}/")
        for i, r in enumerate(prows):
            neighbors = seo_common.neighbor_rows(r, 6) or [prows[(i + k) % len(prows)] for k in (1, 2, 3, 4, 5, 6) if len(prows) > 1]
            page = future_common.apply_future(seo_common.enhance_store(store_page(r, neighbors), "curry", r), "curry")
            path = os.path.join(OUT, r["slug"], "index.html")
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(page)
            total_bytes += len(page.encode())
            urls.append(f"{SITE}/curry/{r['slug']}/")
        ppath = os.path.join(OUT, pref_slug, "index.html")
        with open(ppath, "w", encoding="utf-8") as f:
            f.write(future_common.apply_future(seo_common.enhance_pref(pref_page(pref, pref_slug, prows), "curry", pref, pref_slug, prows), "curry"))

    os.makedirs(os.path.join(OUT, "business"), exist_ok=True)
    with open(os.path.join(OUT, "business", "index.html"), "w", encoding="utf-8") as f:
        f.write(future_common.apply_future(seo_common.enhance_business(business_page(), "curry"), "curry"))

    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(future_common.apply_future(seo_common.enhance_index(index_page([(p, s, rs) for s, (p, rs) in prefs.items()], len(rows)), "curry"), "curry"))

    # sitemap: curry エントリを差し替え
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    sm = re.sub(r"<url><loc>https://dx-taro\.com/curry/[^<]*</loc></url>\n?", "", sm)
    entries = "".join(f"<url><loc>{u}</loc></url>\n" for u in urls)
    if "</urlset>" in sm:  # 分割後は tools/build-sitemaps.py で再生成
        sm = sm.replace("</urlset>", entries + "</urlset>")
    with open(sm_path, "w", encoding="utf-8") as f:
        f.write(sm)

    print(f"stores={len(rows)} prefs={len(prefs)} urls={len(urls)} "
          f"avg_page={total_bytes // len(rows)}B total_html={total_bytes / 1048576:.1f}MB")


if __name__ == "__main__":
    main()
