# FDE 30 天 AI 系统设计系列并入知识库 实现计划

> **面向 AI 代理的工作者：** 必需子技能：使用 subagent-driven-development（推荐）或 executing-plans 逐任务实现此计划。步骤使用复选框（`- [ ]`）语法来跟踪进度。

**目标：** 把 `FDE30天-Ai系统设计/` 的 12 篇笔记并入 `docs/15-FDE30天-AI系统设计/`，在前端看板展示，并推送 `main` 触发 GitHub Pages 部署。

**架构：** 内容只改仓库根目录的 `docs/` 与 `_sidebar.md`。前端看板通过 `web/scripts/generate-graph.mjs` 解析 `_sidebar.md` 生成轨道数据，`web/scripts/prepare-content.mjs` 把 `docs/` 复制进 `public/`，因此不需要改前端代码。部署由 `.github/workflows/pages.yml` 在推送 `main` 后完成。

**技术栈：** Markdown、Node.js 22（Vite 构建）、Git、GitHub Actions。

**规格：** `docs/superpowers/specs/2026-12-13-fde30-ai-system-design-design.md`


## 全局约束

- 新目录与所有链接统一使用 `docs/15-FDE30天-AI系统设计/`。
- 文件名格式：`NN-DayN-短标题.md`，NN 与 N 两位对齐（01–12）。
- 侧边栏标题行格式：`**15 FDE 30 天 AI 系统设计**（Priyanka Vergadia 系列笔记）`。
- 不改文章正文；唯一例外是任务 1 步骤 3 的标题修正。
- 部署方式：提交到 `main` 并推送 `origin/main`。
- 仓库根目录：`/Volumes/TECLAST/Mac-Moved/Projects/FDE`（含中文与空格的路径一律加引号）。

## 审查重点（Review Focus）

- 侧边栏链接指向不存在的文件：前端点击后 404。每个链接必须对应 `docs/` 下真实存在的文件。
- README 索引里的发布日期、原文链接与文章头部不一致：读者被误导。索引值必须逐篇取自文章头部。
- 侧边栏标题行格式不符合解析器：看板不出现新轨道。标题行必须能被 `generate-graph.mjs` 的 `^\*\*(.+?)\*\*(.*)$` 解析。
- 标题修正误改正文：只允许改三篇文章的第 1 行。
- 推送后 GitHub Actions 构建失败：线上不更新。推送后必须等 Actions 运行成功，并访问线上页面确认新轨道出现。

---
### 任务 1：内容入库（移动、索引、侧边栏、标题修正）

**文件：**
- 创建：`docs/15-FDE30天-AI系统设计/README.md`
- 移动并改名：`FDE30天-Ai系统设计/{1..12}.md` → `docs/15-FDE30天-AI系统设计/NN-DayN-短标题.md`
- 修改：`docs/15-FDE30天-AI系统设计/01-Day1-HVAC维修AI助手.md:1`、`02-Day2-权限感知企业RAG搜索.md:1`、`04-Day4-理赔文档提取流水线.md:1`
- 修改：`_sidebar.md`（「14」一节之后、「其他」之前）

- [ ] **步骤 1：用 `git mv` 移动并改名 12 篇**

| 原文件 | 新文件 |
|--------|--------|
| `1.md` | `01-Day1-HVAC维修AI助手.md` |
| `2.md` | `02-Day2-权限感知企业RAG搜索.md` |
| `3.md` | `03-Day3-电信客服LLM-Agent.md` |
| `4.md` | `04-Day4-理赔文档提取流水线.md` |
| `5.md` | `05-Day5-零售Text-to-SQL.md` |
| `6.md` | `06-Day6-RAG摄入与文档删除.md` |
| `7.md` | `07-Day7-修复CI的Coding-Agent.md` |
| `8.md` | `08-Day8-MCP工具网关.md` |
| `9.md` | `09-Day9-发票对账Agent工作流.md` |
| `10.md` | `10-Day10-AI-Agent记忆系统.md` |
| `11.md` | `11-Day11-多智能体研究助手.md` |
| `12.md` | `12-Day12-人机交互HITL-Agent.md` |

文件尚未跟踪：先 `git add "FDE30天-Ai系统设计"`，再用 `git mv` 逐个移动改名，让 Git 识别为重命名。

- [ ] **步骤 2：验证移动结果**

运行：`ls "docs/15-FDE30天-AI系统设计" | wc -l` 且 `ls "FDE30天-Ai系统设计" 2>&1`
预期：输出 `12`；原目录不存在（报错 "No such file or directory"）。

- [ ] **步骤 3：修正三篇文章的标题行**

把 `01-Day1-HVAC维修AI助手.md`、`02-Day2-权限感知企业RAG搜索.md`、`04-Day4-理赔文档提取流水线.md` 的第 1 行从 `**# 标题**` 改为 `# 标题`，只动第 1 行。

验证：`git diff --stat`（相对暂存区）只显示这 3 个文件，每个文件 1 行新增、1 行删除。

- [ ] **步骤 4：写 `README.md` 总索引**

结构：标题 `# 15 FDE 30 天 AI 系统设计`；一段介绍（作者 Priyanka Vergadia、系列名、Day 1–12 持续更新、每篇的固定小节）；一段说明（完整版第 2–7 步在作者 Substack 付费专栏，笔记仅基于公开内容）；表格 `# | 文章 | 发布日期 | 原文`；`## 版权与来源`。

表格 12 行的日期与原文链接逐篇取自各文章头部（第 7 行发布日期、第 13–15 行原文链接），不得凭记忆填写：

| # | 发布日期 | 原文（X） |
|---|----------|-----------|
| 01 | 2026-12-03 | https://x.com/pvergadia/status/2128384421543723501 |
| 02 | 2026-12-03 | https://x.com/pvergadia/status/2128517545393086651 |
| 03 | 2026-12-03 / 2026-12-04 | https://x.com/pvergadia/status/2128668451451375687 |
| 04 | 2026-12-04 | https://x.com/pvergadia/status/2128892971034521626 |
| 05 | 2026-12-05 | https://x.com/pvergadia/status/2129281776027623931 |
| 06 | 2026-12-06 | https://x.com/pvergadia/status/2129713866544468174 |
| 07 | 2026-12-07 / 2026-12-08 | https://x.com/pvergadia/status/2130155947154616425 |
| 08 | 2026-12-08 / 2026-12-09 | https://x.com/pvergadia/status/2130536604821328056 |
| 09 | 2026-12-09 / 2026-12-10 | https://x.com/pvergadia/status/2131051366063972583 |
| 10 | 2026-12-11 | https://x.com/pvergadia/status/2131289895180333089 |
| 11 | 2026-12-12 | https://x.com/pvergadia/status/2131574791941612025 |
| 12 | 2026-12-13 | https://x.com/pvergadia/status/2131938088289231072 |

文章列链接到同目录下的文件名（`./NN-DayN-短标题.md`）。

- [ ] **步骤 5：在 `_sidebar.md` 加一节**

在「14 Palantir Ontology 官方文档」一节之后、「其他」之前插入：

```markdown
**15 FDE 30 天 AI 系统设计**（Priyanka Vergadia 系列笔记）

* [总索引](/docs/15-FDE30天-AI系统设计/README.md)
* [01 HVAC 维修 AI 助手（Day 1）](/docs/15-FDE30天-AI系统设计/01-Day1-HVAC维修AI助手.md)
* [02 权限感知的企业级 RAG 搜索（Day 2）](/docs/15-FDE30天-AI系统设计/02-Day2-权限感知企业RAG搜索.md)
* [03 电信客服 LLM Agent（Day 3）](/docs/15-FDE30天-AI系统设计/03-Day3-电信客服LLM-Agent.md)
* [04 理赔文档提取流水线（Day 4）](/docs/15-FDE30天-AI系统设计/04-Day4-理赔文档提取流水线.md)
* [05 零售销售数据 Text-to-SQL（Day 5）](/docs/15-FDE30天-AI系统设计/05-Day5-零售Text-to-SQL.md)
* [06 永不引用已删除文档的 RAG 摄入（Day 6）](/docs/15-FDE30天-AI系统设计/06-Day6-RAG摄入与文档删除.md)
* [07 修复失败 CI 的沙箱 Coding Agent（Day 7）](/docs/15-FDE30天-AI系统设计/07-Day7-修复CI的Coding-Agent.md)
* [08 MCP Tool Gateway（Day 8）](/docs/15-FDE30天-AI系统设计/08-Day8-MCP工具网关.md)
* [09 可持久化的发票对账 Agent（Day 9）](/docs/15-FDE30天-AI系统设计/09-Day9-发票对账Agent工作流.md)
* [10 AI Agent 记忆系统（Day 10）](/docs/15-FDE30天-AI系统设计/10-Day10-AI-Agent记忆系统.md)
* [11 多智能体研究助手（Day 11）](/docs/15-FDE30天-AI系统设计/11-Day11-多智能体研究助手.md)
* [12 人机交互 HITL Agent（Day 12）](/docs/15-FDE30天-AI系统设计/12-Day12-人机交互HITL-Agent.md)
```

- [ ] **步骤 6：验证侧边栏链接与文件一一对应**

运行（在仓库根目录）：
```bash
grep -o '/docs/15-FDE30天-AI系统设计/[^)]*' _sidebar.md | sed 's#^/##' | while read -r p; do [ -f "$p" ] || echo "MISSING: $p"; done; echo "checked"
```
预期：只输出 `checked`，没有 `MISSING`。

- [ ] **步骤 7：验证 README 索引与文章头部一致**

逐篇对照：README 表格的发布日期与原文链接，等于该文章头部「文章发布时间」「原文链接」的值；README 里的文件链接全部存在。

- [ ] **步骤 8：Commit**

```bash
git add "docs/15-FDE30天-AI系统设计" _sidebar.md docs/superpowers/specs/2026-12-13-fde30-ai-system-design-design.md docs/superpowers/plans/2026-12-13-fde30-ai-system-design.md
git commit -m "feat: 收录 FDE 30 天 AI 系统设计系列（12 篇）"
```

---
### 任务 2：构建验证与部署

**文件：**
- 修改：`web/src/data/knowledge-graph.json`、`web/src/data/track-stats.json`（由构建脚本生成，随提交一起入库）

- [ ] **步骤 1：跑生产构建**

运行（在 `web/` 目录）：`GITHUB_PAGES=true npm run build`
预期：`tsc -b` 与 Vite 构建成功；`prebuild` 输出 `Generated graph: …` 且轨道数比改动前多 1。

- [ ] **步骤 2：验证新轨道进入生成数据**

运行：`node -e "const s=require('./web/src/data/track-stats.json');const t=s.tracks.find(t=>t.name.startsWith('15'));console.log(t.name,t.docs.length,t.docs.map(d=>d.path).join('\n'))"`
预期：输出轨道名 `15 FDE 30 天 AI 系统设计` 和 `13`，下面是 13 条 `docs/15-FDE30天-AI系统设计/…` 路径。

- [ ] **步骤 3：验证文章进入构建产物**

运行：`ls "web/dist/docs/15-FDE30天-AI系统设计" | wc -l`
预期：`13`（12 篇文章 + README）。

- [ ] **步骤 4：Commit**

```bash
git add web/src/data/knowledge-graph.json web/src/data/track-stats.json
git commit -m "chore: 重新生成前端轨道数据"
```

- [ ] **步骤 5：推送并触发部署**

```bash
git push origin main
```
预期：推送成功，GitHub Actions 的 `Deploy GitHub Pages` 工作流开始运行。

- [ ] **步骤 6：等待部署完成**

运行：`gh run watch`（或 `gh run list --limit 1` 轮询）
预期：工作流结论为 `success`。

- [ ] **步骤 7：验证线上页面**

访问 `https://vangong1999.github.io/FDE/` 与一篇新文章的深链（如 `https://vangong1999.github.io/FDE/?doc=docs/15-FDE30天-AI系统设计/01-Day1-HVAC维修AI助手.md`），确认新轨道出现、文章能打开、标题显示为标题而非粗体。
