# 公众号抓取工具 — 把微信公众号文章转成 docs/ 里的离线文档

抓取微信公众号文章，转换为 Markdown、下载配图，再用 DeepSeek 做排版规范化并生成
「摘要 / 要点」，最后发布成 `docs/` 下的正式文档。

**成品不在这里**，而在仓库的 `docs/12-读懂FDE系列/` 与 `docs/13-读懂Ontology系列/`。
本目录只保留工具本身（`scripts/`）与这份说明。

## 流水线

```
plan.md ──fetch.py──▶ html/*.html.gz ──extract.py──▶ articles/*.md + images/
                                                        │
                                     deepseek_pass.py ◀──┘   （排版 + 摘要，带校验）
                                                        │
                                        publish_docs.py ───┴──▶ docs/<栏目>/
```

| 脚本 | 作用 |
|------|------|
| `fetch.py` | 从 `plan.md` 取链接（去重）→ 下载页面 → 存 gzip HTML 快照 |
| `extract.py` | 解析 `#js_content` → 转 Markdown → 下载配图并改写引用路径 |
| `deepseek_pass.py` | 调 DeepSeek API 做排版整理 + 摘要/要点，**逐篇字符级校验后才落盘** |
| `publish_docs.py` | 把整理好的文章发布进 `docs/<栏目>/`：去 frontmatter、改图片路径、写索引 README |
| `build_index.py` | 汇总 `_summaries.json` 生成 `SUMMARY.md` |
| `verify.py` | 对照原始 HTML 做保真度校验（逐篇字符数 + 图片数） |

## 用法

```bash
cd wechat-articles
python3 -m venv .venv && .venv/bin/pip install markdownify beautifulsoup4

# 密钥放本地 .env（已被 .gitignore 忽略，不会提交）
cp .env.example .env && $EDITOR .env
# 也可以直接用环境变量，二者等价，环境变量优先：
#   export DEEPSEEK_API_KEY=sk-...
#   export DEEPSEEK_MODEL=deepseek-v4-pro   # 或 deepseek-flash
#   export DEEPSEEK_EFFORT=low              # low | high | max

WORK=/tmp/fde                           # 抓取工作区，勿直接写进 docs/

# 1) 下载 HTML 快照
.venv/bin/python scripts/fetch.py --plan ../plan.md --dir $WORK

# 2) 转 Markdown + 下载配图
.venv/bin/python scripts/extract.py --dir $WORK

# 3) DeepSeek 排版整理 + 摘要
.venv/bin/python scripts/deepseek_pass.py --dir $WORK

# 4) 保真度校验（可选，但建议跑）
.venv/bin/python scripts/verify.py --dir $WORK --polished

# 5) 发布进 docs/
.venv/bin/python scripts/publish_docs.py --series $WORK \
    --target ../docs/12-读懂FDE系列 \
    --index-title "12 读懂 FDE 系列" \
    --note "原文为微信公众号「AI打工人小伊」作品，此处为离线存档版（正文与原文逐字校验一致）。"
```

`--dir` / `--series` 指向的是**工作区**；`--target` 才是发布目标。不要直接对
`docs/` 跑 `extract.py`，否则会用未整理的原始抓取结果覆盖已发布的版本。

## 转换时处理的微信排版坑

- **列表标记重复**：微信把项目符号/序号直接写在 `<li>` 文本里（`• ` / `1. `），markdownify 又会自己加一份，于是出现 `1. 1. Agent 读取对象…`。转换前先剥掉 HTML 里那份。
- **`&nbsp;` 填充**：正文里混着大量不换行空格，统一换成普通空格。
- **`<br>` 换行**：用 markdown 的「行尾两空格」硬换行，而不是反斜杠，避免和代码块打架。
- **`<img>` 的真实地址在 `data-src` 属性里**，`src` 是空占位符。
- 图片 URL 里的 `/640` 换成 `/0` 即可拿到 `mmbiz.qpic.cn` 的原始分辨率。

## 关于 DeepSeek 的搜索工具

DeepSeek 官方 API **没有**联网搜索/浏览能力，已实测确认：

- `tools: [{"type": "web_search"}]` 被拒绝（`unknown variant 'web_search', expected 'function'`），只支持自定义 function calling
- `/search`、`/v1/search`、`/browsing`、`/web_search` 全部 404
- 让模型自己「访问这个网址」，模型会明确回答「我无法直接访问外部网址」

所以抓取走的是直连 HTTP + HTML 解析（微信公众号文章页是公开可访问的，不需要登录）。
DeepSeek API 用在它真正擅长的地方：**把抓下来的 Markdown 整理成规范排版，并生成摘要与要点**。

`deepseek_pass.py` 里每一篇都会做字符级校验（中文字符数落在原值的 95%–106%、图片数量一致）才写入 `articles-polished/`；校验不过就丢弃模型输出，保留原始抓取结果，所以 `articles/` 永远是可信的源文本。

## 已发布的两个系列

| 栏目 | 篇数 | 目录 | 保真度 |
|------|------|------|--------|
| 12 读懂 FDE 系列 | 15 | `docs/12-读懂FDE系列/` | 100.65% |
| 13 读懂 Ontology 系列 | 18 | `docs/13-读懂Ontology系列/` | 100.47% |

两系列共 149 张配图，全部下载成功且引用无缺失。
