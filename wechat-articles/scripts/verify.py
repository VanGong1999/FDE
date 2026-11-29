#!/usr/bin/env python3
"""Fidelity check: compare every article's Markdown against the raw HTML
snapshot it came from.

For each article we take the visible text of #js_content from the HTML and
count the Chinese characters, then count them again in the generated Markdown.
A ratio near 1.0 means nothing was dropped by the HTML -> Markdown conversion.
"""
import os
import re
import json
import gzip
import argparse

from bs4 import BeautifulSoup

CN = re.compile(r"[一-鿿]")


def read_html(path):
    if path.endswith(".gz"):
        with gzip.open(path, "rt", encoding="utf-8", errors="replace") as f:
            return f.read()
    return open(path, encoding="utf-8", errors="replace").read()


def cn_count(s):
    return len(CN.findall(s))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True, help="series directory, e.g. ../fde")
    ap.add_argument("--polished", action="store_true", help="check articles-polished/ too")
    args = ap.parse_args()
    series = os.path.abspath(args.dir)

    idx = json.load(open(os.path.join(series, "_index.json")))["index"]
    print(f"{'art':>6} {'html_cn':>8} {'md_cn':>8} {'ratio':>7} {'imgs':>9}  status")
    tot_h = tot_m = 0
    bad = []
    for e in idx:
        html = read_html(os.path.join(series, "html", f"art{e['n']}.html.gz"))
        soup = BeautifulSoup(html, "html.parser")
        content = soup.select_one("#js_content")
        h_cn = cn_count(content.get_text("", strip=True)) if content else 0
        h_img = len(content.find_all("img")) if content else 0

        md = open(os.path.join(series, "articles", e["file"]), encoding="utf-8").read()
        body = md.split("---\n", 2)[2]
        m_cn = cn_count(body)
        m_img = len(re.findall(r"!\[[^\]]*\]\([^)]+\)", body))
        ratio = m_cn / max(h_cn, 1)
        tot_h += h_cn
        tot_m += m_cn
        ok = 0.97 <= ratio <= 1.03 and m_img == h_img
        if not ok:
            bad.append(e["n"])
        print(f"art{e['n']:02d} {h_cn:8d} {m_cn:8d} {ratio:7.3f} "
              f"{h_img:4d}/{m_img:<4d}  {'OK' if ok else 'MISMATCH'}")

    print(f"\ntotal html_cn={tot_h} md_cn={tot_m} ratio={tot_m/max(tot_h,1):.4f}")

    if args.polished:
        pol = os.path.join(series, "articles-polished")
        if not os.path.isdir(pol):
            return
        print("\npolished vs raw:")
        for e in idx:
            p = os.path.join(pol, e["file"])
            if not os.path.exists(p):
                print(f"  art{e['n']:02d}  MISSING")
                continue
            txt = open(p, encoding="utf-8").read()
            body = txt.split("---\n", 2)[2]
            body = re.sub(r"^#\s+.*\n", "", body, count=1)
            body = body.split("\n## 摘要")[0]
            raw = open(os.path.join(series, "articles", e["file"]), encoding="utf-8").read()
            raw = re.sub(r"^#\s+.*\n", "", raw.split("---\n", 2)[2], count=1)
            r = cn_count(body) / max(cn_count(raw), 1)
            i_p = len(re.findall(r"!\[[^\]]*\]\([^)]+\)", body))
            i_r = len(re.findall(r"!\[[^\]]*\]\([^)]+\)", raw))
            print(f"  art{e['n']:02d} ratio={r:.3f} imgs {i_r}->{i_p} "
                  f"{'OK' if 0.97 <= r <= 1.03 and i_p == i_r else 'MISMATCH'}")

    if bad:
        print(f"\nMISMATCH in: {bad}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
