#!/usr/bin/env python3
"""Repair + normalise every image reference so it points at a local file.

Two families of reference exist in the corpus:

  A. absolute  ``/docs/resources/foundry/<section>/<name>``   (already fine)
  B. relative  ``./media/<name>``                            (legacy form)

Both must end up as ``<relative path>/images/foundry/<section>/<name>`` where
``<section>`` is the Foundry section the page belongs to. This script rewrites
the references, downloads anything still missing and verifies the result.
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
EXT = r"[A-Za-z0-9_.\-]+\.(?:png|jpe?g|gif|svg|webp)"

MD_IMG = re.compile(r"(!\[[^\]]*\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))")
HTML_IMG = re.compile(r"(<img\b[^>]*?\bsrc=[\"'])([^\"']+)([\"'])", re.I)

# any path that ends in an image file name, however mangled
ANY_IMG = re.compile(r"[^\s\"'()\[\]]*?" + EXT)


def is_image_ref(u):
    return bool(re.match(r"^" + EXT + r"$", os.path.basename(u.split("?")[0])))


def context_of(path):
    rel = os.path.relpath(path, ROOT)
    parts = rel.split(os.sep)
    return parts[1] if len(parts) > 2 else "misc"


def fetch(ctx, name):
    """Download /docs/resources/foundry/<ctx>/<name> -> images/foundry/<ctx>/<name>."""
    remote = "%s/docs/resources/foundry/%s/%s" % (ORIGIN, ctx, name)
    local = os.path.join(IMAGES, "foundry", ctx, name)
    if os.path.exists(local) and os.path.getsize(local) > 0:
        return ("cached", local)
    try:
        req = urllib.request.Request(remote, headers=UA)
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = resp.read()
        head = data[:6]
        if not (head[:4] in (b"\x89PNG", b"\xff\xd8\xff\xe0", b"GIF8", b"RIFF")
                or head[:5].lower().startswith(b"<?xml")
                or head[:4].lower().startswith(b"<svg")):
            return ("bad", remote)
        os.makedirs(os.path.dirname(local), exist_ok=True)
        with open(local, "wb") as fh:
            fh.write(data)
        return ("ok", local)
    except Exception as exc:  # noqa: BLE001
        return ("err", "%s -> %r" % (remote, exc))


def main():
    # purge the broken HTML placeholders from the very first pass
    for junk in (os.path.join(IMAGES, "media"),):
        if os.path.isdir(junk):
            shutil.rmtree(junk)
            print("removed", junk)

    targets = []
    for sub in ("en", "zh"):
        for dp, _, fns in os.walk(os.path.join(ROOT, sub)):
            for fn in fns:
                if fn.endswith(".md"):
                    targets.append(os.path.join(dp, fn))

    need = set()     # (ctx, name) that must exist locally
    rewritten = 0

    for p in targets:
        text = open(p, encoding="utf-8").read()
        ctx = context_of(p)
        page_dir = os.path.dirname(os.path.relpath(p, ROOT))
        local_dir = os.path.join("images", "foundry", ctx)
        prefix = os.path.relpath(local_dir, page_dir).replace(os.sep, "/")

        def fix(u):
            if u.startswith(("http://", "https://", "data:")):
                return u
            base = os.path.basename(u.split("?")[0].split("#")[0])
            if not is_image_ref(u):
                return u
            need.add((ctx, base))
            return "%s/%s" % (prefix, base)

        def md(m):
            return m.group(1) + fix(m.group(2)) + m.group(3)

        def html(m):
            return m.group(1) + fix(m.group(2)) + m.group(3)

        new = MD_IMG.sub(md, HTML_IMG.sub(html, text))
        if new != text:
            open(p, "w", encoding="utf-8").write(new)
            rewritten += 1

    print("rewrote %d/%d files" % (rewritten, len(targets)))
    print("distinct local images needed: %d" % len(need))

    stats = {}
    with ThreadPoolExecutor(max_workers=10) as pool:
        for status, info in pool.map(lambda k: fetch(*k), sorted(need)):
            stats[status] = stats.get(status, 0) + 1
            if status in ("bad", "err"):
                print("  %-3s %s" % (status, info))
    print("download:", stats)


if __name__ == "__main__":
    main()
