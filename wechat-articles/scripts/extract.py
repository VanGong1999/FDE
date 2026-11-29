#!/usr/bin/env python3
"""Extract WeChat MP articles (plan.md links) into Markdown + local images."""
import os
import re
import sys
import json
import gzip
import argparse
import urllib.request
import concurrent.futures

from bs4 import BeautifulSoup
from bs4.element import NavigableString
from markdownify import MarkdownConverter

BASE = os.path.dirname(os.path.abspath(__file__))


def setup(series):
    """Point every output path at the series directory."""
    global HTML_DIR, OUT_DIR, IMG_DIR
    series = os.path.abspath(series)
    HTML_DIR = os.path.join(series, "html")
    OUT_DIR = os.path.join(series, "articles")
    IMG_DIR = os.path.join(series, "images")
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(IMG_DIR, exist_ok=True)
    return series

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

# ---------------------------------------------------------------- metadata
def meta(soup, name):
    m = soup.find("meta", attrs={"property": name}) or soup.find("meta", attrs={"name": name})
    return (m.get("content") or "").strip() if m else ""


def js_var(html, var):
    m = re.search(r"var\s+%s\s*=\s*['\"](.*?)['\"]" % re.escape(var), html)
    return m.group(1) if m else ""


def find_text(soup, sel):
    el = soup.select_one(sel)
    return el.get_text(" ", strip=True) if el else ""


def clean_text(soup):
    for tag in soup.find_all(["script", "style", "noscript"]):
        tag.decompose()
    return soup


# ---------------------------------------------------------------- images
IMG_ATTRS = ("data-src", "data-croporisrc", "data-original", "src")

BULLET_RE = re.compile(r"^[•·▪◦●○■□*+\-–—]\s+")
ORDER_RE = re.compile(r"^\d+\s*[.、)）]\s*")


def img_urls(tag):
    for a in IMG_ATTRS:
        v = (tag.get(a) or "").strip()
        if v.startswith("http"):
            return v
    return ""


def download(url, referer):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Referer": referer,
        "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
    })
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read(), r.headers.get("Content-Type", "")


def ext_for(content_type, url):
    ct = (content_type or "").lower()
    for k, v in (("jpeg", ".jpg"), ("jpg", ".jpg"), ("png", ".png"), ("gif", ".gif"),
                 ("webp", ".webp"), ("bmp", ".bmp"), ("svg", ".svg"), ("mp4", ".mp4")):
        if k in ct:
            return v
    m = re.search(r"wx_fmt=([a-zA-Z0-9]+)", url)
    if m:
        e = "." + m.group(1).lower()
        return {"jpeg": ".jpg", "svg+xml": ".svg"}.get(m.group(1).lower(), e)
    m = re.search(r"\.([a-zA-Z0-9]{2,4})(?:\?|$)", url)
    return "." + m.group(1).lower() if m else ".jpg"


def hi_res(url):
    """mmbiz.qpic.cn serves the original at /0 instead of the /640 preview."""
    return re.sub(r"/(640|0)\?", "/0?", url, count=1)


def fetch_image(url, referer, dest):
    """Try original resolution, fall back to the URL as-is."""
    for cand in (hi_res(url), url):
        try:
            data, ct = download(cand, referer)
        except Exception:
            continue
        if not data or len(data) < 512:
            continue
        if "text/html" in (ct or "").lower():
            continue
        with open(dest, "wb") as f:
            f.write(data)
        return True, len(data)
    return False, 0


# ---------------------------------------------------------------- convert
DROP_SELECTORS = [
    "script", "style", "noscript", "iframe", "svg", "mp-common-profile",
    "mp-style", "mp-common-videosnap", "mp-miniprogram", "mp-product-quote",
    "mp-common-product-desc", "mp-article-desc", ".js_uneditable",
]


def strip_bullets(soup):
    """WeChat hard-codes the list marker as text inside <li> ('• ' for <ul>,
    '1. ' for <ol>), which duplicates the marker markdownify emits."""
    for li in soup.find_all("li"):
        parent = li.parent
        if parent is not None and parent.name == "ol":
            rx = ORDER_RE
        elif parent is not None and parent.name == "ul":
            rx = BULLET_RE
        else:
            continue
        for node in li.descendants:
            if isinstance(node, NavigableString):
                s = str(node)
                if not s.strip():
                    continue
                lead = s.lstrip()
                m = rx.match(lead)
                if m:
                    node.replace_with(lead[m.end():])
                break
            if node.name in ("strong", "em", "span", "section", "p", "b"):
                continue
            break


def prepare(soup):
    for sel in DROP_SELECTORS:
        for el in soup.select(sel):
            el.decompose()
    # WeChat wraps every block in <section>/<span leaf>; unwrap the noise.
    for el in soup.select("span[leaf], span[textstyle]"):
        el.unwrap()
    strip_bullets(soup)
    for el in soup.find_all(["p", "section", "div", "h1", "h2", "h3", "h4",
                              "h5", "h6", "li", "table", "blockquote"]):
        for attr in ("style", "data-heading", "data-darkmode-color",
                     "data-darkmode-bgcolor", "data-style", "data-token",
                     "data-role", "data-embed", "data-sharer",
                     "data-croporisrc", "data-ratio", "data-w",
                     "data-backh", "data-backh-color", "data-backh-width",
                     "data-mpa-powered-by", "data-tools", "data-id"):
            if attr in el.attrs:
                del el.attrs[attr]


def convert(soup):
    md_opts = dict(
        heading_style="ATX",
        bullets="-",
        strip=["script", "style"],
        escape_underscores=False,
        escape_asterisks=False,
        escape_misc=False,
        newline_style="spaces",
    )
    text = MarkdownConverter(**md_opts).convert_soup(soup)
    # WeChat pads text with &nbsp;; normalise to ordinary spaces
    text = text.replace("\xa0", " ").replace("&nbsp;", " ")
    # protect markdown hard line breaks ("  \n") from the whitespace cleanup
    text = text.replace("  \n", "\x00BR\x00\n")
    # collapse runaway blank lines / trailing whitespace
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]{2,}(?=\S)", " ", text)
    text = text.replace("\x00BR\x00\n", "  \n")
    return text.strip()


# ---------------------------------------------------------------- main
def read_html(n):
    """Snapshots are stored gzipped; fall back to plain .html."""
    for cand in (f"art{n}.html.gz", f"art{n}.html"):
        path = os.path.join(HTML_DIR, cand)
        if not os.path.exists(path):
            continue
        if cand.endswith(".gz"):
            with gzip.open(path, "rt", encoding="utf-8", errors="replace") as f:
                return f.read()
        return open(path, encoding="utf-8", errors="replace").read()
    raise FileNotFoundError(f"no snapshot for art{n}")


def process(n):
    html = read_html(n)
    soup = BeautifulSoup(html, "html.parser")

    title = find_text(soup, "#activity-name") or meta(soup, "og:title")
    author = find_text(soup, "#js_name") or meta(soup, "og:article:author")
    pub = find_text(soup, "#publish_time") or js_var(html, "ct")
    if pub and pub.isdigit():
        pub = __import__("time").strftime("%Y-%m-%d", __import__("time").localtime(int(pub)))
    source_url = js_var(html, "msg_link")
    if not source_url:
        source_url = meta(soup, "og:url")
    account = meta(soup, "og:site_name") or find_text(soup, ".rich_media_meta_nickname")

    content = soup.select_one("#js_content")
    if content is None:
        return n, None, "no #js_content"

    # ---- images
    imgmap = {}
    for tag in content.find_all("img"):
        u = img_urls(tag)
        if not u:
            tag.decompose()
            continue
        for a in IMG_ATTRS:
            if a != "src":
                tag.attrs.pop(a, None)
        tag["src"] = u
        # WeChat width/height attrs confuse the converter
        for a in ("width", "height", "alt", "data-ratio", "data-w"):
            tag.attrs.pop(a, None)
        tag["alt"] = ""
        imgmap[u] = tag

    prepare(content)
    body = convert(content)

    return n, dict(title=title, author=author, pub=pub, url=source_url,
                    account=account, body=body, images=list(imgmap.keys())), None


def slugify(title, n):
    s = re.sub(r"[^\w一-鿿]+", "", title)
    s = re.sub(r"^读懂PalantirOntology", "", s)
    s = re.sub(r"[（）()]", "", s)
    s = s.replace("：", "_").replace(" ", "")
    return f"{n:02d}-{s[:40]}.md"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True, help="series directory, e.g. ../fde")
    args = ap.parse_args()
    series = setup(args.dir)
    urls = json.load(open(os.path.join(series, "_urls.json")))["urls"]
    results = {}
    errors = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(process, i + 1): i + 1 for i in range(len(urls))}
        for f in concurrent.futures.as_completed(futs):
            n, data, err = f.result()
            if err:
                errors.append((n, err))
            else:
                results[n] = data
    if errors:
        print("ERRORS:", errors, file=sys.stderr)

    # ---- download images, rewrite body to local paths
    jobs = []
    for n in sorted(results):
        r = results[n]
        for i, u in enumerate(r["images"], 1):
            jobs.append((n, i, u, r["url"]))

    done = {}
    def dl(job):
        n, i, u, ref = job
        ext = ext_for("", u)
        dest = os.path.join(IMG_DIR, f"art{n:02d}-{i:02d}{ext}")
        ok, size = fetch_image(u, ref, dest)
        if not ok:  # ext may have been guessed wrong -> retry as .jpg
            dest = os.path.join(IMG_DIR, f"art{n:02d}-{i:02d}.jpg")
            ok, size = fetch_image(u, ref, dest)
        return (n, i, u, os.path.basename(dest) if ok else None, size)

    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        for n, i, u, fname, size in ex.map(dl, jobs):
            done[(n, i)] = (fname, size)

    # ---- write markdown
    index = []
    for n in sorted(results):
        r = results[n]
        body = r["body"]
        for i, u in enumerate(r["images"], 1):
            fname = done.get((n, i), (None, 0))[0]
            if fname:
                body = body.replace(u, f"../images/{fname}")
        fm = [
            "---",
            f'title: "{r["title"]}"',
            f'author: "{r["author"]}"',
            f'account: "{r["account"]}"',
            f'published: "{r["pub"]}"',
            f'source: "{r["url"]}"',
            "---",
            "",
            f"# {r['title']}",
            "",
        ]
        path = os.path.join(OUT_DIR, slugify(r["title"], n))
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(fm) + body + "\n")
        r["file"] = path
        nimg = sum(1 for v in done.values() if v[0])
        index.append(dict(n=n, file=os.path.basename(path), title=r["title"],
                          author=r["author"], pub=r["pub"], url=r["url"],
                          chars=len(body), images=len(r["images"])))

    json.dump({"urls": urls, "index": index},
              open(os.path.join(series, "_index.json"), "w"), ensure_ascii=False, indent=1)
    for e in index:
        print(f"art{e['n']:02d} {e['chars']:6d}ch {e['images']:2d}img  {e['title'][:40]}  -> {e['file']}")
    ok = sum(1 for v in done.values() if v[0])
    print(f"\nimages: {ok}/{len(done)} downloaded, "
          f"{sum(v[1] for v in done.values())/1e6:.2f} MB")


if __name__ == "__main__":
    main()
