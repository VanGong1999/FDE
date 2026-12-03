#!/usr/bin/env python3
"""Scrape the Palantir Foundry 'Ontology building' doc section.

Pulls the raw Markdown source of every page out of the Next.js __NEXT_DATA__
payload (docs.palantir.com renders the page body from `pageProps.markdown`).

Output:
  en/<section>/<page>.md   raw English markdown
  en/_index.json           metadata for every page
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EN = os.path.join(ROOT, "en")
UA = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}
NEXT_DATA = re.compile(
    r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', re.S
)


def fetch(url, tries=4):
    last = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=90) as resp:
                return resp.read().decode("utf-8", "replace")
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(1.5 * (attempt + 1))
    raise last


def scrape_one(url):
    """Fetch one docs URL -> dict with title/markdown/metadata."""
    html = fetch(url)
    m = NEXT_DATA.search(html)
    if not m:
        raise RuntimeError("no __NEXT_DATA__ in %s" % url)
    props = json.loads(m.group(1))["props"]["pageProps"]

    markdown = props.get("markdown") or ""
    meta = (props.get("metadata") or {}).get("data") or {}
    nav = props.get("sidebarNavProps") or {}

    # Section label: nearest enclosing nav group title for this page's context.
    context = props.get("context") or props.get("categoryId") or ""

    return {
        "url": url,
        "path": props.get("sectionId") or "",
        "context": context,
        "title": meta.get("pageTitle") or props.get("navBarText", {}).get("title", ""),
        "seoDescription": meta.get("seoDescription", ""),
        "markdown": markdown,
        "toc": props.get("tableOfContentsItems") or [],
        "navItems": len(nav.get("items") or []),
    }


def slugify(text):
    text = re.sub(r"[^\w一-鿿\- ]+", "", text).strip().lower()
    text = re.sub(r"[\s_]+", "-", text)
    return text or "untitled"


def main():
    urls = [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    results = []
    failed = []

    def job(url):
        try:
            r = scrape_one(url)
            print("OK  %-6s %s" % (len(r["markdown"]), url), flush=True)
            return r
        except Exception as exc:  # noqa: BLE001
            print("ERR %s -> %s" % (url, exc), flush=True)
            return {"url": url, "error": str(exc)}

    with ThreadPoolExecutor(max_workers=8) as pool:
        for r in pool.map(job, urls):
            if "error" in r:
                failed.append(r)
            else:
                results.append(r)

    index = []
    used = {}
    for r in results:
        sec = r["context"] or "misc"
        base = slugify(r["url"].rstrip("/").split("/")[-1]) or slugify(r["title"])
        name = base + ".md"
        n = used.get(name, 0)
        used[name] = n + 1
        if n:
            name = "%s-%d.md" % (base, n)
        rel = os.path.join(sec, name)
        path = os.path.join(EN, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(r["markdown"])
        r["file"] = rel
        r["bytes"] = len(r["markdown"])
        index.append(r)

    index.sort(key=lambda x: (x["context"], x["url"]))
    with open(os.path.join(EN, "_index.json"), "w", encoding="utf-8") as fh:
        json.dump(index, fh, ensure_ascii=False, indent=1)

    total = sum(r["bytes"] for r in index)
    print("\n=== scraped %d ok, %d failed, %.1f MB markdown ===" %
          (len(index), len(failed), total / 1e6))
    for f in failed:
        print("FAILED:", f["url"], f["error"])
    for ctx in sorted(set(r["context"] for r in index)):
        print("  %-28s %d" % (ctx, sum(1 for r in index if r["context"] == ctx)))


if __name__ == "__main__":
    main()
