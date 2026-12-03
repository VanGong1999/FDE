#!/usr/bin/env python3
"""Quality check: flag translated pages that still contain a lot of English.

Strips code fences, inline code, URLs and HTML first, then measures the share
of CJK characters among the remaining alphabetic text. Pages below the
threshold are re-queued for translation.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZH = os.path.join(ROOT, "zh")

FENCE = re.compile(r"```.*?```", re.S)
INLINE = re.compile(r"`[^`\n]*`")
URL = re.compile(r"https?://\S+")
LINKURL = re.compile(r"\]\([^)]*\)")
HTML = re.compile(r"<[^>]+>")
CJK = re.compile(r"[一-鿿]")
LATIN = re.compile(r"[A-Za-z]")

index = json.load(open(os.path.join(ZH, "_index.json"), encoding="utf-8"))

rows = []
for rec in index:
    p = os.path.join(ZH, rec["file"])
    if not os.path.exists(p):
        continue
    t = open(p, encoding="utf-8").read()
    t = FENCE.sub(" ", t)
    t = INLINE.sub(" ", t)
    t = URL.sub(" ", t)
    t = LINKURL.sub(" ", t)
    t = HTML.sub(" ", t)
    cjk = len(CJK.findall(t))
    latin = len(LATIN.findall(t))
    ratio = cjk / (cjk + latin) if (cjk + latin) else 1.0
    rows.append((ratio, cjk, latin, rec["file"]))

rows.sort()
print("pages: %d" % len(rows))
print("median CJK ratio: %.3f" % (rows[len(rows) // 2][0]))
print("\nlowest 25:")
for r in rows[:25]:
    print("  %.3f  cjk=%-6d latin=%-6d %s" % r)
low = [r for r in rows if r[0] < 0.55]
print("\nbelow 0.55: %d" % len(low))
if len(sys.argv) > 1 and sys.argv[1] == "--fix":
    with open(os.path.join(ROOT, "zh", "_needs_retranslate.txt"), "w") as fh:
        for r in low:
            fh.write(r[3] + "\n")
    print("wrote zh/_needs_retranslate.txt")
