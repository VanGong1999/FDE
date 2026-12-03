#!/usr/bin/env python3
"""Find translated pages whose chunks silently fell back to English.

When an API call fails, `translate.py` keeps the original English chunk. This
detector re-splits the English source into chunks and looks for those chunks
verbatim inside the Chinese output.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from translate import split_chunks  # noqa: E402


FENCE = re.compile(r"```.*?```", re.S)
INLINE = re.compile(r"`[^`\n]*`")


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def prose(chunk):
    """Strip code (which stays in English by design) before matching."""
    s = FENCE.sub(" ", chunk)
    s = INLINE.sub(" ", s)
    return norm(s)


def main():
    en = json.load(open(os.path.join(ROOT, "en", "_index.json"), encoding="utf-8"))
    report = []
    for rec in en:
        ep = os.path.join(ROOT, "en", rec["file"])
        zp = os.path.join(ROOT, "zh", rec["file"])
        if not os.path.exists(zp):
            report.append((rec["file"], -1, "no translation"))
            continue
        src = open(ep, encoding="utf-8").read()
        out = norm(open(zp, encoding="utf-8").read())
        chunks = [c for c in split_chunks(src) if len(prose(c)) > 80]
        bad = [c for c in chunks if prose(c) and prose(c) in out]
        if bad:
            report.append((rec["file"], len(bad), "english prose kept"))
    report.sort(key=lambda r: -r[1])
    print("pages with untranslated chunks: %d" % sum(1 for r in report if r[1] != 0))
    total = sum(r[1] for r in report if r[1] > 0)
    print("total english chunks kept: %d" % total)
    for f, n, why in report[:60]:
        print("  %-70s %s" % (f, n if n > 0 else why))
    with open(os.path.join(ROOT, "zh", "_needs_retranslate.txt"), "w", encoding="utf-8") as fh:
        for f, n, why in report:
            if n != 0:
                fh.write(f + "\n")


if __name__ == "__main__":
    main()
