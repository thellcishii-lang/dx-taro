#!/usr/bin/env python3
"""SEO強化の代表自治体プレビューを生成する（全国反映前の確認用）。

既存の公開HTML（千葉市・川越市・札幌市 × 4シリーズ、千葉県ページ）を読み、
seo_common.enhance_* を当てた結果を
~/workspace/proactivity/2026-12-24-seo-kyouka/preview/ に書き出す。
公開側のファイルは変更しない。
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo_common

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.expanduser("~/workspace/proactivity/2026-12-24-seo-kyouka/preview")
SAMPLES = [("千葉県", "千葉市"), ("埼玉県", "川越市"), ("北海道", "札幌市")]


def main():
    rows = list(csv.DictReader(open(os.path.join(ROOT, "tools", "municipalities.csv"), encoding="utf-8")))
    os.makedirs(OUT, exist_ok=True)
    made = []
    for pref, city in SAMPLES:
        row = next(r for r in rows if r["prefecture"] == pref and r["municipality"] == city)
        for series in seo_common.SERIES:
            src = os.path.join(ROOT, series, row["slug"], "index.html")
            page = open(src, encoding="utf-8").read()
            # 近隣リンクを本当の隣接に差し替えるのは生成器側の仕事。
            # プレビューではSEOセクション内の隣接リンクで確認する。
            out = seo_common.enhance_store(page, series, row)
            name = f"{series}-{row['municipality_slug']}.html"
            open(os.path.join(OUT, name), "w", encoding="utf-8").write(out)
            made.append((name, len(out), out.count('alt=""'), "dx-local" in out, "FAQPage" in out))
    # 都道府県ページ代表（千葉県・串焼き）
    prows = [r for r in rows if r["prefecture"] == "千葉県"]
    src = os.path.join(ROOT, "kushiyaki", "chiba", "index.html")
    out = seo_common.enhance_pref(open(src, encoding="utf-8").read(),
                                  "kushiyaki", "千葉県", "chiba", prows)
    open(os.path.join(OUT, "kushiyaki-pref-chiba.html"), "w", encoding="utf-8").write(out)
    made.append(("kushiyaki-pref-chiba.html", len(out), out.count('alt=""'), "dx-local" in out, False))
    for m in made:
        print(m)


if __name__ == "__main__":
    main()
