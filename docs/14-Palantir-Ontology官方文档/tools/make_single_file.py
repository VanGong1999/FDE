#!/usr/bin/env python3
"""Concatenate every translated page into one browsable Markdown file."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
index = json.load(open(os.path.join(ROOT, "zh", "_index.json"), encoding="utf-8"))
index.sort(key=lambda r: (r["context"], r["file"]))

out = ["# Palantir Foundry 本体论文档 · 中文全集\n"]
out.append("> 由 %d 个页面合并而成，对应官方文档 "
           "[Ontology building](https://www.palantir.com/docs/foundry/ontology/overview/) 一级栏目。\n"
           % len(index))

for rec in index:
    p = os.path.join(ROOT, "zh", rec["file"])
    if not os.path.exists(p):
        continue
    body = open(p, encoding="utf-8").read()
    # strip the per-file HTML comment header, keep the title
    if body.startswith("<!--"):
        end = body.find("-->")
        body = body[end + 3:].lstrip("\n")
    out.append("\n---\n")
    out.append("## 📄 %s\n" % rec["title"].replace("Documentation | ", "")
               .split(">")[-1].strip())
    out.append("*原文：%s*\n" % rec["url"])
    out.append(body.rstrip() + "\n")

dest = os.path.join(ROOT, "Palantir-Foundry-Ontology-中文全集.md")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write("\n".join(out))
print("%s  (%.1f MB)" % (dest, os.path.getsize(dest) / 1e6))
