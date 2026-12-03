# FDE README 与 GitHub 增长 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 将 README 改造成可信、可搜索、能引导 Star/Fork 的 FDE 知识库项目首页。

**Architecture:** 保留现有文档结构，以 README 作为轻量入口层；用首屏定位、分流入口、核心路径和精选内容替代大段重复目录。GitHub description、topics 和发布文案作为最终交付内容提供，不硬编码动态指标。

**Tech Stack:** Markdown、Git、现有 Docsify/Vite 文档站。

**Spec:** `docs/superpowers/specs/2026-12-03-fde-readme-growth-design.md`

## Global Constraints

- README 不依赖图片或 GIF。
- 不虚构动态数据或承诺具体增长数字。
- 保留现有仓库内文档入口和 CONTRIBUTING/版权说明。

## Review Focus

- 首屏是否能在 10 秒内说明 FDE、读者和收益。
- 核心入口链接是否仍指向存在的文件。
- GitHub 渲染与 Docsify 路径是否都能工作。
- README 是否包含足够的 Star/Fork/贡献动机但不制造虚假指标。

### Task 1: 重写 README 首页

**Files:**
- Modify: `README.md`

- [ ] 重写首屏定位、行动入口、读者分流、四周路径和精选内容。
- [ ] 保留项目规模、课程地图、版权、贡献和支持联系信息，但压缩重复目录。
- [ ] 移除图片嵌入，改成文字联系方式/支持入口。

### Task 2: 校验与交付 GitHub 元信息

**Files:**
- No repository file required; final response includes copy-ready description, topics, and launch checklist.

- [ ] 检查 README 中的本地 Markdown 链接目标存在。
- [ ] 检查 Git diff 与 Markdown 结构。
- [ ] 运行现有文档站构建或最小可行验证。
- [ ] 提供 GitHub description、topics、首发文案和后续增长动作。
