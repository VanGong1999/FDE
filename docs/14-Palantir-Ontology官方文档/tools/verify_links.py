#!/usr/bin/env python3
"""Verify every local image reference in the corpus resolves to a real file."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MD_IMG = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
HTML_IMG = re.compile(r"<img\b[^>]*?\bsrc=[\"']([^\"']+)[\"']", re.I)

missing = {}
checked = 0
for sub in ("en", "zh"):
    for dp, _, fns in os.walk(os.path.join(ROOT, sub)):
        for fn in fns:
            if not fn.endswith(".md"):
                continue
            p = os.path.join(dp, fn)
            text = open(p, encoding="utf-8").read()
            refs = set(MD_IMG.findall(text)) | set(HTML_IMG.findall(text))
            for r in refs:
                if r.startswith(("http://", "https://", "data:", "#")):
                    continue
                checked += 1
                target = os.path.normpath(os.path.join(os.path.dirname(p), r))
                if not os.path.exists(target):
                    missing.setdefault(r, []).append(os.path.relpath(p, ROOT))

print("checked %d local image refs" % checked)
print("missing distinct: %d" % len(missing))
for r, files in sorted(missing.items(), key=lambda kv: -len(kv[1]))[:25]:
    print("  %-70s used in %d files (e.g. %s)" % (r, len(files), files[0]))
sys.exit(1 if missing else 0)
