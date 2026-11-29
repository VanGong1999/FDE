#!/usr/bin/env python3
"""Publish a scraped series into the docs/ tree as first-class docsify pages.

    python3 publish_docs.py --series ../fde --target ../../docs/12-读懂FDE系列 \
        --index-title "12 读懂 FDE 系列" --prefix "读懂 FDE 系列"

Transformations:
  - YAML frontmatter is removed (docsify has no front-matter plugin) and
    re-rendered as a one-line attribution block under the H1
  - image references `../images/x` become `./images/x` and the images move
    into `<target>/images/`
  - a section README.md index is generated
"""
import os
import re
import json
import shutil
import argparse

FM_RE = re.compile(r"^---\n(.*?)\n---\n", re.S)


def parse_fm(text):
    m = FM_RE.match(text)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm, text[m.end():]


def slugify(title, n, prefix):
    """`读懂 FDE（一）：模型越强，为什么企业越需要 FDE 下场？`
    -> `02-模型越强为什么企业越需要FDE下场.md`"""
    s = re.sub(r"[（）()：:，,。.、？?！!—\-　\s\"'“”‘’《》]+", "", title)
    for p in (prefix, "读懂FDE系列", "读懂FDE", "读懂PalantirOntology"):
        if p and s.startswith(p):
            s = s[len(p):]
            break
    # drop the leading episode number: 一 二 三 … 十一 十二 完结篇
    s = re.sub(r"^(开篇|完结篇|番外篇|十[一二三四五六七八九]?|[一二三四五六七八九])", "", s)
    s = re.sub(r"[^0-9A-Za-z一-鿿]+", "", s)
    return f"{n:02d}-{s[:40]}.md"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--series", required=True, help="scraped series dir, e.g. ../fde")
    ap.add_argument("--target", required=True, help="docs subdirectory to write")
    ap.add_argument("--index-title", required=True, help="section title for README.md")
    ap.add_argument("--prefix", default="", help="series prefix stripped from filenames")
    ap.add_argument("--note", default="", help="attribution line shown under each H1")
    args = ap.parse_args()

    series = os.path.abspath(args.series)
    target = os.path.abspath(args.target)
    os.makedirs(target, exist_ok=True)
    os.makedirs(os.path.join(target, "images"), exist_ok=True)

    idx = json.load(open(os.path.join(series, "_index.json")))["index"]
    rows = []

    for e in idx:
        src = os.path.join(series, "articles-polished", e["file"])
        if not os.path.exists(src):
            src = os.path.join(series, "articles", e["file"])
        raw = open(src, encoding="utf-8").read()
        fm, body = parse_fm(raw)

        title = fm.get("title") or e["title"]
        author = fm.get("author") or e["author"]
        published = fm.get("published") or e["pub"]
        source = fm.get("source") or e["url"]

        body = body.replace("../images/", "./images/")
        body = body.lstrip("\n")

        # attribution line right under the H1
        meta_line = f"> 作者：{author} · {published} 发布 · [微信公众号原文]({source})"
        if args.note:
            meta_line += f"  \n> {args.note}"
        m = re.match(r"\n*#\s+.*?\n", body)
        if m:
            body = body[: m.end()] + "\n" + meta_line + "\n" + body[m.end():]
        else:
            body = f"# {title}\n\n{meta_line}\n\n" + body

        fname = slugify(title, e["n"], args.prefix)
        with open(os.path.join(target, fname), "w", encoding="utf-8") as f:
            f.write(body.rstrip() + "\n")
        rows.append(dict(n=e["n"], file=fname, title=title, author=author,
                         published=published, url=source, chars=e["chars"],
                         images=e["images"]))

    # images
    img_src = os.path.join(series, "images")
    if os.path.isdir(img_src):
        for name in os.listdir(img_src):
            shutil.copy2(os.path.join(img_src, name),
                         os.path.join(target, "images", name))

    # section index
    lines = [
        f"# {args.index_title}",
        "",
        f"微信公众号「{rows[0]['author']}」系列，共 {len(rows)} 篇。正文与配图已离线保存，"
        "逐篇对照原文做过字符级校验。",
        "",
        "> 每篇文末附「摘要」与「要点」两节，方便快速回顾；正文保留原文措辞。",
        "",
        "| # | 文章 | 发布日期 | 字数 | 图片 | 原文 |",
        "|---|------|----------|------|------|------|",
    ]
    for r in rows:
        lines.append(f"| {r['n']:02d} | [{r['title']}](./{r['file']}) | {r['published']} | "
                     f"{r['chars']} | {r['images']} | [链接]({r['url']}) |")
    lines += ["", "## 版权与来源", "",
              f"原文作者：{rows[0]['author']}（微信公众号「AI打工人小伊」）。"
              "本目录为原文离线存档，版权归原作者所有；引用请注明出处并链接原文。", ""]
    with open(os.path.join(target, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    # machine-readable index stays in the series workspace, not in docs/
    json.dump(rows, open(os.path.join(series, "_published.json"), "w"),
              ensure_ascii=False, indent=1)
    print(f"published {len(rows)} articles -> {target}")
    for r in rows:
        print(f"  {r['file']}")


if __name__ == "__main__":
    main()
