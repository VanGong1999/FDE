#!/usr/bin/env python3
"""Re-translate only the chunks that silently fell back to English.

`detect_failed.py` locates English chunks that survived inside an otherwise
translated page. This script translates just those chunks and splices the
result back into the Chinese file, leaving the already-good text untouched.
"""
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from translate import (  # noqa: E402
    SYSTEM, api_call, mask, unmask, split_chunks, log,
)

ZH = os.path.join(ROOT, "zh")
WORKERS = int(os.environ.get("REPAIR_WORKERS", "8"))


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def flexible_re(chunk):
    """Regex matching the chunk with flexible whitespace."""
    parts = re.split(r"(\s+)", chunk)
    out = []
    for p in parts:
        if p.strip() == "":
            out.append(r"\s+")
        else:
            out.append(re.escape(p))
    return re.compile("".join(out))


def translate_one_chunk(ch):
    masked, store = mask(ch)
    user = (
        "把下面的 Palantir 文档片段翻译成简体中文。严格遵守系统提示的规则，"
        "只输出译文：\n\n<source>\n" + masked + "\n</source>"
    )
    return unmask(api_call(SYSTEM, user), store)


def process(rec):
    rel = rec["file"]
    ep = os.path.join(ROOT, "en", rel)
    zp = os.path.join(ZH, rel)
    if not os.path.exists(zp):
        return ("skip", rel, 0)
    src = open(ep, encoding="utf-8").read()
    text = open(zp, encoding="utf-8").read()
    flat = norm(text)

    todo = [c for c in split_chunks(src) if len(norm(c)) > 80 and norm(c) in flat]
    if not todo:
        return ("clean", rel, 0)

    done = 0
    for ch in todo:
        try:
            new = translate_one_chunk(ch)
        except Exception as exc:  # noqa: BLE001
            log("  !! %s: %s" % (rel, exc))
            continue
        if ch in text:
            text = text.replace(ch, new, 1)
        else:
            rx = flexible_re(ch)
            text, n = rx.subn(lambda m: new, text, count=1)
            if n == 0:
                log("  !! %s: could not splice chunk" % rel)
                continue
        done += 1
    open(zp, "w", encoding="utf-8").write(text)
    return ("fixed", rel, done)


def main():
    en = json.load(open(os.path.join(ROOT, "en", "_index.json"), encoding="utf-8"))
    todo = set()
    p = os.path.join(ZH, "_needs_retranslate.txt")
    if os.path.exists(p):
        todo = {l.strip() for l in open(p, encoding="utf-8") if l.strip()}
    work = [r for r in en if r["file"] in todo]
    if "--reverse" in sys.argv:
        work = list(reversed(work))
    print("repairing %d pages" % len(work))

    stats = {}
    done_n = 0
    def safe(rec):
        try:
            return process(rec)
        except Exception as exc:  # noqa: BLE001
            log("  !! %s: %r" % (rec.get("file"), exc))
            return ("error", rec.get("file", "?"), 0)

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for status, rel, n in pool.map(safe, work):
            stats[status] = stats.get(status, 0) + 1
            done_n += n
            log("[fixed %d chunks] %s" % (n, rel))
    print("pages:", stats, "chunks re-translated:", done_n)


if __name__ == "__main__":
    main()
