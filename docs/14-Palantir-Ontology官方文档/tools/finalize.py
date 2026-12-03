#!/usr/bin/env python3
"""Finalize the corpus: index, image links, verification, README, single file."""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")


def sh(cmd):
    print("\n$ %s" % " ".join(cmd))
    r = subprocess.run(cmd, cwd=ROOT)
    return r.returncode


def rebuild_zh_index():
    en = json.load(open(os.path.join(ROOT, "en", "_index.json"), encoding="utf-8"))
    out = []
    missing = []
    for r in en:
        p = os.path.join(ROOT, "zh", r["file"])
        if not os.path.exists(p):
            missing.append(r["file"])
            continue
        out.append({
            "file": r["file"], "url": r["url"], "title": r.get("title", ""),
            "context": r.get("context", ""), "en_bytes": r.get("bytes", 0),
            "zh_bytes": os.path.getsize(p),
        })
    json.dump(out, open(os.path.join(ROOT, "zh", "_index.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print("zh/_index.json: %d entries (%d missing translations)" % (len(out), len(missing)))
    for m in missing[:20]:
        print("   MISSING zh/%s" % m)
    return out


def main():
    py = sys.executable
    rebuild_zh_index()
    sh([py, os.path.join(TOOLS, "fix_images_final.py")])
    sh([py, os.path.join(TOOLS, "optimize_images.py")])
    sh([py, os.path.join(TOOLS, "verify_links.py")])
    sh([py, os.path.join(TOOLS, "make_readme.py")])
    sh([py, os.path.join(TOOLS, "make_single_file.py")])


if __name__ == "__main__":
    main()
