#!/usr/bin/env python3
"""Resolve the docs' legacy relative `./media/foo.png` image references.

The Palantir docs store some images with a relative `./media/<file>` path. The
site resolves those to `/docs/resources/foundry/<section>/<file>` (the
`media/` segment is dropped). This script downloads them into
`images/foundry/<section>/<file>` and rewrites every Markdown reference --
in both `en/` and `zh/` -- to the correct local relative path.
"""
import os
import re
import shutil
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGES = os.path.join(ROOT, "images")
ORIGIN = "https://www.palantir.com"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                    "AppleWebKit/537.36 Chrome/120.0 Safari/537.36"}

# `...images/media/<name>` (already-rewritten form) or `./media/<name>` (raw form)
REF = re.compile(r"((?:\.\./)*\.?/?images/media/|\./media/)([A-Za-z0-9_.\-]+)")

jobs = {}   # (context, name) -> (remote_url, local_path)


def context_of(path):
    rel = os.path.relpath(path, ROOT)
    parts = rel.split(os.sep)
    return parts[1] if len(parts) > 2 else "misc"


def download(key):
    ctx, name = key
    remote = "%s/docs/resources/foundry/%s/%s" % (ORIGIN, ctx, name)
    local = os.path.join(IMAGES, "foundry", ctx, name)
    if os.path.exists(local) and os.path.getsize(local) > 0:
        with open(local, "rb") as fh:
            head = fh.read(6)
            if head[:4] in (b"\x89PNG", b"\xff\xd8\xff\xe0", b"GIF8") or \
                    head[:5].lower().startswith(b"<?xml") or head[:4].lower().startswith(b"<svg"):
                return ("cached", local)
    try:
        req = urllib.request.Request(remote, headers=UA)
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = resp.read()
        if not (data[:4] in (b"\x89PNG", b"\xff\xd8\xff\xe0", b"GIF8", b"RIFF")
            or data[:5].lower().startswith(b"<?xml") or data[:4].lower().startswith(b"<svg")):
            return ("bad", "%s -> not an image (%s)" % (remote, data[:20]))
        os.makedirs(os.path.dirname(local), exist_ok=True)
        with open(local, "wb") as fh:
            fh.write(data)
        return ("ok", local)
    except Exception as exc:  # noqa: BLE001
        return ("err", "%s -> %r" % (remote, exc))


def main():
    targets = []
    for sub in ("en", "zh"):
        for dp, _, fns in os.walk(os.path.join(ROOT, sub)):
            for fn in fns:
                if fn.endswith(".md"):
                    targets.append(os.path.join(dp, fn))

    # 1. drop the bogus HTML "images" left over from the first pass
    bogus = os.path.join(IMAGES, "media")
    if os.path.isdir(bogus):
        shutil.rmtree(bogus)
        print("removed broken images/media/")

    # 2. collect (context, name) pairs
    for p in targets:
        text = open(p, encoding="utf-8").read()
        ctx = context_of(p)
        for m in REF.finditer(text):
            jobs[(ctx, m.group(2))] = True
    print("relative image refs to resolve: %d (unique %d)"
          % (sum(len(REF.findall(open(p, encoding='utf-8').read())) for p in targets), len(jobs)))

    # 3. download
    stats = {}
    with ThreadPoolExecutor(max_workers=10) as pool:
        for status, info in pool.map(download, list(jobs)):
            stats[status] = stats.get(status, 0) + 1
            if status in ("bad", "err"):
                print("  %-3s %s" % (status, info))
    print("download:", stats)

    # 4. rewrite the references
    n = 0
    for p in targets:
        text = open(p, encoding="utf-8").read()
        ctx = context_of(p)
        local_dir = os.path.join("images", "foundry", ctx)
        rel = os.path.relpath(local_dir, os.path.dirname(os.path.relpath(p, ROOT))).replace(os.sep, "/")

        def sub(m):
            return "%s%s" % (rel, m.group(2))

        new = REF.sub(sub, text)
        if new != text:
            open(p, "w", encoding="utf-8").write(new)
            n += 1
    print("rewrote %d/%d files" % (n, len(targets)))


if __name__ == "__main__":
    main()
