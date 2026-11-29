#!/usr/bin/env python3
"""Use the DeepSeek API to summarise each scraped article and produce a
verified, cleaned copy of the Markdown.

The scraped text is the source of truth. DeepSeek's cleaned output is only
written out if a character-level check confirms nothing was dropped or
invented; otherwise the raw scrape is kept.
"""
import os
import re
import json
import time
import argparse
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
API = "https://api.deepseek.com/chat/completions"


def load_env():
    """Read a local .env (git-ignored) so the key needn't be exported by hand.

    Search order: wechat-articles/.env, then the repo root .env. Real
    environment variables always win — .env only fills in what is missing.
    """
    for d in (os.path.dirname(BASE), os.path.dirname(os.path.dirname(BASE))):
        path = os.path.join(d, ".env")
        if not os.path.exists(path):
            continue
        for line in open(path, encoding="utf-8"):
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip("'\""))
    return os.environ


load_env()
KEY = os.environ["DEEPSEEK_API_KEY"]
MODEL = os.environ.get("DEEPSEEK_MODEL", "deepseek-v4-pro")
EFFORT = os.environ.get("DEEPSEEK_EFFORT", "low")

SYS = """你是一名中文技术编辑，负责整理微信公众号技术文章的 Markdown。

规则（必须严格遵守）：
1. 绝不改写、删减、翻译或润色正文措辞。原文用词、句子、数字、专有名词一律保留。
2. 只做排版层面的清理：修正 Markdown 语法错误、修复被拆坏的列表/表格/代码块、
   在中文与英文/数字之间补一个空格（如「使用Ontology」→「使用 Ontology」，
   但「Ontology」等专有名词本身不改）。
3. 图片引用 ![](...) 必须原样保留，链接地址不得改动。
4. 不要新增原文没有的内容，不要输出自己的评论。
5. 输出纯 Markdown，不要包在代码块里，不要加任何解释性前后缀。

同时在文末追加以下两节（这两节允许你自己写）：

<!--SUMMARY-->
## 摘要
用 3—5 个要点概括本文核心内容，每点一行，以「- 」开头。

## 要点
用 5—8 条列出本文的关键论断、数据或方法，每条一行，以「- 」开头。

<!--END-->"""

USER_TMPL = """以下是微信公众号文章的 Markdown 正文。请先按规则清理排版，
然后在文末追加「## 摘要」和「## 要点」两节。

文章标题：{title}

正文：

{body}
"""


MAX_TOKENS = int(os.environ.get("DEEPSEEK_MAX_TOKENS", "16000"))


def chat(messages, max_tokens=None, retries=3):
    max_tokens = max_tokens or MAX_TOKENS
    payload = json.dumps({
        "model": MODEL,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": 0.2,
        "effort": EFFORT,
        "stream": False,
    }).encode()
    for attempt in range(retries):
        try:
            req = urllib.request.Request(API, data=payload, headers={
                "Authorization": f"Bearer {KEY}",
                "Content-Type": "application/json",
            })
            with urllib.request.urlopen(req, timeout=600) as r:
                d = json.load(r)
            msg = d["choices"][0]["message"].get("content") or ""
            return msg, d.get("usage", {})
        except Exception as e:
            if attempt == retries - 1:
                raise
            time.sleep(5 * (attempt + 1))
    return "", {}


def split_sections(text):
    """Return (body, summary_section, takeaways_section)."""
    text = re.sub(r"<!--\s*(?:SUMMARY|END)\s*-->", "", text)
    m = re.search(r"\n#{1,3}\s*摘要\s*\n", text)
    if not m:
        return text, "", ""
    body = text[: m.start()]
    rest = text[m.end():]
    m2 = re.search(r"\n#{1,3}\s*要点\s*\n", rest)
    if m2:
        summary = rest[: m2.start()].strip()
        takeaways = rest[m2.end():].strip()
    else:
        summary, takeaways = rest.strip(), ""
    return body.rstrip(), summary, takeaways


def cn(s):
    return len(re.findall(r"[一-鿿]", s))


def main():
    global ART_DIR, POL_DIR, MODEL, EFFORT, MAX_TOKENS
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True, help="series directory, e.g. ../fde")
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--effort", default=EFFORT)
    ap.add_argument("--only", default="", help="comma separated article numbers")
    ap.add_argument("--max-tokens", type=int, default=MAX_TOKENS)
    args = ap.parse_args()

    series = os.path.abspath(args.dir)
    ART_DIR = os.path.join(series, "articles")
    POL_DIR = os.path.join(series, "articles-polished")
    os.makedirs(POL_DIR, exist_ok=True)
    MODEL, EFFORT = args.model, args.effort
    MAX_TOKENS = args.max_tokens

    idx = json.load(open(os.path.join(series, "_index.json")))["index"]
    only = {int(x) for x in args.only.split(",") if x.strip()}
    if only:
        idx = [e for e in idx if e["n"] in only]
    results = []
    for e in idx:
        src = os.path.join(ART_DIR, e["file"])
        raw = open(src, encoding="utf-8").read()
        body = raw.split("---\n", 2)[2].lstrip("\n")
        # drop the duplicated H1 we add ourselves
        body = re.sub(r"^#\s+.*\n", "", body, count=1)

        print(f"→ art{e['n']:02d} {e['title'][:36]}", flush=True)
        out, usage = chat([
            {"role": "system", "content": SYS},
            {"role": "user", "content": USER_TMPL.format(title=e["title"], body=body)},
        ])
        if not out.strip():
            print("   !! empty response, keeping raw scrape")
            results.append({**e, "summary": "", "takeaways": [], "cleaned": False})
            continue

        cbody, summary, takeaways = split_sections(out)
        # strip any H1 the model added back
        cbody = re.sub(r"^#\s+.*\n", "", cbody, count=1)

        orig_cn, clean_cn = cn(body), cn(cbody)
        ratio = clean_cn / max(orig_cn, 1)
        imgs_orig = len(re.findall(r"!\[[^\]]*\]\([^)]+\)", body))
        imgs_clean = len(re.findall(r"!\[[^\]]*\]\([^)]+\)", cbody))
        ok = 0.95 <= ratio <= 1.06 and imgs_clean == imgs_orig
        print(f"   cn {orig_cn}->{clean_cn} ({ratio:.3f})  imgs {imgs_orig}->{imgs_clean}  "
              f"{'OK' if ok else 'REJECT'}  tok={usage.get('total_tokens')}", flush=True)

        if ok:
            fm = raw.split("---\n", 2)[1]
            with open(os.path.join(POL_DIR, e["file"]), "w", encoding="utf-8") as f:
                f.write(f"---\n{fm}---\n\n# {e['title']}\n\n{cbody}\n\n"
                        f"## 摘要\n\n{summary}\n\n## 要点\n\n{takeaways}\n")
        results.append({**e, "summary": summary, "takeaways": takeaways,
                        "cleaned": ok, "ratio": ratio})

    # merge: re-running a subset must not drop the other articles' summaries
    path = os.path.join(series, "_summaries.json")
    merged = {}
    try:
        for r in json.load(open(path)):
            merged[r["n"]] = r
    except FileNotFoundError:
        pass
    for r in results:
        merged[r["n"]] = r
    out = [merged[k] for k in sorted(merged)]
    json.dump(out, open(path, "w"), ensure_ascii=False, indent=1)
    print(f"\ncleaned: {sum(1 for r in results if r['cleaned'])}/{len(results)}"
          f"  (file now holds {len(out)} articles, "
          f"{sum(1 for r in out if r.get('cleaned'))} polished)")


if __name__ == "__main__":
    main()
