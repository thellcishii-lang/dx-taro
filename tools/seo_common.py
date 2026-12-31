#!/usr/bin/env python3
"""全国版SEO強化の共通部品（2026-12-24 案①②③④⑤⑥）。

- 自治体ごとの実差分（人口・隣接自治体・駅・県特産）段落
- 勝てる検索語の見出し + 地名入りFAQ
- BreadcrumbList / FAQPage / WebPage の JSON-LD（Restaurantは入れない）
- 本当の隣接自治体リンク + 同じ自治体の他シリーズ相互リンク
- 月替わり要素（鮮度）
- alt="" の後処理
データ: tools/municipality-data.json（Wikidata公開データ由来）
文章: tools/seo_copy.py
既に上位の自治体（江南市・長柄町）は EXCLUDE_CODES で触らない。
"""
import csv
import hashlib
import html
import json
import os
import re
from datetime import date

from seo_copy import CAPITAL, PREF_FOOD_CULTURE, PREF_SPECIALTY, SERIES_COPY

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://dx-taro.com"
# 既に上位にいる自治体は触らない（江南市=23217, 長柄町=12426）
EXCLUDE_CODES = {"23217", "12426"}

SERIES = {
    "maruhachi": {"name": "まる八", "industry": "八百屋"},
    "curry": {"name": "お母さんのライスカレー", "industry": "カレー屋"},
    "gyoza": {"name": "世界の餃子", "industry": "餃子屋"},
    "kushiyaki": {"name": "世界の串焼き", "industry": "串焼き屋"},
}

_rows = list(csv.DictReader(open(os.path.join(ROOT, "tools", "municipalities.csv"), encoding="utf-8")))
BY_CODE = {r["jis_code"]: r for r in _rows}
DATA = json.load(open(os.path.join(ROOT, "tools", "municipality-data.json"), encoding="utf-8"))


def esc(s):
    return html.escape(str(s), quote=True)


def h_int(key, salt=""):
    return int(hashlib.sha256((key + salt).encode()).hexdigest()[:8], 16)


def short_name(city):
    return re.sub(r"(市|町|村|区)$", "", city) or city


def pop_text(pop):
    if not pop:
        return ""
    if pop >= 1000000:
        return f"人口約{pop // 10000}万人"
    if pop >= 10000:
        return f"人口約{pop / 10000:.1f}万人".replace(".0", "")
    return f"人口約{pop:,}人"


def scale_text(row, pop):
    city, pref = row["municipality"], row["prefecture"]
    if city in CAPITAL:
        return f"{pref}の中心" if pref == "北海道" else f"{pref}の県庁所在地" if pref.endswith("県") else f"{pref}の中心"
    if pop and pop >= 500000:
        return "大きな市"
    if pop and pop >= 100000:
        return "人口10万人を超える市"
    if pop and pop >= 30000:
        return "暮らしの中心になるまち"
    return "顔の見える距離感のまち"


def neighbor_rows(row, limit=8):
    codes = DATA.get(row["jis_code"], {}).get("neighbors", [])
    return [BY_CODE[c] for c in codes if c in BY_CODE][:limit]


def store_name(series, row):
    if series == "maruhachi":
        return f"まる八 {short_name(row['municipality'])}店"
    return f"{SERIES[series]['name']}{short_name(row['municipality'])}店"


def local_section(series, row, today=None):
    """自治体ページへ差し込むSEOセクションHTML。除外自治体は空。"""
    if row["jis_code"] in EXCLUDE_CODES:
        return ""
    today = today or date.today()
    pref, city = row["prefecture"], row["municipality"]
    d = DATA.get(row["jis_code"], {})
    pop = d.get("pop")
    copy = SERIES_COPY[series]
    neighbors = neighbor_rows(row)
    neighbors_text = "・".join(n["municipality"] for n in neighbors[:5])
    specialty = "・".join(PREF_SPECIALTY.get(pref, [])[:3])
    station = d.get("station")
    station_text = f"{station}のある" if station else ""
    ctx = {
        "pref": pref, "city": city, "pop_text": pop_text(pop),
        "neighbors_text": neighbors_text, "specialty": specialty,
        "station_text": station_text, "scale_text": scale_text(row, pop),
        "industry": SERIES[series]["industry"], "store": store_name(series, row),
    }
    templates = copy["local_templates"]
    t1 = templates[h_int(row["jis_code"], series) % len(templates)]
    t2 = templates[h_int(row["jis_code"], series + "b") % len(templates)]
    paras = [t1.format(**ctx)]
    if t2 != t1:
        paras.append(t2.format(**ctx))
    keywords = copy["concept_keywords"]
    kw = [keywords[h_int(row["jis_code"], series + str(i)) % len(keywords)] for i in range(3)]
    kw = list(dict.fromkeys(kw))
    monthly = copy["monthly"][today.month - 1]
    faqs = [(f["q"].format(**ctx), f["a"].format(**ctx)) for f in copy["faq_templates"]]

    neighbor_links = "".join(
        f'<li><a href="/{series}/{n["slug"]}/">{esc(n["municipality"])}の{esc(SERIES[series]["industry"])}｜{esc(store_name(series, n))}</a></li>'
        for n in neighbors)
    cross_links = "".join(
        f'<li><a href="/{s}/{row["slug"]}/">{esc(city)}の{esc(SERIES[s]["industry"])}｜{esc(store_name(s, row))}</a></li>'
        for s in SERIES if s != series)
    faq_html = "".join(
        f'<div class="dx-faq-item"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>' for q, a in faqs)

    return f"""<section class="dx-local" style="max-width:880px;margin:0 auto;padding:48px 20px;line-height:1.9">
<h2>{esc(city)}の{esc(SERIES[series]['industry'])}、{esc(store_name(series, row))}について</h2>
{''.join(f'<p>{esc(p)}</p>' for p in paras)}
<h3>{esc(city)}で{esc('・'.join(kw))}を探す方へ</h3>
<p>{esc(monthly)}</p>
<h3>{esc(city)}の{esc(SERIES[series]['industry'])}について、よく聞かれること</h3>
{faq_html}
<h3>近隣の{esc(SERIES[series]['industry'])}</h3>
<ul>{neighbor_links}</ul>
<h3>{esc(city)}のほかの店</h3>
<ul>{cross_links}</ul>
</section>
"""


def json_ld(series, row):
    if row["jis_code"] in EXCLUDE_CODES:
        return ""
    pref, city = row["prefecture"], row["municipality"]
    copy = SERIES_COPY[series]
    d = DATA.get(row["jis_code"], {})
    ctx = {
        "pref": pref, "city": city, "pop_text": pop_text(d.get("pop")),
        "neighbors_text": "", "specialty": "", "station_text": city,
        "scale_text": scale_text(row, d.get("pop")),
        "industry": SERIES[series]["industry"], "store": store_name(series, row),
    }
    faqs = [(f["q"].format(**ctx), f["a"].format(**ctx)) for f in copy["faq_templates"]]
    canonical = f"{SITE}/{series}/{row['slug']}/"
    graph = [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": SERIES[series]["name"],
             "item": f"{SITE}/{series}/"},
            {"@type": "ListItem", "position": 2, "name": pref,
             "item": f"{SITE}/{series}/{row['prefecture_slug']}/"},
            {"@type": "ListItem", "position": 3, "name": f"{city}の{SERIES[series]['industry']}",
             "item": canonical}]},
        {"@type": "WebPage", "url": canonical,
         "name": f"{city}の{SERIES[series]['industry']}｜{store_name(series, row)}",
         "about": {"@type": "Place", "name": f"{pref}{city}"}},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
    ]
    payload = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return f'<script type="application/ld+json">{payload}</script>\n'


def fix_alt(page_html, series, row):
    """alt="" を地名+業種のaltに置き換える（装飾扱いの空alt全廃）。"""
    if row["jis_code"] in EXCLUDE_CODES:
        return page_html
    alt = f'{row["municipality"]}の{SERIES[series]["industry"]} {store_name(series, row)}'
    return page_html.replace('alt=""', f'alt="{esc(alt)}"')


def pref_section(series, pref, pref_slug, rows):
    """都道府県ページを厚くする段落+主要自治体リンク。"""
    major = sorted(rows, key=lambda r: -(DATA.get(r["jis_code"], {}).get("pop") or 0))[:12]
    links = "".join(
        f'<li><a href="/{series}/{r["slug"]}/">{esc(r["municipality"])}の{esc(SERIES[series]["industry"])}｜{esc(store_name(series, r))}</a></li>'
        for r in major)
    culture = PREF_FOOD_CULTURE.get(pref, "")
    specialty = "・".join(PREF_SPECIALTY.get(pref, []))
    return f"""<section class="dx-local" style="max-width:880px;margin:0 auto;padding:48px 20px;line-height:1.9">
<h2>{esc(pref)}の{esc(SERIES[series]['industry'])}と、土地の味</h2>
<p>{esc(culture)}</p>
<p>{esc(pref)}の特産は{specialty}。{esc(SERIES[series]['name'])}は{pref}の全{len(rows)}市町村に店ページがあり、1つの商圏に1店だけ、そのURLのまま本物のお店のページに引き継げます。</p>
<h3>{esc(pref)}の主要な市町村</h3>
<ul>{links}</ul>
</section>
"""


def enhance_store(page_html, series, row, today=None):
    """store_page 出力へSEO強化を後処理で差し込む。除外自治体は無変更。"""
    if row["jis_code"] in EXCLUDE_CODES:
        return page_html
    page_html = page_html.replace("</head>", json_ld(series, row) + "</head>", 1)
    section = local_section(series, row, today=today)
    # 引き継ぎ案内（claim）の直前に入れる。無ければ近隣リンク直前。
    for marker in ('<section class="claim-wrap-sec">', '<div class="claim" id="claim">',
                   '<div class="neighbors">'):
        if marker in page_html:
            page_html = page_html.replace(marker, section + marker, 1)
            break
    else:
        marker = None
    if marker:
        pass
    elif "</main>" in page_html:
        page_html = page_html.replace("</main>", section + "</main>", 1)
    else:
        page_html = page_html.replace("</body>", section + "</body>", 1)
    # alt="" は aria-hidden の装飾・複製画像なので埋めない（本体画像は alt 付き）
    return page_html


def _page_meta(page_html):
    title = re.search(r"<title>(.*?)</title>", page_html, re.S)
    desc = re.search(r'<meta name="description" content="(.*?)"', page_html, re.S)
    canonical = re.search(r'<link rel="canonical" href="(.*?)"', page_html)
    return {
        "title": html.unescape(title.group(1).strip()) if title else "",
        "description": html.unescape(desc.group(1).strip()) if desc else "",
        "canonical": canonical.group(1).strip() if canonical else "",
    }


def _visible_links(page_html, pattern):
    """ページ内に見えているリンクを、重複なし・出現順で返す。"""
    seen, links = set(), []
    for href, label in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', page_html, re.S):
        if href in seen or not re.fullmatch(pattern, href):
            continue
        name = html.unescape(re.sub(r"<[^>]+>", "", label)).strip()
        name = re.sub(r"\s+", " ", name)
        if not name:
            continue
        seen.add(href)
        links.append((href, name))
    return links


def _ld_script(graph):
    payload = json.dumps({"@context": "https://schema.org", "@graph": graph},
                         ensure_ascii=False)
    return f'<script type="application/ld+json">{payload}</script>\n'


def structured_data(page_html, series, kind, pref=None, pref_slug=None):
    """トップ／都道府県／ビジネス視点ページの JSON-LD。

    市町村ページと同じく Restaurant / LocalBusiness は入れない
    （架空の見本店で住所・電話・評価を出していないため）。
    title・description・canonical・リンク一覧はページ自身の表示から取る。
    """
    meta = _page_meta(page_html)
    canonical = meta["canonical"] or f"{SITE}/{series}/"
    series_name = SERIES[series]["name"]
    breadcrumb = [{"@type": "ListItem", "position": 1, "name": series_name,
                   "item": f"{SITE}/{series}/"}]
    page_type = "CollectionPage"
    about = {"@type": "Place", "name": "日本"}
    items = []
    if kind == "pref":
        breadcrumb.append({"@type": "ListItem", "position": 2, "name": pref,
                           "item": canonical})
        about = {"@type": "Place", "name": pref}
        items = _visible_links(page_html, rf"/{series}/{pref_slug}/[^/]+/")
    elif kind == "business":
        page_type = "WebPage"
        breadcrumb.append({"@type": "ListItem", "position": 2, "name": "ビジネス視点",
                           "item": canonical})
        about = {"@type": "Thing", "name": series_name}
    else:  # index（全国トップ）
        items = [(href, name) for href, name in
                 _visible_links(page_html, rf"/{series}/[^/]+/")
                 if href != f"/{series}/business/"]
    graph = [
        {"@type": "BreadcrumbList", "itemListElement": breadcrumb},
        {"@type": page_type, "url": canonical, "name": meta["title"],
         "description": meta["description"], "inLanguage": "ja", "about": about},
    ]
    if items:
        graph.append({
            "@type": "ItemList", "numberOfItems": len(items),
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": name,
                 "url": SITE + href}
                for i, (href, name) in enumerate(items)],
        })
    return _ld_script(graph)


def add_structured_data(page_html, series, kind, pref=None, pref_slug=None):
    """構造化データを </head> 直前へ差し込む（既にあれば何もしない）。"""
    if "application/ld+json" in page_html:
        return page_html
    script = structured_data(page_html, series, kind, pref=pref, pref_slug=pref_slug)
    if "</head>" in page_html:
        return page_html.replace("</head>", script + "</head>", 1)
    return script + page_html


def enhance_index(page_html, series):
    return add_structured_data(page_html, series, "index")


def enhance_business(page_html, series):
    return add_structured_data(page_html, series, "business")


def enhance_pref(page_html, series, pref, pref_slug, rows):
    page_html = add_structured_data(page_html, series, "pref",
                                    pref=pref, pref_slug=pref_slug)
    section = pref_section(series, pref, pref_slug, rows)
    if '<ul class="index-list">' in page_html:
        return page_html.replace('<ul class="index-list">', section + '<ul class="index-list">', 1)
    if "</main>" in page_html:
        return page_html.replace("</main>", section + "</main>", 1)
    return page_html.replace("</body>", section + "</body>", 1)
