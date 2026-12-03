#!/usr/bin/env python3
"""Detect Chinese pages that still contain untranslated English prose.

Code blocks, inline code, HTML, link targets and image alts are stripped
first. What remains is prose: any run of >= MIN_RUN consecutive English words
is untranslated text that slipped through.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZH = os.path.join(ROOT, "zh")

FENCE = re.compile(r"```.*?```", re.S)
INLINE = re.compile(r"`[^`\n]*`")
HTML = re.compile(r"<[^>]+>")
LINKURL = re.compile(r"\]\([^)]*\)")
IMGALT = re.compile(r"!\[[^\]]*\]")
URL = re.compile(r"https?://\S+")
IMGPATH = re.compile(r"[^\s()\[\]]*\.(?:png|jpe?g|gif|svg|webp)")
CURLY = re.compile(r":::+\w*\{[^}]*\}")
COMMENT = re.compile(r"<!--.*?-->", re.S)
WORD = re.compile(r"[A-Za-z][A-Za-z'\-]*")
MIN_RUN = 8


def prose(text):
    t = COMMENT.sub(" ", text)
    t = FENCE.sub(" ", t)
    t = INLINE.sub(" ", t)
    t = CURLY.sub(" ", t)
    t = HTML.sub(" ", t)
    t = IMGALT.sub(" ", t)
    t = LINKURL.sub(" ", t)
    t = URL.sub(" ", t)
    t = IMGPATH.sub(" ", t)
    return t


def runs(text):
    """Yield runs of >= MIN_RUN consecutive English words."""
    out = []
    cur = []
    for line in text.split("\n"):
        words = WORD.findall(line)
        if not words:
            if len(cur) >= MIN_RUN:
                out.append(" ".join(cur))
            cur = []
            continue
        # a line that is mostly CJK breaks the run
        cjk = sum(1 for ch in line if "一" <= ch <= "鿿")
        if cjk > 3:
            if len(cur) >= MIN_RUN:
                out.append(" ".join(cur))
            cur = []
            continue
        cur.extend(words)
    if len(cur) >= MIN_RUN:
        out.append(" ".join(cur))
    return out


def main():
    index = json.load(open(os.path.join(ZH, "_index.json"), encoding="utf-8"))
    flagged = []
    for rec in index:
        p = os.path.join(ZH, rec["file"])
        if not os.path.exists(p):
            continue
        t = prose(open(p, encoding="utf-8").read())
        r = runs(t)
        if r:
            flagged.append((len(r), sum(len(x.split()) for x in r), rec["file"], r))
    flagged.sort(reverse=True)
    total_words = sum(f[1] for f in flagged)
    print("pages with untranslated English prose: %d  (total %d english words)"
          % (len(flagged), total_words))
    for n, w, f, r in flagged:
        print("\n%-60s  %d runs / %d words" % (f, n, w))
        for x in r[:3]:
            print("    · %s" % x[:150])
    with open(os.path.join(ROOT, "zh", "_untranslated.txt"), "w", encoding="utf-8") as fh:
        for _, _, f, _ in flagged:
            fh.write(f + "\n")


if __name__ == "__main__":
    main()
