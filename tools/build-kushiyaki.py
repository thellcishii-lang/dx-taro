#!/usr/bin/env python3
"""世界の串焼き 全国市町村店ページ生成。

tools/municipalities.csv の全市町村について
kushiyaki/<pref-slug>/<city-slug>/index.html を生成し、
kushiyaki/index.html（都道府県一覧）、kushiyaki/<pref-slug>/index.html、
sitemap.xml の kushiyaki エントリを更新する。
店名は「世界の串焼き〇〇店」（〇〇は市町村名から市/町/村/区を落とした形。例: 川越市→川越店）。
本文テンプレートは tools/_kushiyaki-template.html（_始まりで公開対象外）（testoで決めた川越店版由来）、
共有CSS/JSの原本は tools/kushiyaki-assets/（生成時に kushiyaki/assets/ へコピー。
画像 kushiyaki/assets/img/ は既存の公開画像をそのまま使う）。
ビジネス視点ページは kushiyaki/business/index.html（静的、再生成では消えない）。
町ごとに中身が変わるよう、店の場所・営業時間・定休日・席数を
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
TEMPLATE_PATH = os.path.join(ROOT, "tools", "_kushiyaki-template.html")
OUT = os.path.join(ROOT, "kushiyaki")
SITE = "https://dx-taro.com"
GTM = "GTM-MV2Q72HJ"
V = "20261226f"

SCENES = [
    "{city}の商店街の角",
    "{city}駅前の通り沿い",
    "{city}の路地を入ったところ",
    "{city}のバス停の目の前",
    "{city}の昔ながらの商店街",
    "{city}の市場通りの真ん中",
]
HOURS = ["17:00〜23:00（ラストオーダー22:30）", "17:00〜24:00（ラストオーダー23:30）",
         "16:00〜23:00（ラストオーダー22:30）", "17:30〜23:30（ラストオーダー23:00）"]
CLOSED = ["月曜日", "火曜日", "水曜日", "日曜日"]
SEATS = ["カウンター10席・テーブル16席", "カウンター8席・テーブル12席",
         "カウンター12席・テーブル20席", "カウンター8席・テーブル16席"]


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


def head(title, desc, canonical, keywords=None):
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
<meta property="og:image" content="https://dx-taro.com/kushiyaki/assets/img/hero.jpg?v={V}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/dx-taro-icon.ico?v=20261227" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/dx-taro-icon-192.png?v=20261227">
<link rel="icon" type="image/png" sizes="48x48" href="/dx-taro-icon-48.png?v=20261227">
<link rel="icon" type="image/svg+xml" href="/dx-taro-icon.svg?v=20261227">
<link rel="icon" type="image/png" sizes="32x32" href="/dx-taro-icon-32.png?v=20261227">
<link rel="apple-touch-icon" href="/dx-taro-apple-touch-icon.png?v=20261227">
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@600;800&family=Zen+Kaku+Gothic+New:wght@500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/kushiyaki/assets/kushiyaki.css?v={V}">
<link rel="stylesheet" href="/assets/contact-modal.css?v=20261226b">
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM}');</script>
<!-- End Google Tag Manager -->
</head>
<body>
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
"""


CONTACT_BUTTON = '<button type="button" class="dx-contact-open-btn" data-contact-source="kushiyaki" data-open-contact>問い合わせする</button>'
CONTACT_MODAL = '<div class="dx-contact-modal" id="dxContactModal" data-contact-source="kushiyaki" data-contact-store="世界の串焼き" role="dialog" aria-modal="true" aria-labelledby="dxContactTitle" aria-hidden="true"><div class="dx-contact-sheet"><button type="button" class="dx-contact-close" data-close-contact aria-label="閉じる">×</button><form id="dxContactForm" novalidate><h3 id="dxContactTitle">お問い合わせ</h3><p class="dx-contact-sub">ご質問・持ち帰り・団体さんのご相談はこちらから。返信は2営業日以内を目安にお送りします。</p><label>お名前<span class="dx-contact-req">必須</span></label><input name="name" type="text" autocomplete="name"><label>メールアドレス<span class="dx-contact-req">必須</span></label><input name="email" type="email" autocomplete="email"><label>お問い合わせの種類</label><select name="kind"><option>メニュー・串とビールについて</option><option>持ち帰りの相談</option><option>団体・貸し切り相談</option><option>このページの引き継ぎ・その他</option></select><label>メッセージ<span class="dx-contact-req">必須</span></label><textarea name="message"></textarea><input class="dx-contact-honeypot" name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true"><div class="dx-contact-err" id="dxContactErr" role="alert"></div><button class="dx-contact-submit" type="submit">問い合わせする</button></form><div class="dx-contact-done" id="dxContactDone"><div class="big">✉️</div><h3>送信しました。ありがとうございます。</h3><p class="dx-contact-sub" style="margin-top:10px">返信は2営業日以内を目安にお送りします。</p><button type="button" class="dx-contact-open-btn" data-contact-source="kushiyaki" data-close-contact>閉じる</button></div></div></div>'


FOOTER_SCRIPT = f"""<script src="/kushiyaki/assets/kushiyaki.js?v={V}"></script>
<script src="/assets/contact-modal.js?v=20261226b"></script>
</body>
</html>
"""

TEMPLATE = open(TEMPLATE_PATH, encoding="utf-8").read()


def store_page(row, neighbors):
    pref, city = row["prefecture"], row["municipality"]
    slug, key = row["slug"], row["jis_code"]
    store = f"世界の串焼き{short_name(city, pref)}店"
    city_short = short_name(city, pref)
    scene = SCENES[h_int(key, "scene") % len(SCENES)].format(city=city)
    canonical = f"{SITE}/kushiyaki/{slug}/"
    store_sp = f"世界の串焼き {city_short}店"
    title = f"{store_sp}｜{pref}{city}の串焼き屋 ― {city_short}で串焼きで世界旅行を体験！"
    desc = (f"{pref}{city}の串焼き屋・居酒屋「{store_sp}」。{city}で串焼きや炭火焼きをお探しなら、"
            f"お近くの串焼き専門店として12か国の串料理をサラダとソースで、巻いて食べる楽しみもどうぞ。"
            f"シシケバブ、サテ、シュラスコに12種のビールも揃います。")
    keywords = f"世界の串焼き、{pref}、{city}、串焼き屋、居酒屋、串焼き、炭火焼き、串料理、串焼き専門店、12か国、ビール"
    neighbor_links = "".join(
        f'<a href="/kushiyaki/{n["slug"]}/">{esc(n["municipality"])}の串焼き屋｜世界の串焼き {esc(short_name(n["municipality"], n["prefecture"]))}店</a>'
        for n in neighbors)
    neighbor_links += f'<a href="/kushiyaki/{row["prefecture_slug"]}/">{esc(pref)}の全店舗</a>'

    body = TEMPLATE
    for token, value in [
        ("%%URLENC%%", urllib.parse.quote(canonical, safe="")),
        ("%%URL%%", canonical),
        ("%%ADDRESS%%", f"{pref}{city}内（{scene}・架空の店舗です）"),
        ("%%SUB%%", f"{row['municipality_slug'].upper()} KUSHIYAKI"),
        ("%%STORE%%", store),
        ("%%CITYSHORT%%", city_short),
        ("%%CITY%%", city),
        ("%%PREF%%", pref),
        ("%%HOURS%%", HOURS[h_int(key, "hours") % len(HOURS)]),
        ("%%CLOSED%%", CLOSED[h_int(key, "closed") % len(CLOSED)]),
        ("%%SEATS%%", SEATS[h_int(key, "seats") % len(SEATS)]),
        ("%%NEIGHBORS%%", neighbor_links),
    ]:
        body = body.replace(token, value)
    assert "%%" not in body, slug
    return head(title, desc, canonical, keywords) + body + FOOTER_SCRIPT


RED_TAPE = """<a class="dx-red-tape" href="https://dx-taro.com/builder/" target="_blank" rel="noopener"><span class="dx-red-tape-in"><span class="dx-red-tape-half"><span>このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i>◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i></span><span class="dx-red-tape-half" aria-hidden="true"><span>このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i>◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i><span aria-hidden="true">このページは「じぶんでサイト作成」で作ったページです。「じぶんでサイト作成」を使えば、誰でも簡単にこのようなサイトが作ることが可能です！</span><i aria-hidden="true">◆</i></span></span></a>"""


MADE_WITH = """<p class="dx-madewith" style="margin:0;padding:16px 20px;background:#f7f7f5;color:#555;font-size:12.5px;line-height:1.8;text-align:center">このサイトは<a href="https://dx-taro.com/builder/" style="color:#e65100;text-decoration:underline">じぶんでサイト作成</a>で作ったサイトとなります。じぶんでサイト作成では、今までのノーコードツールで作れなかったようなこんなサイトまで自在に作る事が可能です。</p>
"""


def simple_page(title, desc, canonical, inner, keywords=None):
    inner = inner.replace("</header>\n", "</header>\n" + RED_TAPE + "\n", 1)
    return head(title, desc, canonical, keywords) + inner + MADE_WITH + CONTACT_MODAL + FOOTER_SCRIPT


def pref_page(pref, pref_slug, rows):
    canonical = f"{SITE}/kushiyaki/{pref_slug}/"
    title = f"{pref}の串焼き屋一覧｜世界の串焼き 全{len(rows)}市町村"
    desc = (f"{pref}の「世界の串焼き」のお店一覧。{pref}で串焼きや炭火焼きをお探しなら、"
            f"お近くの世界の串焼きで市町村ごとにご覧ください。12か国の串料理をサラダとソースで、"
            f"巻いて食べる楽しみもどうぞ。12種のビールも揃います。")
    keywords = f"世界の串焼き、{pref}、串焼き屋、居酒屋、串焼き、炭火焼き、串料理、串焼き専門店、12か国、ビール"
    items = "".join(
        f'<li><a href="/kushiyaki/{r["slug"]}/">{esc(r["municipality"])}の串焼き屋｜世界の串焼き {esc(short_name(r["municipality"], r["prefecture"]))}店</a></li>\n'
        for r in rows)
    inner = f"""<header><div class="logo"><small>{esc(pref_slug.upper())} KUSHIYAKI</small>世界の串焼き {esc(pref)}</div>
<nav><a href="/kushiyaki/">全国の店舗一覧</a><a href="/kushiyaki/business/">ビジネス視点での考え方</a><a href="/builder/">じぶんでサイト作成</a></nav></header>
<main class="idx-main"><div class="wrap">
<span class="kicker">STORES</span>
<h1 class="sec">{esc(pref)}の串焼き屋一覧</h1>
<p class="lead">{esc(pref)}の全{len(rows)}市町村に、世界の串焼きの店ページがあります。お住まいの市町村の串焼き屋をどうぞ。</p>
<ul class="index-list">
{items}</ul>
<p style="margin-top:24px">{CONTACT_BUTTON}</p>
</div></main>
"""
    return simple_page(title, desc, canonical, inner, keywords)


def index_page(prefs, total):
    canonical = f"{SITE}/kushiyaki/"
    title = f"全国の串焼き屋一覧｜世界の串焼き 全{total}市町村"
    desc = f"世界の串焼きは全国{total}市町村に店ページを持つ架空の串焼き専門店です。備長炭の焼き鳥からトルコのシシケバブ、タイのサテ、ブラジルのシュラスコまで、12か国の串と各国のビールが並びます。"
    items = "".join(
        f'<li><a href="/kushiyaki/{slug}/">{esc(pref)}（{len(rows)}店）</a></li>\n'
        for pref, slug, rows in prefs)
    inner = f"""<header><div class="logo"><small>SEKAI NO KUSHIYAKI</small>世界の串焼き 全国</div>
<nav><a href="/kushiyaki/business/">ビジネス視点での考え方</a><a href="/base/">Base一覧</a><a href="/builder/">じぶんでサイト作成</a></nav></header>
<main class="idx-main"><div class="wrap">
<span class="kicker">ALL STORES</span>
<h1 class="sec">全国の串焼き屋一覧</h1>
<p class="lead">世界の串焼きは、全国{total}市町村すべてに店ページがある架空の串焼き専門店です。備長炭の焼き鳥から、トルコのシシケバブ、タイのサテ、ブラジルのシュラスコまで。国が違えば、肉も香辛料も焼き方も違います。あなたの市町村の世界の串焼きをどうぞ。</p>
<ul class="index-list">
{items}</ul>
</div></main>
<section style="padding-top:0;background:var(--ink)"><div class="wrap">
<span class="kicker">ABOUT</span>
<h2 class="sec">世界の串焼きについて</h2>
<p class="lead">この全国展開は、DX-taro「じぶんでサイト作成」の見本をもとにした世界の串焼きを、全国の市町村に広げたものです。各市町村のページは、1つの商圏に1店だけ、そのURLのまま本物のお店のページに引き継げます。店名そのままの場合は「世界の串焼き〇〇店」でお願いします。ライトプラン月額3,800円（税別）で、引き継ぎの追加料金はありません。申し込みのときに、引き継ぎたいページのURLを書いてください。</p>
<p style="margin-top:24px"><a class="btn" href="/builder/">じぶんでサイト作成を見る</a> <a class="btn ghost" href="/kushiyaki/business/">ビジネス視点での考え方</a> {CONTACT_BUTTON}</p>
</div></section>
"""
    keywords = "世界の串焼き、全国、串焼き屋、居酒屋、串焼き、炭火焼き、串料理、串焼き専門店、12か国、ビール"
    return simple_page(title, desc, canonical, inner, keywords)


def main():
    assets_src = os.path.join(ROOT, "tools", "kushiyaki-assets")
    assets_dst = os.path.join(OUT, "assets")
    os.makedirs(assets_dst, exist_ok=True)
    for name in ("kushiyaki.css", "kushiyaki.js"):
        shutil.copyfile(os.path.join(assets_src, name),
                        os.path.join(assets_dst, name))

    rows = list(csv.DictReader(open(CSV_PATH, encoding="utf-8")))
    assert len(rows) == 1741, len(rows)
    prefs = OrderedDict()
    for r in rows:
        prefs.setdefault(r["prefecture_slug"], (r["prefecture"], []))[1].append(r)

    urls = [f"{SITE}/kushiyaki/", f"{SITE}/kushiyaki/business/"]
    total_bytes = 0
    for pref_slug, (pref, prows) in prefs.items():
        urls.append(f"{SITE}/kushiyaki/{pref_slug}/")
        for i, r in enumerate(prows):
            neighbors = seo_common.neighbor_rows(r, 6) or [prows[(i + k) % len(prows)] for k in (1, 2, 3, 4, 5, 6) if len(prows) > 1]
            page = future_common.apply_future(seo_common.enhance_store(store_page(r, neighbors), "kushiyaki", r), "kushiyaki")
            path = os.path.join(OUT, r["slug"], "index.html")
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(page)
            total_bytes += len(page.encode())
            urls.append(f"{SITE}/kushiyaki/{r['slug']}/")
        ppath = os.path.join(OUT, pref_slug, "index.html")
        with open(ppath, "w", encoding="utf-8") as f:
            f.write(future_common.apply_future(seo_common.enhance_pref(pref_page(pref, pref_slug, prows), "kushiyaki", pref, pref_slug, prows), "kushiyaki"))

    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(future_common.apply_future(seo_common.enhance_index(index_page([(p, s, rs) for s, (p, rs) in prefs.items()], len(rows)), "kushiyaki"), "kushiyaki"))

    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    sm = re.sub(r"<url><loc>https://dx-taro\.com/kushiyaki/[^<]*</loc></url>\n?", "", sm)
    entries = "".join(f"<url><loc>{u}</loc></url>\n" for u in urls)
    if "</urlset>" in sm:  # 分割後は tools/build-sitemaps.py で再生成
        sm = sm.replace("</urlset>", entries + "</urlset>")
    with open(sm_path, "w", encoding="utf-8") as f:
        f.write(sm)

    print(f"stores={len(rows)} prefs={len(prefs)} urls={len(urls)} "
          f"avg_page={total_bytes // len(rows)}B total_html={total_bytes / 1048576:.1f}MB")


if __name__ == "__main__":
    main()
