#!/usr/bin/env python3
"""世界の餃子 全国市町村店ページ生成。

tools/municipalities.csv の全市町村について
gyoza/<pref-slug>/<city-slug>/index.html を生成し、
gyoza/index.html（都道府県一覧）、gyoza/<pref-slug>/index.html、
sitemap.xml の gyoza エントリを更新する。
店名は「世界の餃子〇〇店」（〇〇は市町村名から市/町/村/区を落とした形。例: 川越市→川越店）。
本文テンプレートは tools/_gyoza-template.html（_始まりで公開対象外）（見本「世界の餃子川越店」由来）、
共有CSS/JS/画像の原本は tools/gyoza-assets/（生成時に gyoza/assets/ へコピー）。
2026-12-20: testo川越店で確認した形（スクラブ最初→ヒーロー画像着地、スクラブ中
ヘッダー隠れる、ヒーロー下水平＋オレンジ国名帯、今日の国の下に斜め赤テープ、
緑の帯の下に赤帯、引き継ぎ厚み＋ビジネス視点リンク、商品ボックスのホバー）を
全国版に反映。ビジネス視点ページは gyoza/business/index.html（静的、再生成では消えない）。
町ごとに中身が変わるよう、リード文・店の場所・営業時間・定休日・席数を
市町村コードで決定的に変える。
"""
import csv
import hashlib
import html
import os
import re
import shutil
import urllib.parse
from collections import OrderedDict
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo_common
import future_common

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "tools", "municipalities.csv")
TEMPLATE_PATH = os.path.join(ROOT, "tools", "_gyoza-template.html")
OUT = os.path.join(ROOT, "gyoza")
SITE = "https://dx-taro.com"
GTM = "GTM-MV2Q72HJ"

SCENES = [
    "{city}の商店街の角",
    "{city}駅前の通り沿い",
    "{city}の市場通りの真ん中",
    "{city}の路地を入ったところ",
    "{city}のバス停の目の前",
    "{city}の昔ながらの商店街",
]
LEADS = [
    "看板は羽根つき焼き餃子。でもこの店の楽しみはそれだけじゃありません。ネパールのモモ、モンゴルのボーズ、コロンビアの揚げ餃子――世界の「包む料理」が日替わりで登場する、{city}の餃子屋です。今日はどの国に行きましょうか。",
    "{city}で餃子屋を探している方へ。看板の焼き餃子に加えて、世界の包み料理が日替わりで並ぶ餃子専門店です。今日の国は、来てからのお楽しみ。",
    "皮は毎朝仕込み、具は注文を受けてから包みます。{city}の餃子屋で、ネパールからポーランドまで、餃子で世界旅行をどうぞ。",
    "焼き・水・揚げに、日替わりの「今日の国」。{city}で知らない国の包み料理に出会える餃子屋です。餃子パスポートで12か国集める楽しみもあります。",
    "モモ、ボーズ、エンパナーダ、ピエロギ。国が違えば皮も具もソースも違います。{city}の餃子専門店で、今日はどの国から攻めましょうか。",
    "{city}の商店街で湯気を上げる餃子屋。看板はいつもの羽根つき焼き餃子、そこに日替わりの世界の餃子が加わります。持ち帰り・冷凍餃子もあります。",
]
HOURS = ["11:00〜21:00", "11:00〜20:00", "10:30〜20:30", "11:30〜21:30"]
CLOSED = ["水曜日", "月曜日", "火曜日", "木曜日"]
SEATS = ["カウンター8席、テーブル12席", "カウンター6席、テーブル8席",
         "カウンター10席、テーブル16席", "カウンター8席、テーブル20席"]


def h_int(key, salt=""):
    return int(hashlib.sha256((key + salt).encode()).hexdigest()[:8], 16)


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



def head(title, desc, canonical, body_class="", contact=False, keywords=None):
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
<meta property="og:image" content="https://dx-taro.com/gyoza/assets/img/hero.jpg?v=20261221">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/dx-taro-icon.ico?v=20261227" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/dx-taro-icon-192.png?v=20261227">
<link rel="icon" type="image/png" sizes="48x48" href="/dx-taro-icon-48.png?v=20261227">
<link rel="icon" type="image/svg+xml" href="/dx-taro-icon.svg?v=20261227">
<link rel="icon" type="image/png" sizes="32x32" href="/dx-taro-icon-32.png?v=20261227">
<link rel="apple-touch-icon" href="/dx-taro-apple-touch-icon.png?v=20261227">
<link rel="stylesheet" href="/gyoza/assets/gyoza.css?v=20261226e">
{"""<link rel="stylesheet" href="/assets/contact-modal.css?v=20261226b">""" if contact else ""}
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM}');</script>
<!-- End Google Tag Manager -->
</head>
<body class="{body_class}" data-store="%%STORE%%" data-city-short="%%CITYSHORT%%">
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
"""


CONTACT_BUTTON = '<button type="button" class="dx-contact-open-btn" data-contact-source="gyoza" data-open-contact>問い合わせする</button>'
CONTACT_MODAL = '<div class="dx-contact-modal" id="dxContactModal" data-contact-source="gyoza" data-contact-store="世界の餃子" role="dialog" aria-modal="true" aria-labelledby="dxContactTitle" aria-hidden="true"><div class="dx-contact-sheet"><button type="button" class="dx-contact-close" data-close-contact aria-label="閉じる">×</button><form id="dxContactForm" novalidate><h3 id="dxContactTitle">お問い合わせ</h3><p class="dx-contact-sub">餃子・持ち帰り・このページの引き継ぎのご相談はこちらから。返信は2営業日以内を目安にお送りします。</p><label>お名前<span class="dx-contact-req">必須</span></label><input name="name" type="text" autocomplete="name"><label>メールアドレス<span class="dx-contact-req">必須</span></label><input name="email" type="email" autocomplete="email"><label>お問い合わせの種類</label><select name="kind"><option>餃子・メニューについて</option><option>店舗・営業について</option><option>このページの引き継ぎ・その他</option></select><label>メッセージ<span class="dx-contact-req">必須</span></label><textarea name="message"></textarea><input class="dx-contact-honeypot" name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true"><div class="dx-contact-err" id="dxContactErr" role="alert"></div><button class="dx-contact-submit" type="submit">問い合わせする</button></form><div class="dx-contact-done" id="dxContactDone"><div class="big">✉️</div><h3>送信しました。ありがとうございます。</h3><p class="dx-contact-sub" style="margin-top:10px">返信は2営業日以内を目安にお送りします。</p><button type="button" class="dx-contact-open-btn" data-contact-source="gyoza" data-close-contact>閉じる</button></div></div></div>'
SIGNUP_BTN = ('<a class="btn" href="https://dx-taro.web.app/signup?plan=light">'
              'ライトプランで申し込む</a>')
PREF_CTA = f"""<section><div class="wrap" style="text-align:center">
<h2>この県の市町村ページ、あなたのお店に引き継げます。</h2>
<p class="lead">各市町村のページは1つの商圏に1店だけ、そのURLのまま本物のお店のページに引き継げます。ライトプラン月額3,800円（税別）で、引き継ぎの追加料金はありません。申し込みのときに、引き継ぎたいページのURLを書いてください。</p>
<p style="margin-top:24px">{SIGNUP_BTN} {CONTACT_BUTTON}</p>
</div></section>
"""

FOOTER_SCRIPT = """<script src="/assets/contact-modal.js?v=20261226b"></script>
<script src="/gyoza/assets/gyoza.js?v=20261226e"></script>
</body>
</html>
"""

TEMPLATE = open(TEMPLATE_PATH, encoding="utf-8").read()


def store_page(row, neighbors):
    pref, city = row["prefecture"], row["municipality"]
    slug, key = row["slug"], row["jis_code"]
    store = f"世界の餃子{short_name(city, pref)}店"
    city_short = short_name(city, pref)
    scene = SCENES[h_int(key, "scene") % len(SCENES)].format(city=city)
    lead = LEADS[h_int(key, "lead") % len(LEADS)].format(city=city)
    canonical = f"{SITE}/gyoza/{slug}/"
    title = f"{store}｜{pref}{city}の餃子屋 ― {city_short}で餃子で世界旅行を体験！"
    desc = (f"{pref}{city}の餃子屋・町中華「{store}」。{city}で餃子や中華をお探しなら、"
            f"お近くの餃子専門店として世界の餃子が楽しめます。"
            f"焼き餃子、水餃子、蒸し餃子、揚げ餃子と、各国の餃子で世界旅行をどうぞ。")
    keywords = f"世界の餃子、{pref}、{city}、餃子屋、町中華、中華、餃子、餃子専門店、焼き餃子、水餃子、蒸し餃子、揚げ餃子"
    neighbor_links = "".join(
        f'<a href="/gyoza/{n["slug"]}/">{esc(n["municipality"])}の餃子屋｜世界の餃子{esc(short_name(n["municipality"], n["prefecture"]))}店</a>'
        for n in neighbors)
    neighbor_links += f'<a href="/gyoza/{row["prefecture_slug"]}/">{esc(pref)}の全店舗</a>'

    body = TEMPLATE
    for token, value in [
        ("%%URLENC%%", urllib.parse.quote(canonical, safe="")),
        ("%%URL%%", canonical),
        ("%%ADDRESS%%", f"{pref}{city}内（{scene}・架空の店舗です）"),
        ("%%SUB%%", f"{row['municipality_slug'].upper()} GYOZA"),
        ("%%STORE%%", store),
        ("%%CITYSHORT%%", city_short),
        ("%%CITY%%", city),
        ("%%PREF%%", pref),
        ("%%LEAD%%", lead),
        ("%%HOURS%%", HOURS[h_int(key, "hours") % len(HOURS)]),
        ("%%CLOSED%%", CLOSED[h_int(key, "closed") % len(CLOSED)]),
        ("%%SEATS%%", SEATS[h_int(key, "seats") % len(SEATS)]),
        ("%%NEIGHBORS%%", neighbor_links),
    ]:
        body = body.replace(token, value)
    assert "%%" not in body, slug
    return (head(title, desc, canonical, "scrubbing has-scrub", contact=True, keywords=keywords).replace("%%STORE%%", esc(store)).replace("%%CITYSHORT%%", esc(city_short))
            + body + FOOTER_SCRIPT)


RED_TAPE = """<a class="dx-red-tape" href="https://dx-taro.com/builder/" target="_blank" rel="noopener"><span class="dx-red-tape-in"><span class="dx-red-tape-half"><span>このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i>◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i></span><span class="dx-red-tape-half" aria-hidden="true"><span>このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i>◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i></span></span></a>"""


MADE_WITH = """<p class="dx-madewith" style="margin:0;padding:16px 20px;background:#f7f7f5;color:#555;font-size:12.5px;line-height:1.8;text-align:center">このサイトは<a href="https://dx-taro.com/builder/" style="color:#e65100;text-decoration:underline">じぶんでサイト作成</a>で作ったサイトとなります。じぶんでサイト作成では、今までのノーコードツールで作れなかったようなこんなサイトまで自在に作る事が可能です。</p>
"""


def simple_page(title, desc, canonical, store, inner, keywords=None):
    inner = inner.replace("</header>\n", "</header>\n" + RED_TAPE + "\n", 1)
    return (head(title, desc, canonical, contact=True, keywords=keywords).replace("%%STORE%%", esc(store)).replace("%%CITYSHORT%%", "")
            + inner + MADE_WITH + CONTACT_MODAL
            + FOOTER_SCRIPT)


def pref_page(pref, pref_slug, rows):
    canonical = f"{SITE}/gyoza/{pref_slug}/"
    title = f"{pref}の餃子屋一覧｜世界の餃子 全{len(rows)}市町村"
    desc = (f"{pref}の「世界の餃子」のお店一覧。{pref}で餃子や中華をお探しなら、"
            f"お近くの餃子専門店で市町村ごとにご覧ください。"
            f"焼き餃子、水餃子、蒸し餃子、揚げ餃子と、各国の餃子で世界旅行をどうぞ。")
    keywords = f"世界の餃子、{pref}、餃子屋、町中華、中華、餃子、餃子専門店、焼き餃子、水餃子、蒸し餃子、揚げ餃子"
    items = "".join(
        f'<li><a href="/gyoza/{r["slug"]}/">{esc(r["municipality"])}の餃子屋｜世界の餃子{esc(short_name(r["municipality"], r["prefecture"]))}店</a></li>\n'
        for r in rows)
    inner = f"""<header><div class="hd">
<div class="logo"><span class="sub">{esc(pref_slug.upper())} GYOZA</span>世界の餃子 {esc(pref)}</div>
<nav><a href="/gyoza/">全国の店舗一覧</a><a href="/builder/">じぶんでサイト作成</a></nav>
</div></header>
<section><div class="wrap">
<span class="kicker">STORES</span>
<h1>{esc(pref)}の餃子屋一覧</h1>
<p class="lead">{esc(pref)}の全{len(rows)}市町村に、世界の餃子の店ページがあります。お住まいの市町村の餃子屋をどうぞ。</p>
<ul class="index-list">
{items}</ul>
</div></section>
{PREF_CTA}"""
    return simple_page(title, desc, canonical, f"世界の餃子 {pref}", inner, keywords)


def index_page(prefs, total):
    canonical = f"{SITE}/gyoza/"
    title = f"全国の餃子屋一覧｜世界の餃子 全{total}市町村"
    desc = (f"全国の餃子屋一覧。世界の餃子は全国{total}市町村に店ページを持つ"
            f"架空の餃子屋・町中華です。焼き餃子、水餃子、蒸し餃子、揚げ餃子と、"
            f"各国の餃子で世界旅行をどうぞ。")
    keywords = "世界の餃子、全国、餃子屋、町中華、中華、餃子、餃子専門店、焼き餃子、水餃子、蒸し餃子、揚げ餃子"
    items = "".join(
        f'<li><a href="/gyoza/{slug}/">{esc(pref)}（{len(rows)}店）</a></li>\n'
        for pref, slug, rows in prefs)
    inner = f"""<header><div class="hd">
<div class="logo"><span class="sub">SEKAI NO GYOZA</span>世界の餃子 全国</div>
<nav><a href="/base/">Base一覧</a><a href="/builder/">じぶんでサイト作成</a></nav>
</div></header>
<section><div class="wrap">
<span class="kicker">ALL STORES</span>
<h1>全国の餃子屋一覧</h1>
<p class="lead">世界の餃子は、全国{total}市町村すべてに店ページがある架空の餃子専門店です。看板は羽根つき焼き餃子、そこに日替わりの「今日の国」が加わります。あなたの市町村の世界の餃子をどうぞ。</p>
<ul class="index-list">
{items}</ul>
</div></section>
<section style="padding-top:0"><div class="wrap">
<span class="kicker">ABOUT</span>
<h2>世界の餃子について</h2>
<p class="lead">この全国展開は、DX-taro「じぶんでサイト作成」の見本をもとにした世界の餃子を、全国の市町村に広げたものです。各市町村のページは、1つの商圏に1店だけ、そのURLのまま本物のお店のページに引き継げます。店名そのままの場合は「世界の餃子〇〇店」でお願いします。ライトプラン月額3,800円（税別）で、引き継ぎの追加料金はありません。申し込みのときに、引き継ぎたいページのURLを書いてください。</p>
<p style="margin-top:24px"><a class="btn" href="/builder/">じぶんでサイト作成を見る</a> {SIGNUP_BTN} {CONTACT_BUTTON}</p>
</div></section>
"""
    return simple_page(title, desc, canonical, "世界の餃子 全国", inner, keywords)


def main():
    assets_src = os.path.join(ROOT, "tools", "gyoza-assets")
    assets_dst = os.path.join(OUT, "assets")
    if os.path.isdir(assets_dst):
        shutil.rmtree(assets_dst)
    shutil.copytree(assets_src, assets_dst)

    rows = list(csv.DictReader(open(CSV_PATH, encoding="utf-8")))
    assert len(rows) == 1741, len(rows)
    prefs = OrderedDict()
    for r in rows:
        prefs.setdefault(r["prefecture_slug"], (r["prefecture"], []))[1].append(r)

    urls = [f"{SITE}/gyoza/", f"{SITE}/gyoza/business/"]
    total_bytes = 0
    for pref_slug, (pref, prows) in prefs.items():
        urls.append(f"{SITE}/gyoza/{pref_slug}/")
        for i, r in enumerate(prows):
            neighbors = seo_common.neighbor_rows(r, 6) or [prows[(i + k) % len(prows)] for k in (1, 2, 3, 4, 5, 6) if len(prows) > 1]
            page = future_common.apply_future(seo_common.enhance_store(store_page(r, neighbors), "gyoza", r), "gyoza")
            path = os.path.join(OUT, r["slug"], "index.html")
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(page)
            total_bytes += len(page.encode())
            urls.append(f"{SITE}/gyoza/{r['slug']}/")
        ppath = os.path.join(OUT, pref_slug, "index.html")
        with open(ppath, "w", encoding="utf-8") as f:
            f.write(future_common.apply_future(seo_common.enhance_pref(pref_page(pref, pref_slug, prows), "gyoza", pref, pref_slug, prows), "gyoza"))

    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(future_common.apply_future(seo_common.enhance_index(index_page([(p, s, rs) for s, (p, rs) in prefs.items()], len(rows)), "gyoza"), "gyoza"))

    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    sm = re.sub(r"<url><loc>https://dx-taro\.com/gyoza/[^<]*</loc></url>\n?", "", sm)
    entries = "".join(f"<url><loc>{u}</loc></url>\n" for u in urls)
    if "</urlset>" in sm:  # 分割後は tools/build-sitemaps.py で再生成
        sm = sm.replace("</urlset>", entries + "</urlset>")
    with open(sm_path, "w", encoding="utf-8") as f:
        f.write(sm)

    print(f"stores={len(rows)} prefs={len(prefs)} urls={len(urls)} "
          f"avg_page={total_bytes // len(rows)}B total_html={total_bytes / 1048576:.1f}MB")


if __name__ == "__main__":
    main()
