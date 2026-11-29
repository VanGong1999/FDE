#!/usr/bin/env python3
"""Build SUMMARY.md — a master index over the scraped WeChat articles."""
import os
import json
import argparse

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True, help="series directory, e.g. ../fde")
    ap.add_argument("--title", default="抓取索引")
    ap.add_argument("--source", default="微信公众号")
    args = ap.parse_args()
    series = os.path.abspath(args.dir)

    idx = json.load(open(os.path.join(series, "_index.json")))["index"]
    try:
        summ = {s["n"]: s for s in json.load(open(os.path.join(series, "_summaries.json")))}
    except FileNotFoundError:
        summ = {}

    lines = [
        f"# {args.title} — 抓取索引",
        "",
        f"来源：{args.source}，共 {len(idx)} 篇，正文与配图均已离线保存。",
        "",
        "- `articles/` — 抓取到的原始 Markdown（正文 + 本地图片引用）",
        "- `articles-polished/` — DeepSeek 整理版（排版规范化 + 摘要与要点）",
        "- `images/` — 全部配图（已按原始分辨率下载）",
        "- `html/` — 原始 HTML 快照",
        "",
        "## 目录",
        "",
        "| # | 标题 | 作者 | 发布日期 | 字数 | 图片 | 原文 |",
        "|---|------|------|----------|------|------|------|",
    ]
    for e in idx:
        lines.append(
            f"| {e['n']} | [{e['title']}](articles/{e['file']}) | {e['author']} | "
            f"{e['pub']} | {e['chars']} | {e['images']} | [链接]({e['url']}) |"
        )

    if summ:
        lines += ["", "---", "", "## 每篇摘要", ""]
        for e in idx:
            s = summ.get(e["n"])
            if not s:
                continue
            lines += [f"### {e['n']}. {e['title']}", ""]
            if s.get("summary"):
                lines += [s["summary"], ""]
            if s.get("takeaways"):
                lines += ["**要点**", "", s["takeaways"], ""]
            lines.append("")

    with open(os.path.join(series, "SUMMARY.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("wrote SUMMARY.md")


if __name__ == "__main__":
    main()
