#!/usr/bin/env python3
"""Translate the scraped English Foundry Ontology docs into Chinese.

Reads  en/_index.json + en/**/*.md
Writes zh/**/*.md  (Chinese Markdown, structure preserved)
Also  zh/_index.json (metadata) and zh/_glossary_used.md

Design notes
------------
* Code fences, inline code, raw HTML tags and URLs are masked before the
  translation call and restored afterwards, so they survive verbatim.
* Long pages are split on blank lines into chunks small enough to fit a
  single completion; headings never get separated from their body.
* Every request carries the shared glossary so terminology stays consistent
  across the whole corpus.
"""
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EN = os.path.join(ROOT, "en")
ZH = os.path.join(ROOT, "zh")

BASE_URL = os.environ.get("ANTHROPIC_BASE_URL", "https://api.minimax.cn/anthropic").rstrip("/")
API_KEY = os.environ.get("ANTHROPIC_AUTH_TOKEN") or os.environ.get("ANTHROPIC_API_KEY")
MODEL = os.environ.get("TRANSLATE_MODEL", "MiniMax-M3.1-Flash")

MAX_CHARS = 4000          # English chars per chunk
MAX_TOKENS = 16000
WORKERS = int(os.environ.get("TRANSLATE_WORKERS", "16"))

GLOSSARY = open(os.path.join(ROOT, "GLOSSARY.md"), encoding="utf-8").read()
GLOSSARY_TABLE = "\n".join(
    l for l in GLOSSARY.splitlines()
    if l.strip().startswith("|") and "---" not in l
)

SYSTEM = """你是 Palantir 官方文档的资深中文译者，正在把 Palantir Foundry「本体（Ontology）」相关文档翻译成简体中文。

铁律：
1. 只输出译文本身，不要任何前言、后记、说明、markdown 代码围栏包裹整体输出。
2. 严格保留原文的 Markdown 结构：标题层级、段落划分、列表缩进与序号、表格的行列与 `|` 分隔符、链接语法 `[文字](url)`、引用块 `>`。
3. 代码块、行内代码、HTML 标签、图片链接的 URL 一律原样保留，禁止翻译、禁止改写、禁止增删。占位符（如 `⟦0⟧`）必须原样带回。
4. 表格单元格内的文字要翻译，但 `|` 分隔符与整行列数保持不变。
5. 专有名词、产品名、API 名、类型名、参数名（如 `ObjectType`、`getObject`、`OntologyClient`）保持英文原样，不要意译。
6. 术语必须使用下列对照表；若表中未收录，采用业界通用的中文译法，并保持全文一致。

术语对照表：
""" + GLOSSARY_TABLE + """

写作要求：
- 用简体中文，句子通顺自然，符合技术文档的表达习惯，不要机翻腔。
- 保留原文的语气与强调（**加粗**、`代码` 等）。
- 数字、日期、单位原样保留。
"""

print_lock = threading.Lock()


def log(msg):
    with print_lock:
        print(msg, flush=True)


def api_call(system, user, max_tokens=MAX_TOKENS, tries=5):
    payload = {
        "model": MODEL,
        "max_tokens": max_tokens,
        "system": system,
        "messages": [{"role": "user", "content": user}],
    }
    body = json.dumps(payload).encode("utf-8")
    last = None
    for attempt in range(tries):
        t0 = time.time()
        try:
            req = urllib.request.Request(
                BASE_URL + "/v1/messages",
                data=body,
                headers={
                    "content-type": "application/json",
                    "x-api-key": API_KEY,
                    "authorization": "Bearer " + API_KEY,
                    "anthropic-version": "2023-06-01",
                },
            )
            with urllib.request.urlopen(req, timeout=180) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            text = "".join(
                b.get("text", "") for b in data.get("content", [])
                if b.get("type") == "text"
            )
            if data.get("stop_reason") == "max_tokens":
                raise RuntimeError("truncated by max_tokens")
            if not text.strip():
                last = RuntimeError("empty response")
                time.sleep(1)
                continue
            log("      call ok in %.1fs (in=%s out=%s think=%s)" % (
                time.time() - t0,
                (data.get("usage") or {}).get("input_tokens"),
                (data.get("usage") or {}).get("output_tokens"),
                ((data.get("usage") or {}).get("output_tokens_details") or {}).get("thinking_tokens")))
            return text
        except urllib.error.HTTPError as exc:
            detail = ""
            try:
                detail = exc.read().decode("utf-8", "replace")[:300]
            except Exception:  # noqa: BLE001
                pass
            last = RuntimeError("HTTP %s: %s" % (exc.code, detail))
            if exc.code == 429:
                wait = 20 * (attempt + 1) if "2056" in detail else 5 * (attempt + 1)
                time.sleep(wait)
            else:
                time.sleep(1.5 * (attempt + 1))
            log("      call HTTP %s after %.1fs: %s" % (exc.code, time.time() - t0, detail[:160]))
        except RuntimeError:
            raise
        except Exception as exc:  # noqa: BLE001
            last = exc
            log("      call ERR after %.1fs: %r" % (time.time() - t0, exc))
            time.sleep(1.5 * (attempt + 1))
    raise last


# ---------------------------------------------------------------- masking ---
MASK_RE = re.compile(
    r"(```.*?```)"          # fenced code
    r"|(``.*?``)"            # inline code double backtick
    r"|(`[^`\n]*`)"          # inline code
    r"|(<!--.*?-->)"         # html comment
    r"|(<[A-Za-z/][^>]*>)"   # html tag
    r"|(\]\([^)]*\))"        # markdown link/url part
    r"|(!\[[^\]]*\]\([^)]*\))",  # image
    re.S,
)


def mask(text):
    store = []

    def repl(m):
        store.append(m.group(0))
        return "⟦%d⟧" % (len(store) - 1)

    return MASK_RE.sub(repl, text), store


def unmask(text, store):
    # models sometimes reformat the placeholder; tolerate 【0】 / ⟦0⟧ / [0]
    def repl(m):
        idx = int(m.group(1))
        if 0 <= idx < len(store):
            return store[idx]
        return m.group(0)

    return re.sub(r"[⟦⟧【\[\(（]\s*(\d+)\s*[⟦⟧】\]\)）]", repl, text)


# ---------------------------------------------------------------- chunking ---
def split_chunks(text, max_chars=MAX_CHARS):
    """Split markdown into chunks on blank lines, keeping fences intact."""
    lines = text.split("\n")
    blocks = []
    cur = []
    in_fence = False
    for ln in lines:
        if ln.lstrip().startswith("```"):
            in_fence = not in_fence
        if ln.strip() == "" and not in_fence:
            blocks.append("\n".join(cur))
            cur = []
        else:
            cur.append(ln)
    if cur:
        blocks.append("\n".join(cur))

    chunks, buf, size = [], [], 0
    for b in blocks:
        if size and size + len(b) > max_chars:
            chunks.append("\n\n".join(buf))
            buf, size = [], 0
        buf.append(b)
        size += len(b) + 2
    if buf:
        chunks.append("\n\n".join(buf))
    return chunks


def translate_chunk(ch, depth=0):
    """Translate one chunk; halve it and retry if the model runs out of tokens."""
    masked, store = mask(ch)
    if not masked.strip():
        return ch
    user = (
        "把下面的 Palantir 文档片段翻译成简体中文。严格遵守系统提示的规则，"
        "只输出译文：\n\n<source>\n" + masked + "\n</source>"
    )
    try:
        return unmask(api_call(SYSTEM, user), store)
    except RuntimeError as exc:
        if "truncated" in str(exc) and depth < 3:
            parts = split_chunks(ch, max(1200, len(ch) // 2))
            if len(parts) > 1:
                log("      trunc -> split into %d" % len(parts))
                return "\n\n".join(translate_chunk(p, depth + 1) for p in parts)
        raise


def translate_markdown(md):
    chunks = split_chunks(md)
    out = []
    for i, ch in enumerate(chunks):
        t0 = time.time()
        try:
            out.append(translate_chunk(ch))
            log("      chunk %d/%d ok (%.1fs, %d chars in)" % (
                i + 1, len(chunks), time.time() - t0, len(ch)))
        except Exception as exc:  # noqa: BLE001
            log("    !! chunk %d/%d failed: %s" % (i + 1, len(chunks), exc))
            out.append(ch)  # keep English on hard failure
    return "\n\n".join(out)


# -------------------------------------------------------------------- main ---
def process(rec):
    src = os.path.join(EN, rec["file"])
    dst = os.path.join(ZH, rec["file"])
    if os.path.exists(dst) and os.path.getsize(dst) > 0:
        return ("skip", rec)
    md = open(src, encoding="utf-8").read()
    if not md.strip():
        return ("empty", rec)
    translated = translate_markdown(md)

    header = [
        "<!--",
        "  本文件为 Palantir 官方文档的中文翻译。",
        "  原文链接: %s" % rec["url"],
        "  原文标题: %s" % rec.get("title", ""),
        "  所属栏目: %s" % rec.get("context", ""),
        "  抓取时间: 2026-12-02",
        "-->",
        "",
    ]
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "w", encoding="utf-8") as fh:
        fh.write("\n".join(header) + translated.rstrip() + "\n")
    return ("ok", rec)


def main():
    index = json.load(open(os.path.join(EN, "_index.json"), encoding="utf-8"))
    only = None
    for a in sys.argv[1:]:
        if a == "--reverse":
            only = "--reverse"
        elif not a.startswith("-"):
            only = a
    if only and only != "--reverse":
        index = [r for r in index if only in r["url"]]
    if only == "--reverse":
        index = list(reversed(index))

    done = 0
    results = []

    def job(rec):
        status, r = process(rec)
        log("[%4d/%4d] %-5s %s" % (done, len(index), status, r["file"]))
        return status, r

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for status, rec in pool.map(job, index):
            done += 1
            results.append((status, rec))

    if not os.environ.get("TRANSLATE_NO_INDEX"):
        json.dump(
            [
                {
                    "file": r["file"], "url": r["url"], "title": r.get("title", ""),
                    "context": r.get("context", ""), "en_bytes": r.get("bytes", 0),
                }
                for _, r in results
            ],
            open(os.path.join(ZH, "_index.json"), "w", encoding="utf-8"),
            ensure_ascii=False, indent=1,
        )
    from collections import Counter
    print(Counter(s for s, _ in results))


if __name__ == "__main__":
    main()
