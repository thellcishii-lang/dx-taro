#!/usr/bin/env python3
"""sitemapをシリーズ別に分割し、sitemap index + lastmod を付ける（案⑥）。

既存 sitemap.xml のURLを読み、シリーズ別ファイル
(sitemap-maruhachi.xml 等) とその他 (sitemap-main.xml) に分け、
sitemap.xml 自体は index にする。
lastmod は各HTMLファイルの更新日（実際に再生成された日）を使う。
変わっていないのに lastmod だけ進めることはしない。
"""
import os
import re
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://dx-taro.com"
SERIES = ["maruhachi", "curry", "gyoza", "kushiyaki"]


def url_to_path(url):
    path = url[len(SITE):].strip("/")
    if not path:
        return os.path.join(ROOT, "index.html")
    cand = os.path.join(ROOT, path, "index.html")
    if os.path.exists(cand):
        return cand
    return os.path.join(ROOT, path)


def lastmod(url):
    p = url_to_path(url)
    if os.path.exists(p):
        return datetime.fromtimestamp(os.path.getmtime(p)).strftime("%Y-%m-%d")
    return None


def main():
    # 既存の分割ファイルがあればそちらから、なければ sitemap.xml から読む
    urls = []
    sources = [os.path.join(ROOT, f"sitemap-{s}.xml") for s in SERIES + ["main"]]
    if all(os.path.exists(s) for s in sources):
        for s in sources:
            urls += re.findall(r"<loc>([^<]+)</loc>", open(s, encoding="utf-8").read())
    else:
        urls = re.findall(r"<loc>([^<]+)</loc>",
                          open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read())
    urls = sorted(set(urls))
    groups = {s: [] for s in SERIES + ["main"]}
    for u in urls:
        m = re.match(rf"{re.escape(SITE)}/({'|'.join(SERIES)})/", u)
        groups[m.group(1) if m else "main"].append(u)

    index_entries = []
    for name, group in groups.items():
        entries = []
        newest = ""
        for u in group:
            lm = lastmod(u)
            if lm and lm > newest:
                newest = lm
            entries.append(f"<url><loc>{u}</loc>" + (f"<lastmod>{lm}</lastmod>" if lm else "") + "</url>")
        body = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + "\n".join(entries) + "\n</urlset>\n")
        with open(os.path.join(ROOT, f"sitemap-{name}.xml"), "w", encoding="utf-8") as f:
            f.write(body)
        index_entries.append(
            f"<sitemap><loc>{SITE}/sitemap-{name}.xml</loc>"
            + (f"<lastmod>{newest}</lastmod>" if newest else "") + "</sitemap>")
        print(name, len(group), "newest", newest)

    index = ('<?xml version="1.0" encoding="UTF-8"?>\n'
             '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
             + "\n".join(index_entries) + "\n</sitemapindex>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(index)
    print("total", len(urls))


if __name__ == "__main__":
    main()
