#!/usr/bin/env python3
"""Rebuild every image reference from the pristine original Markdown.

`en/_index.json` still holds the untouched `markdown` for each page, so it is
used as ground truth. For every image it yields

    remote path  ->  local path under images/

and the final Markdown reference is rewritten (in both `en/` and `zh/`) to a
path relative to the page. Any file that is still missing gets downloaded.
"""
import json
import os
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMAGES = os.path.join(ROOT, "images")
ORIGIN = "https://www.palantir.com"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                    "AppleWebKit/537.36 Chrome/120.0 Safari/537.36"}
EXT_RE = re.compile(r"\.(png|jpe?g|gif|svg|webp)$", re.I)

MD_IMG = re.compile(r"(!\[[^\]]*\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))")
HTML_IMG = re.compile(r"(<img\b[^>]*?\bsrc=[\"'])([^\"']+)([\"'])", re.I)


def refs_in(text):
    out = []
    for m in MD_IMG.finditer(text):
        out.append(m.group(2))
    for m in HTML_IMG.finditer(text):
        out.append(m.group(2))
    return out


def plan_ref(ref, ctx):
    """-> (remote_path, local_relative_path) or None"""
    ref = ref.split("?")[0].split("#")[0]
    if ref.startswith(("http://", "https://", "data:")):
        return None
    name = os.path.basename(ref)
    if not EXT_RE.search(name):
        return None
    if ref.startswith("/docs/resources/"):
        local = ref[len("/docs/resources/"):]
    elif ref.startswith("./media/") or ref.startswith("media/"):
        local = "foundry/%s/%s" % (ctx, name)
    elif ref.startswith("./"):
        local = "foundry/%s/%s" % (ctx, name)
    else:
        local = "foundry/%s/%s" % (ctx, name)
    return ("/docs/resources/" + local, local)


def fetch(item):
    remote, local = item
    dest = os.path.join(IMAGES, local)
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        with open(dest, "rb") as fh:
            head = fh.read(6)
        if (head[:4] in (b"\x89PNG", b"\xff\xd8\xff\xe0", b"GIF8", b"RIFF")
                or head[:5].lower().startswith(b"<?xml")
                or head[:4].lower().startswith(b"<svg")):
            return ("cached", dest)
    try:
        req = urllib.request.Request(ORIGIN + remote, headers=UA)
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = resp.read()
        head = data[:6]
        if not (head[:4] in (b"\x89PNG", b"\xff\xd8\xff\xe0", b"GIF8", b"RIFF")
                or head[:5].lower().startswith(b"<?xml")
                or head[:4].lower().startswith(b"<svg")):
            return ("bad", remote)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as fh:
            fh.write(data)
        return ("ok", dest)
    except Exception as exc:  # noqa: BLE001
        return ("err", "%s -> %r" % (remote, exc))


def main():
    index = json.load(open(os.path.join(ROOT, "en", "_index.json"), encoding="utf-8"))

    # ---- 1. ground truth: original ref -> local path, per page -----------
    page_maps = {}       # en-relative file -> {basename: local_rel}
    to_fetch = {}
    for rec in index:
        ctx = rec["context"]
        mapping = {}
        for ref in refs_in(rec["markdown"]):
            plan = plan_ref(ref, ctx)
            if not plan:
                continue
            remote, local = plan
            name = os.path.basename(local)
            mapping[name] = local
            mapping[ctx + name] = local          # tolerate the earlier glue bug
            to_fetch.setdefault((remote, local), None)
        page_maps[rec["file"]] = mapping

    print("pages: %d, distinct images: %d" % (len(page_maps), len(to_fetch)))

    # ---- 2. download -----------------------------------------------------
    stats = {}
    with ThreadPoolExecutor(max_workers=10) as pool:
        for status, info in pool.map(fetch, list(to_fetch)):
            stats[status] = stats.get(status, 0) + 1
            if status in ("bad", "err"):
                print("  %-3s %s" % (status, info))
    print("download:", stats)

    # ---- 3. rewrite en/ and zh/ -----------------------------------------
    fixed = missing = 0
    for sub in ("en", "zh"):
        for dp, _, fns in os.walk(os.path.join(ROOT, sub)):
            for fn in fns:
                if not fn.endswith(".md"):
                    continue
                p = os.path.join(dp, fn)
                rel_file = os.path.relpath(p, ROOT)
                key = rel_file[len(sub) + 1:]
                mapping = page_maps.get(key, {})
                if not mapping:
                    continue
                text = open(p, encoding="utf-8").read()
                page_dir = os.path.dirname(rel_file)

                def local_for(u):
                    name = os.path.basename(u.split("?")[0].split("#")[0])
                    if not EXT_RE.search(name):
                        return None
                    local = mapping.get(name)
                    if local is None:
                        for k, v in mapping.items():
                            if name.endswith(k):
                                local = v
                                break
                    if local is None:
                        return None
                    prefix = os.path.relpath(
                        os.path.join(IMAGES, os.path.dirname(local)), page_dir
                    ).replace(os.sep, "/")
                    return "%s/%s" % (prefix, os.path.basename(local))

                def md(m):
                    u = m.group(2)
                    new = local_for(u)
                    return m.group(1) + new + m.group(3) if new else m.group(0)

                def html(m):
                    u = m.group(2)
                    new = local_for(u)
                    return m.group(1) + new + m.group(3) if new else m.group(0)

                new_text = MD_IMG.sub(md, HTML_IMG.sub(html, text))
                if new_text != text:
                    open(p, "w", encoding="utf-8").write(new_text)
                    fixed += 1
    print("rewrote %d files" % fixed)

    # ---- 4. verify --------------------------------------------------------
    miss = {}
    for sub in ("en", "zh"):
        for dp, _, fns in os.walk(os.path.join(ROOT, sub)):
            for fn in fns:
                if not fn.endswith(".md"):
                    continue
                p = os.path.join(dp, fn)
                for u in refs_in(open(p, encoding="utf-8").read()):
                    if u.startswith(("http://", "https://", "data:")):
                        continue
                    tgt = os.path.normpath(os.path.join(os.path.dirname(p), u))
                    if not os.path.exists(tgt):
                        miss.setdefault(u, []).append(os.path.relpath(p, ROOT))
    print("still missing: %d distinct" % len(miss))
    for u, files in sorted(miss.items(), key=lambda kv: -len(kv[1]))[:10]:
        print("   %s  (%d files, e.g. %s)" % (u, len(files), files[0]))


if __name__ == "__main__":
    main()
