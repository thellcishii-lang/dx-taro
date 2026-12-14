#!/usr/bin/env python3
"""八百屋まる八 全国市町村店ページ生成（全部スクラブ版）。

tools/municipalities.csv の全市町村について
maruhachi/<pref-slug>/<city-slug>/index.html を生成し、
maruhachi/index.html（都道府県一覧）、maruhachi/<pref-slug>/index.html、
sitemap.xml の maruhachi エントリを更新する。
共有CSS/JSは maruhachi/assets/、画像は /base/assets/ を共用する。
"""
import csv
import hashlib
import html
import os
import re
import sys
import urllib.parse
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "tools", "municipalities.csv")
OUT = os.path.join(ROOT, "maruhachi")
SITE = "https://dx-taro.com"
GTM = "GTM-MV2Q72HJ"

# 地方ごとの地場産品（本文の地域差）
REGION_PRODUCE = {
    "北海道": [("じゃがいも", "男爵とキタアカリ。ほくほく感が違います"), ("玉ねぎ", "北見の大地で育った甘い玉ねぎ"), ("とうもろこし", "糖度の高さは北の大地の自慢"), ("にんじん", "色の濃い、甘みにんじん")],
    "東北": [("りんご", "蜜の入った食べごろを選びます"), ("ねぎ", "鍋の季節に欠かせない太ねぎ"), ("白菜", "霜に当たって甘くなった白菜"), ("さくらんぼ", "初夏の宝石。時期が来たら即並びます")],
    "関東": [("葉付き大根", "朝掘り。葉までおいしい"), ("ほうれん草", "根元の赤い甘いやつ"), ("ねぎ", "焼いても鍋でも主役級"), ("小松菜", "シャキッと新鮮な地場もの")],
    "中部": [("白菜", "鍋に、漬物に。冬の主役"), ("りんご", "高原の寒暖差が甘さを育てます"), ("レタス", "朝採りのシャキシャキ感"), ("みかん", "太陽を浴びた甘酸っぱさ")],
    "近畿": [("九条ねぎ", "香りの良さは別格です"), ("水菜", "鍋にもサラダにも"), ("みかん", "有田の太陽が詰まってます"), ("たけのこ", "春の知らせ。掘りたてが命")],
    "中国": [("レモン", "瀬戸内の香り高いレモン"), ("白菜", "甘みのある冬白菜"), ("ねぎ", "薬味から鍋まで万能"), ("ぶどう", "大粒で甘い、贈答にも")],
    "四国": [("温州みかん", "小玉で甘い。当たりのロット"), ("なす", "艶々。揚げ浸し日和"), ("ゆず", "香りが立つ、冬の名脇役"), ("さつまいも", "ねっとり甘い鳴門の味")],
    "九州・沖縄": [("温州みかん", "甘さ濃厚、冬の定番"), ("さつまいも", "紅はるかの甘さは格別"), ("ゴーヤー", "苦みがクセになる南の味"), ("マンゴー", "夏の贈答の王様")],
}
# 特売カード（画像はBase資産を共用）
DEALS = [
    ("完熟トマト", "樹で赤くなってから採った本物の完熟。皮が薄くて、かじると甘みが広がります。", "f9b681d25bfb4072.jpg", "真っ赤に熟したトマトの山", 380, "4個入り"),
    ("春キャベツ", "巻きがふんわり、葉がやわらかい今だけの味。生で千切りが一番です。", "696cff01db3d2ace.jpg", "ずっしり重い春キャベツ", 250, "1玉"),
    ("いちご「とちあいか」", "酸味が少なくて甘さが濃い。お子さんのおやつに、そのままどうぞ。", "d3181ffc082c9e69.jpg", "艶のある真っ赤ないちご", 680, "1パック"),
    ("店先の旬野菜セット", "今朝市場で選んだ旬を詰め合わせ。迷ったらこれで間違いなし。", "3bd6b0a02062d0c6.jpg", "色とりどりの野菜が並ぶ店先", 1280, "1セット"),
]
LEADS = [
    "毎朝5時、市場で自分の目で見て、手で触って選んだ野菜と果物だけを並べています。{city}の食卓に、今朝の旬を届けます。",
    "{city}で暮らす人の台所を支える八百屋です。仕入れは毎朝、目利きの手で一つずつ確かめてから。",
    "値札は店主の手書き。今朝の仕入れが、そのまま今日の品揃えです。{city}の今日の食卓は、ここから始まります。",
]
LOCAL_TEXT = [
    "{pref}{city}の季節は、店先の顔ぶれで分かります。地場のものは地場で。{produce}をはじめ、その時期いちばん旨いものを並べます。",
    "{city}のまわりで育った野菜は、鮮度が違います。{produce}など、{region}の恵みを中心に、旬の移ろいを店先でお伝えします。",
    "遠くから運ぶより、近くで採れたものを。{pref}{city}店では{produce}といった地元の味を大切にしています。",
]
FRAMES = [
    ("311c7ec904af3309.jpg", "早朝の市場に並ぶ野菜のコンテナ", "朝5時 ― 市場", "一日は、市場から始まる。", "まだ暗いうちに市場へ。今日並べる野菜は、ここで決まります。"),
    ("7f7a95d332aad3b8.webp", "店主の手が完熟トマトを確かめる様子", "目利き ― 店主の手", "目で見て、手で触って、選ぶ。", "重さ、張り、香り。市場の手は、ごまかしがききません。"),
    ("f9b681d25bfb4072.jpg", "完熟トマトのクローズアップ", "旬 ― 完熟", "樹で熟したものだけを、連れて帰る。", "今日の主役は完熟トマト。皮の薄さと甘さで選びました。"),
    ("222bccc1cef4fdb5.jpg", "朝の光の中で店先に並ぶ野菜", "開店 ― 店先", "9時、店先に並ぶ。", "値札は店主の手書き。今朝の仕入れが、そのまま今日の品揃えです。"),
    ("d6362196176a0507.webp", "商店街の通り", "地元 ― {city}", "{city}の台所を、支える。", "「いらっしゃい」の声が響く、いつもの通りで待っています。"),
    ("3bd6b0a02062d0c6.jpg", "色とりどりの野菜が並ぶ、まる八の店先", "", "", ""),
]


def h_int(key, salt=""):
    return int(hashlib.sha256((key + salt).encode()).hexdigest()[:8], 16)


def price(base, key, salt):
    # 決定的に ±20% 程度、8円刻み（末尾8の八百屋価格）
    delta = (h_int(key, salt) % 41 - 20) / 100.0
    v = int(base * (1 + delta))
    return max(58, v - (v % 10) + 8)


def esc(s):
    return html.escape(s, quote=True)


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
<meta property="og:image" content="https://dx-taro.com/base/assets/f9b681d25bfb4072.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg">
<link rel="stylesheet" href="/maruhachi/assets/maruhachi.css">
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM}');</script>
<!-- End Google Tag Manager -->
</head>
<body>
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
"""


IMA_SEC = """<section class="ima-sec"><p class="ima-kick">八百屋は毎日が新線が売り！<br>情報も毎日が新鮮に！</p><h2>お店のサイトが、広告になる！</h2><p class="ima-lead">今日の入荷も、特売も、オススメだって、その日の朝にサイトへ掲載！</p><p style="margin:36px 0 0"><a href="https://dx-taro.com/builder/" target="_blank" rel="noopener" style="display:inline-block;background:#ff5a00;color:#fff;font-weight:900;font-size:clamp(17px,2.4vw,22px);padding:18px 38px;border-radius:999px;text-decoration:none;box-shadow:0 10px 30px rgba(0,0,0,.35)">DX-taro じぶんでサイト作成で作ってみる →</a></p></section>"""


FOOTER = """<footer class="dxfoot"><div class="dx-tape"><div>AGNOSTIC AI ◆ DX-TARO. ◆ 業務のDX化を、AIで加速させる ◆ AIに頼むだけ ◆ AI-DXシステム ◆ AGNOSTIC AI ◆ DX-TARO. ◆ 業務のDX化を、AIで加速させる ◆ AIに頼むだけ ◆ AI-DXシステム ◆ AGNOSTIC AI ◆ DX-TARO. ◆ 業務のDX化を、AIで加速させる ◆ AIに頼むだけ ◆ AI-DXシステム ◆ AGNOSTIC AI ◆ DX-TARO. ◆ 業務のDX化を、AIで加速させる ◆ AIに頼むだけ ◆ AI-DXシステム ◆ </div></div><div class="dx-vtape">AGNOSTIC AI ◆ DX-TARO. ◆ AI-DX SYSTEM ◆ 業務のDX化を、AIで加速させる ◆ AGNOSTIC AI ◆ DX-TARO. ◆ AI-DX SYSTEM ◆ 業務のDX化を、AIで加速させる ◆ AGNOSTIC AI ◆ DX-TARO. ◆ AI-DX SYSTEM ◆ 業務のDX化を、AIで加速させる ◆ AGNOSTIC AI ◆ DX-TARO. ◆ AI-DX SYSTEM ◆ 業務のDX化を、AIで加速させる ◆ </div><div class="dxf-rings" aria-hidden="true">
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
<script src="/maruhachi/assets/maruhachi.js"></script>
</body>
</html>
"""


def store_page(row, neighbors):
    pref, city, region = row["prefecture"], row["municipality"], row["region"]
    slug = row["slug"]
    key = row["jis_code"]
    store = f"八百屋まる八 {city}店"
    produce = REGION_PRODUCE.get(region, REGION_PRODUCE["関東"])
    lead = LEADS[h_int(key, "lead") % len(LEADS)].format(city=city)
    local = LOCAL_TEXT[h_int(key, "local") % len(LOCAL_TEXT)].format(
        pref=pref, city=city, region=region, produce=produce[0][0])
    canonical = f"{SITE}/maruhachi/{slug}/"
    title = f"{store}｜{pref}{city}の八百屋 ― 今朝仕入れたものが、今日いちばん旨い"
    desc = f"{pref}{city}の八百屋まる八{city}店。毎朝市場で目利きが選ぶ旬の野菜と果物、本日の特売、配達のご案内。{produce[0][0]}など{region}の旬も並びます。"

    frames = ""
    for img, alt, step, big, small in FRAMES:
        cap = ""
        if big:
            cap = (f'<div class="cap"><span class="step">{esc(step.format(city=city))}</span>'
                   f'<p class="big">{esc(big.format(city=city))}</p>'
                   f'<p class="small">{esc(small.format(city=city))}</p></div>')
        frames += (f'<div class="frame"><img src="/base/assets/{img}" alt="{esc(alt)}">'
                   f'<div class="shade"></div>{cap}</div>\n')

    morning_items = ""
    rotated = produce[h_int(key, "rot") % len(produce):] + produce[:h_int(key, "rot") % len(produce)]
    units = ["1個", "1袋", "1束", "1パック"]
    for i, (name, note) in enumerate(rotated):
        morning_items += (f"<li>{esc(name)}（{esc(pref)}産）<small>{esc(note)}</small>"
                          f'<span class="p">¥{price(180 + i * 60, key, "m" + str(i))} / {units[i % 4]}</span></li>\n')
    extra = [("完熟トマト", "皮の薄さと甘さで選んだ本物の完熟"), ("葉付き大根", "葉までおいしい朝掘り")]
    for i, (name, note) in enumerate(extra):
        morning_items += (f"<li>{esc(name)}<small>{esc(note)}</small>"
                          f'<span class="p">¥{price(220 + i * 40, key, "x" + str(i))} / {units[(i + 1) % 4]}</span></li>\n')

    deals = ""
    for i, (name, ds, img, alt, base, unit) in enumerate(DEALS):
        now = price(base, key, "deal" + str(i))
        was = now + 60 + (h_int(key, "was" + str(i)) % 5) * 20
        deals += f"""<article class="deal"><span class="flag">目玉！</span>
<img src="/base/assets/{img}" alt="{esc(alt)}" loading="lazy">
<div class="body"><div class="nm">{esc(name)}</div><div class="ds">{esc(ds)}</div>
<div class="pr"><span class="was">通常 ¥{was}</span><span class="now">¥{now}</span> <span class="tax">/ {unit} 税込</span></div></div></article>\n"""

    ticker_items = "".join(
        f"<span>● 本日の特売：{esc(DEALS[i][0])} ¥{price(DEALS[i][4], key, 'deal' + str(i))}</span>"
        for i in range(len(DEALS)))
    ticker_items += f"<span>● {esc(city)}店、今日も旬が揃ってます</span><span>● 配達は¥2,000以上で無料</span>"

    neighbor_links = "".join(
        f'<a href="/maruhachi/{n["slug"]}/">まる八 {esc(n["municipality"])}店</a>' for n in neighbors)

    return head(title, desc, canonical) + f"""<div class="scrub" id="scrub">
<div class="scrub-stage">
{frames}<div class="final" id="scrubFinal"><div>
<span class="badge">📅 <span data-today>本日</span>の店先から ― {esc(pref)}{esc(city)}</span>
<h1>今朝仕入れたものが、<br>今日いちばん旨い。</h1>
<p class="lead">{esc(store)}。{esc(lead)}</p>
<div class="cta"><a class="btn btn-red" href="#tokubai">本日の特売を見る</a><a class="btn btn-ghost" href="#haitatsu">配達のご案内</a></div>
</div></div>
<div class="hint" id="scrubHint">SCROLL ↓</div>
<div class="progress" aria-hidden="true"><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i><i><b></b></i></div>
</div>
</div>
<header class="site"><div class="noren">
<div class="mark">八</div>
<div><div class="name">八百屋 まる八 {esc(city)}店</div><div class="sub">{esc(pref)}{esc(city)} ― 毎朝5時、市場から</div></div>
<nav class="main" aria-label="メインメニュー">
<a href="#tokubai">本日の特売</a><a href="#shiire">今朝の仕入れ</a><a href="#local">地元の旬</a><a href="#haitatsu">配達</a><a href="/maruhachi/{row['prefecture_slug']}/">{esc(pref)}の店舗</a>
</nav></div></header>
<div class="ticker" aria-hidden="true"><div class="ticker-in">{ticker_items}{ticker_items}</div></div>
<main>
<section id="shiire"><div class="morning">
<h3>🌅 今朝の仕入れ <span style="color:var(--soft);font-size:14px">― <span data-today>本日</span> 朝6:30 更新</span></h3>
<p style="margin:0;color:var(--soft);font-size:14px">店主が今朝、市場で競り落としてきたもの。{esc(city)}店の日替わりです。売り切れたらごめんなさい。</p>
<ul>
{morning_items}</ul></div></section>
<section id="tokubai">
<div class="sec-head"><span class="no">TOKUBAI</span><h2>本日の特売</h2></div>
<p class="sec-lead">値札は毎朝、店主の手書き。{esc(city)}店の今日の目玉はこの4品。価格は税込です。</p>
<div class="deals">
{deals}</div></section>
<section id="local">
<div class="sec-head"><span class="no">LOCAL</span><h2>{esc(city)}の旬、地元の味</h2></div>
<p class="sec-lead">{esc(local)}</p>
<div class="cards">
{''.join(f'<div class="card"><h3>{esc(n)}</h3><p>{esc(d)}。{esc(pref)}の旬として、{esc(city)}店の店先に並びます。</p></div>' for n, d in produce)}
</div></section>
{IMA_SEC}
<section id="haitatsu">
<div class="sec-head"><span class="no">DELIVERY</span><h2>配達のご案内</h2></div>
<div class="cards">
<div class="card"><h3>{esc(city)}内、配達します</h3><p>¥2,000以上のお買い上げで配達無料。重い野菜も、まとめ買いもお任せください。</p></div>
<div class="card"><h3>飲食店・施設の定期配達</h3><p>{esc(city)}の飲食店や施設向けに、毎朝の仕入れに合わせた定期配達も承ります。</p></div>
<div class="card"><h3>贈答用果物の箱詰め</h3><p>季節の果物を箱詰めして発送します。大切な方への贈り物にどうぞ。</p></div>
</div></section>
<section>
<div class="claim">
<p class="claim-kick">先着1店だけ</p>
<h2>この{esc(city)}の八百屋ページ、<br>あなたのお店に引き継げます。</h2>
<p>「{esc(city)}　八百屋」で検索して、このページが出てきましたか。このページは、DX-taroのサイト見本「八百屋 まる八」をもとに作られた架空の店舗ページです。{esc(pref)}{esc(city)}で八百屋を営む方、{esc(city)}でお店を始めたい方は、先着1店だけ、このURLのまま自店のページに差し替えて使えます。</p>
<p class="claim-price">ライトプラン月額3,800円（税別）込み。引き継ぎの追加料金はありません。</p>
<p>毎月3,800円で、検索に出てくる広告枠を持ちながら、編集は自在。今日の入荷も特売も、AIに話しかけてその場で変えられます。</p>
<ol class="claim-steps">
<li>申し込みのときに、このURLを書いてください（下のボタンで自動で入ります）</li>
<li>契約後、このURLのまま、あなたのお店のページに差し替えます</li>
<li>あとはAIと話して、店名も品揃えも自由に編集できます</li>
</ol>
<p class="claim-url">{canonical}</p>
<p><a class="btn btn-red" href="https://dx-taro.web.app/signup?claim={urllib.parse.quote(canonical, safe='')}">このURLで申し込む</a> <a class="btn claim-btn2" href="/maruhachi/domain-power/">ドメインパワーとは？</a></p>
<p class="claim-note">※ {esc(city)}で営業している、または開業予定のお店が対象です。1つの市町村につき1店だけです。検索順位を保証するものではありません。</p>
</div></section>
<section>
<div class="sec-head"><span class="no">NEARBY</span><h2>{esc(pref)}のまる八</h2></div>
<div class="neighbors">{neighbor_links}<a href="/maruhachi/{row['prefecture_slug']}/">{esc(pref)}の全店舗</a></div>
</section>
</main>
""" + FOOTER


def pref_page(pref, pref_slug, rows):
    canonical = f"{SITE}/maruhachi/{pref_slug}/"
    title = f"八百屋まる八 {pref}の店舗一覧｜全{len(rows)}市町村"
    desc = f"八百屋まる八の{pref}全{len(rows)}市町村の店舗ページ一覧。各店とも動画スクラブで店先の朝をお届けします。"
    items = "".join(f'<li><a href="/maruhachi/{r["slug"]}/">まる八 {esc(r["municipality"])}店</a></li>\n' for r in rows)
    return head(title, desc, canonical) + f"""<header class="site"><div class="noren">
<div class="mark">八</div>
<div><div class="name">八百屋 まる八 {esc(pref)}</div><div class="sub">全{len(rows)}市町村に、まる八。</div></div>
<nav class="main"><a href="/maruhachi/">全国の店舗一覧</a><a href="/builder/">じぶんでサイト作成</a></nav>
</div></header>
<main>
<section><div class="sec-head"><span class="no">STORES</span><h2>{esc(pref)}の店舗一覧</h2></div>
<p class="sec-lead">{esc(pref)}の全{len(rows)}市町村に、八百屋まる八の店ページがあります。お住まいの市町村の店をどうぞ。</p>
<ul class="index-list">
{items}</ul></section>
</main>
""" + FOOTER


def index_page(prefs, total):
    canonical = f"{SITE}/maruhachi/"
    title = f"八百屋まる八 全国の店舗一覧｜全{total}市町村"
    desc = f"八百屋まる八は全国{total}市町村に店ページを持つ架空の八百屋チェーンです。全店、動画スクラブで朝の店先をお届けします。"
    items = "".join(
        f'<li><a href="/maruhachi/{slug}/">{esc(pref)}（{len(rows)}店）</a></li>\n'
        for pref, slug, rows in prefs)
    return head(title, desc, canonical) + f"""<header class="site"><div class="noren">
<div class="mark">八</div>
<div><div class="name">八百屋 まる八 全国</div><div class="sub">全国{total}市町村に、まる八。</div></div>
<nav class="main"><a href="/base/#/base/yaoya">Base一覧</a><a href="/builder/">じぶんでサイト作成</a></nav>
</div></header>
<main>
<section><div class="sec-head"><span class="no">ALL STORES</span><h2>全国の店舗一覧</h2></div>
<p class="sec-lead">八百屋まる八は、全国{total}市町村すべてに店ページがある架空の八百屋です。どの店も、スクロールで朝の市場から店先までを辿る動画スクラブで始まります。あなたの市町村のまる八をどうぞ。</p>
<ul class="index-list">
{items}</ul></section>
<section><div class="note">
<h2 style="font-size:22px">まる八について</h2>
<p>この全国展開は、DX-taro「じぶんでサイト作成」の見本（Base）である八百屋まる八を、全国の市町村に広げたものです。各市町村のページは、先着1店だけ、そのURLのまま本物のお店のページに引き継げます。ライトプラン月額3,800円（税別）込みで、引き継ぎの追加料金はありません。申し込みのときに、引き継ぎたいページのURLを書いてください。</p>
<p><a class="btn btn-red" href="/maruhachi/domain-power/">URL引き継ぎとドメインパワーについて</a> <a class="btn" style="border:2px solid var(--green);color:var(--green)" href="/builder/">じぶんでサイト作成を見る</a></p>
</div></section>
</main>
""" + FOOTER


def main():
    rows = list(csv.DictReader(open(CSV_PATH, encoding="utf-8")))
    assert len(rows) == 1741, len(rows)
    prefs = OrderedDict()
    for r in rows:
        prefs.setdefault(r["prefecture_slug"], (r["prefecture"], []))[1].append(r)

    urls = [f"{SITE}/maruhachi/", f"{SITE}/maruhachi/domain-power/"]
    total_bytes = 0
    for pref_slug, (pref, prows) in prefs.items():
        urls.append(f"{SITE}/maruhachi/{pref_slug}/")
        for i, r in enumerate(prows):
            neighbors = [prows[(i + k) % len(prows)] for k in (1, 2, 3, 4, 5, 6) if len(prows) > 1]
            page = store_page(r, neighbors)
            path = os.path.join(OUT, r["slug"], "index.html")
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(page)
            total_bytes += len(page.encode())
            urls.append(f"{SITE}/maruhachi/{r['slug']}/")
        ppath = os.path.join(OUT, pref_slug, "index.html")
        with open(ppath, "w", encoding="utf-8") as f:
            f.write(pref_page(pref, pref_slug, prows))

    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_page([(p, s, rs) for s, (p, rs) in prefs.items()], len(rows)))

    # sitemap: maruhachi エントリを差し替え
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    sm = re.sub(r"<url><loc>https://dx-taro\.com/maruhachi/[^<]*</loc></url>\n?", "", sm)
    entries = "".join(f"<url><loc>{u}</loc></url>\n" for u in urls)
    sm = sm.replace("</urlset>", entries + "</urlset>")
    with open(sm_path, "w", encoding="utf-8") as f:
        f.write(sm)

    print(f"stores={len(rows)} prefs={len(prefs)} urls={len(urls)} "
          f"avg_page={total_bytes // len(rows)}B total_html={total_bytes / 1048576:.1f}MB")


if __name__ == "__main__":
    main()
