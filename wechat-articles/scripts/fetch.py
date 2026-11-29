#!/usr/bin/env python3
"""Download the WeChat MP article pages listed in plan.md into gzipped HTML
snapshots. Nothing is parsed here — extract.py does that later.

    python3 fetch.py --plan ../../plan.md --dir ../fde
"""
import os
import re
import sys
import gzip
import json
import time
import argparse
import urllib.request
import urllib.error
import concurrent.futures

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

URL_RE = re.compile(r"https?://mp\.weixin\.qq\.com/s/[A-Za-z0-9_\-]+")


def read_urls(path):
    """Unique WeChat links from plan.md, in file order."""
    text = open(path, encoding="utf-8").read()
    seen, urls = set(), []
    for u in URL_RE.findall(text):
        if u not in seen:
            seen.add(u)
            urls.append(u)
    return urls


def fetch(url, referer, timeout=60, retries=3):
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": UA,
                "Referer": referer,
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "zh-CN,zh;q=0.9",
            })
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry on anything transient
            last = e
            time.sleep(2 * (attempt + 1))
    raise last


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "..", "plan.md"))
    ap.add_argument("--dir", required=True, help="series directory, e.g. ../fde")
    ap.add_argument("--force", action="store_true", help="re-download existing snapshots")
    args = ap.parse_args()

    series = os.path.abspath(args.dir)
    html_dir = os.path.join(series, "html")
    os.makedirs(html_dir, exist_ok=True)

    urls = read_urls(args.plan)
    print(f"{len(urls)} unique URLs from {args.plan}")

    results, errors = [], []

    def job(i):
        n, url = i
        dest = os.path.join(html_dir, f"art{n}.html.gz")
        if os.path.exists(dest) and not args.force:
            with gzip.open(dest, "rb") as f:
                data = f.read()
            if data:
                return n, url, len(data), "cached"
        data = fetch(url, referer="https://mp.weixin.qq.com/")
        if b"js_content" not in data:
            raise ValueError("no #js_content (deleted / paywalled / anti-crawl page)")
        with gzip.open(dest, "wb") as f:
            f.write(data)
        return n, url, len(data), "ok"

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(job, i): i for i in enumerate(urls, 1)}
        for f in concurrent.futures.as_completed(futs):
            n, url = futs[f]
            try:
                _, _, size, how = f.result()
                print(f"  art{n:02d} {how:6s} {size/1e6:6.2f} MB  {url}", flush=True)
                results.append((n, url))
            except Exception as e:  # noqa: BLE001
                print(f"  art{n:02d} FAILED {url} -> {e}", file=sys.stderr, flush=True)
                errors.append((n, url, str(e)))

    results.sort()
    json.dump({"urls": [u for _, u in results],
               "errors": [{"n": n, "url": u, "error": e} for n, u, e in errors]},
              open(os.path.join(series, "_urls.json"), "w"), ensure_ascii=False, indent=1)
    print(f"\nfetched {len(results)}/{len(urls)}  ->  {html_dir}")
    if errors:
        print("errors:", file=sys.stderr)
        for n, u, e in errors:
            print(f"  art{n:02d} {u} {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
