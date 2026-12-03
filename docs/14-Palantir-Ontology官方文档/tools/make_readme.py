#!/usr/bin/env python3
"""Generate README.md (navigation index) for the translated Palantir Ontology docs."""
import json
import os
import re
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
idx = json.load(open(os.path.join(ROOT, "zh", "_index.json"), encoding="utf-8"))

SECTION_TITLES = OrderedDict([
    ("ai-fde", "AI FDE（AI 前置部署工程师）/ AI Forward Deployed Engineer"),
    ("ontology", "本体论总览 / Ontology building"),
    ("ontologies", "多本体管理 / Ontologies"),
    ("ontology-manager", "本体管理器 / Ontology Manager"),
    ("object-link-types", "对象类型与链接类型 / Object & Link Types"),
    ("action-types", "操作类型 / Action Types"),
    ("interfaces", "接口 / Interfaces"),
    ("functions", "函数 / Functions"),
    ("machinery", "机制 / Machinery"),
    ("object-views", "对象视图 / Object Views"),
    ("object-explorer", "对象浏览器 / Object Explorer"),
    ("object-monitors", "对象监控 / Object Monitors"),
    ("object-permissioning", "对象权限 / Object Permissioning"),
    ("object-indexing", "对象索引 / Object Indexing"),
    ("object-edits", "对象编辑 / Object Edits"),
    ("object-backend", "对象后端 / Object Backend"),
    ("object-databases", "对象数据库 / Object Databases"),
    ("dynamic-scheduling", "动态调度 / Dynamic Scheduling"),
    ("foundry-rules", "Foundry 规则与自动化 / Foundry Rules"),
    ("map", "地图与地理空间 / Map & Geospatial"),
    ("vertex", "顶点 / Vertex"),
    ("vulcan", "Vulcan"),
    ("announcements", "发布说明 / Announcements"),
])

# Chinese section titles harvested from the first heading of each page
zh_titles = {}
for r in idx:
    p = os.path.join(ROOT, "zh", r["file"])
    if not os.path.exists(p):
        continue
    head = ""
    with open(p, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("# "):
                head = line[2:].strip()
                break
    if head:
        zh_titles.setdefault(r["file"], head)


def clean_title(t):
    t = re.sub(r"^Documentation\s*\|\s*", "", t or "")
    t = re.sub(r"\s*>\s*.*$", "", t)
    return t.strip()


by_ctx = OrderedDict()
for r in idx:
    by_ctx.setdefault(r["context"], []).append(r)

lines = []
lines.append("# Palantir Foundry 本体论文档（中文版）\n")
lines.append(
    "本目录是 [Palantir Foundry 官方文档](https://www.palantir.com/docs/foundry/ontology/overview/) "
    "中与**本体（Ontology）**和 **AI FDE（AI 前置部署工程师）**相关的 **%d 个页面**的中文翻译，"
    "覆盖「Ontology building（本体构建）」一级栏目下的全部子栏目。\n" % len(idx)
)
nimg = sum(len(f) for _, _, f in os.walk(os.path.join(ROOT, "images")))
lines.append("## 目录结构\n")
lines.append(
    "| 路径 | 说明 |\n|---|---|\n"
    "| `zh/<栏目>/` | 中文译文，按官方栏目分目录，文件名与官方 URL 结构一一对应 |\n"
    "| `en/<栏目>/` | 抓取到的英文原文 Markdown，用于逐段核对 |\n"
    "| `images/` | 从官网下载的全部配图（%d 张），译文中的图片链接已指向本地 |\n"
    "| `GLOSSARY.md` | 术语对照表，译文统一按此表用词 |\n"
    "| `Palantir-Foundry-Ontology-中文全集.md` | 全部页面合并成一个文件，便于全文检索 |\n"
    "| `tools/` | 抓取、翻译、图片下载与校验脚本，可复现整个流程 |\n" % nimg
)
lines.append("## 翻译说明\n")
lines.append(
    "- 由 `MiniMax-M3.1-Flash` / `MiniMax-M2.7-highspeed`（Anthropic 兼容 API）批量翻译，"
    "逐页保留原文的标题层级、列表、表格列数、代码块与链接结构\n"
    "- 代码块、行内代码、API 名、类型名、参数名（如 `ObjectType`、`OntologyClient`）保留英文原样\n"
    "- 每篇译文开头有一行 HTML 注释，记录原文链接、原文标题与所属栏目\n"
    "- 术语以 `GLOSSARY.md` 为准，全文统一\n"
    "- 官方文档另有官方中文版（`palantir.com/docs/zh/foundry/...`），"
    "本译文为独立翻译，措辞可能与官方版本略有差异\n"
)
lines.append("## 栏目导航\n")

total = 0
for ctx, recs in by_ctx.items():
    title = SECTION_TITLES.get(ctx, ctx)
    lines.append("### %s（%d 页）\n" % (title, len(recs)))
    lines.append("| # | 页面 | 英文原文 |")
    lines.append("|---|---|---|")
    for i, r in enumerate(sorted(recs, key=lambda x: x["url"]), 1):
        zh = zh_titles.get(r["file"], "")
        en = clean_title(r["title"])
        lines.append("| %d | [%s](zh/%s) | [EN](%s) |" % (i, zh, r["file"], r["url"]))
        total += 1
    lines.append("")

lines.append("---\n")
lines.append("**合计 %d 页。**\n" % total)
lines.append(
    "抓取与翻译时间：2026-12-02。原文版权归 Palantir 所有，"
    "本目录仅作学习与内部参考用途。\n"
)

with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))

print("README.md written, %d pages" % total)
