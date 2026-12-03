#!/usr/bin/env python3
"""Download every image referenced by the scraped docs and rewrite the links.

Source images live under  https://www.palantir.com/docs/resources/...
They are stored locally under  images/<same relative path>  and the Markdown
links are rewritten to relative paths so the translated docs render offline.
"""
import os
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGES = os.path.join(ROOT, "images")
ORIGIN = "https://www.palantir.com"

IMG_MD = re.compile(r"(!\[[^\]]*\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))")
IMG_HTML = re.compile(r"(<img\b[^>]*?\bsrc=[\"'])([^\"']+)([\"'])", re.I)
BG_URL = re.compile(r"url\((['\"]?)([^)'\"]+)\1\)")

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}


def collect_urls(text):
    urls = []
    for m in IMG_MD.finditer(text):
        urls.append(m.group(2))
    for m in IMG_HTML.finditer(text):
        urls.append(m.group(2))
    for m in BG_URL.finditer(text):
        u = m.group(2)
        if u.lower().split("?")[0].endswith((".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp")):
            urls.append(u)
    return urls


def local_path(url):
    """Map a remote url to a path under images/."""
    p = urlparse(url)
    if not p.netloc:
        path = p.path
    else:
        path = p.path
    if path.startswith("/docs/resources/"):
        path = path[len("/docs/resources/"):]
    else:
        path = path.lstrip("/")
    return os.path.join(IMAGES, path)


def download(url):
    dest = local_path(url)
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return ("skip", url, dest)
    full = url if url.startswith("http") else urljoin(ORIGIN, url)
    try:
        req = urllib.request.Request(full, headers=UA)
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = resp.read()
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as fh:
            fh.write(data)
        return ("ok", url, dest)
    except Exception as exc:  # noqa: BLE001
        return ("err", url, repr(exc)[:100])


def rewrite(text, page_path):
    """Rewrite remote image urls to relative local paths."""
    def rel(target):
        relpath = os.path.relpath(target, os.path.dirname(page_path))
        return relpath.replace(os.sep, "/")

    def md(m):
        u = m.group(2)
        if u.startswith(("http://", "https://", "data:")):
            return m.group(0)
        if not re.search(r"\.(png|jpe?g|gif|svg|webp)(\?|$)", u, re.I):
            return m.group(0)
        return m.group(1) + rel(local_path(u)) + m.group(3)

    def html(m):
        u = m.group(2)
        if u.startswith(("http://", "https://", "data:")):
            return m.group(0)
        if not re.search(r"\.(png|jpe?g|gif|svg|webp)(\?|$)", u, re.I):
            return m.group(0)
        return m.group(1) + rel(local_path(u)) + m.group(3)

    return IMG_MD.sub(md, IMG_HTML.sub(html, text))


def main():
    targets = []
    for sub in ("en", "zh"):
        base = os.path.join(ROOT, sub)
        for dp, _, fns in os.walk(base):
            for fn in fns:
                if fn.endswith(".md"):
                    targets.append(os.path.join(dp, fn))

    # 1. collect every referenced image url
    urls = set()
    for p in targets:
        urls.update(collect_urls(open(p, encoding="utf-8").read()))
    urls = sorted(u for u in urls if not u.startswith("data:"))
    print("referenced image urls: %d" % len(urls))

    # 2. download
    stats = {}
    with ThreadPoolExecutor(max_workers=10) as pool:
        for status, url, dest in pool.map(download, urls):
            stats[status] = stats.get(status, 0) + 1
            if status == "err":
                print("ERR %s -> %s" % (url, dest))
    print("download:", stats)

    # 3. rewrite links in place
    n = 0
    for p in targets:
        text = open(p, encoding="utf-8").read()
        new = rewrite(text, os.path.relpath(p, ROOT))
        if new != text:
            open(p, "w", encoding="utf-8").write(new)
            n += 1
    print("rewrote %d/%d files" % (n, len(targets)))


if __name__ == "__main__":
    main()
