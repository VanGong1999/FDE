# FDE 知识库：把 AI 真正交付到业务现场

中文 **FDE（Forward Deployed Engineer，前线部署工程师）** 学习与实战知识库。

这里不只讲模型和 Demo，还覆盖一条 AI 项目从问题发现、方案设计、POC、生产化到客户采用的完整路径：

> **理解业务 → 建模与拆解 → 交付 AI 系统 → 验证结果 → 让客户持续使用**

[在线阅读](https://vangong1999.github.io/FDE/) · [选择学习路径](https://vangong1999.github.io/FDE/?view=plan) · [视频与热门文章](https://vangong1999.github.io/FDE/?view=resources) · [面试题库](https://vangong1999.github.io/FDE/#/docs/09-面试题/README.md) · [贡献指南](CONTRIBUTING.md)

我在 [**X @huahua11022**](https://x.com/huahua11022) 分享 AI 前沿资讯、AI Agent 开发和 AI Infra 实践，也聊开源项目和企业 AI 落地案例。欢迎关注！

如果你正在从后端/全栈转向 FDE、Applied AI、Solutions Engineer 或 AI Architect，这个仓库可以作为一套中文学习路线、交付手册和面试训练场。

## 为什么值得收藏

- **从角色到结果**：讲清 FDE 与 SWE、SE、SA 的区别，以及如何把技术能力转成客户结果。
- **从 Demo 到生产**：覆盖 Discover → Design → Deploy → Review、RAG、Agent、Eval、Guardrails、权限、可观测性和 Go-Live。
- **从知识到操练**：包含面试题、Decomposition、系统设计、客户模拟、Take-home 和行为面训练。
- **从数据到决策**：收录 Palantir Ontology 官方文档与 Ontology 系列，理解企业语义层、业务动作和决策闭环。
- **可直接复用**：提供发现访谈、问题陈述、技术范围、POC 验收、周报、Go-Live 和决策备忘录模板。

## 先从这里开始

- **第一次接触 FDE** · 用 [什么是 FDE](docs/01-角色认知/什么是FDE.md) 了解岗位，再按背景选一条[学习路径](https://vangong1999.github.io/FDE/?view=plan)。
- **想做一份作品** · 从[八张工单的交付演练](docs/00-导读/转岗实战-客服工单试点.md)开始，独立写需求、设计验收、判断上线。
- **想看英文一手材料** · [FDE 资源导航](docs/00-导读/FDE资源导航.md)收录 YouTube 访谈、热门文章和官方案例，每项配一个练习。
- **正在备面** · [114 道口述题](docs/09-面试题/README.md)支持按主题练习。按 ⌘ K 或 Ctrl K 搜索，勾选「搜索正文」可以查到文内术语。

在线阅读时，收藏、已读和最近阅读记录保存在当前浏览器。

| 你的目标 | 推荐入口 | 你会得到什么 |
| --- | --- | --- |
| 后端 / 全栈转 FDE | [转岗学习路径](docs/00-导读/学习路径-转岗者.md) | 角色认知、能力地图和四周学习顺序 |
| 从零建立 AI 工程基础 | [零基础路径](docs/00-导读/学习路径-零基础.md) | 编程、数据、模型与系统基础补课图 |
| 已经在做客户项目 | [交付方法论](docs/02-交付方法论/Discover-Design-Deploy-Review.md) | 从发现到上线的交付节奏与检查点 |
| 准备 FDE / FDSE 面试 | [面试全景](docs/04-面试通关/面试全景与公司对照.md) | 公司差异、系统设计、拆解面和行为面 |
| 快速补齐 AI 概念 | [概念课程](docs/10-概念课程/README.md) | LLM、RAG、Agent、MLOps、Serving、安全和客户面 |
| 学习 Palantir Ontology | [Ontology 文档](docs/14-Palantir-Ontology官方文档/README.md) | 中文索引、术语和官方文档离线阅读入口 |

## 四周核心路径

```text
Week 1  角色与问题意识       →  FDE 是什么，如何理解客户与业务
Week 2  交付方法论            →  Discover → Design → Deploy → Review
Week 3  AI 系统落地           →  RAG / Agent / Eval / 权限 / 生产化
Week 4  面试与现场操练        →  系统设计 / Decomposition / 客户模拟 / 模板
```

进阶阶段继续学习[行业案例](docs/06-行业案例/README.md)、[外文精读](docs/07-外文精读/README.md)、[能力补强](docs/05-能力补强/README.md)和[课程录音整理](docs/11-从AIFDE到AgenticAI架构师/README.md)。

## 内容地图

### 核心必读

1. [导读与学习路径](docs/00-导读/如何使用本仓库.md)
2. [FDE 角色认知](docs/01-角色认知/什么是FDE.md)
3. [交付方法论](docs/02-交付方法论/Discover-Design-Deploy-Review.md)
4. [企业 AI 落地](docs/03-AI落地/企业AI落地全景.md)
5. [FDE 面试通关](docs/04-面试通关/面试全景与公司对照.md)

### 技术与工程

- [能力补强](docs/05-能力补强/README.md)：数据工程、云架构、网络、权限和解决方案产品化
- [行业案例](docs/06-行业案例/README.md)：客服、知识库、研发 Copilot、合同审核、流程 Agent
- [外文精读](docs/07-外文精读/README.md)：FDE、Applied AI、LLM 安全和行业实践
- [工具箱与模板](docs/08-工具箱与清单/README.md)：把方法论变成可执行清单
- [概念课程](docs/10-概念课程/README.md)：200+ 篇原创中文 AI 工程与客户面课程

### 面试、课程与专题

- [面试题库](docs/09-面试题/README.md)：LLM、RAG、Agent、生产系统、Serving、安全和客户面
- [AI FDE 到 Agentic AI 架构师](docs/11-从AIFDE到AgenticAI架构师/README.md)：课程录音整理与实操笔记
- [读懂 FDE 系列](docs/12-读懂FDE系列/README.md)：从岗位价值到客户交付的专题文章
- [读懂 Ontology 系列](docs/13-读懂Ontology系列/README.md)：从数据中心走向决策中心
- [Palantir Ontology 官方文档](docs/14-Palantir-Ontology官方文档/README.md)：中文索引、术语表和离线文档

- [FDE Cookbook 中文版](docs/15-FDE30天-AI系统设计/README.md) 收录 25 个系统设计案例和配套应用。第 26–30 天尚未收录完整案例。

## 你可以直接拿走的模板

- [发现访谈纪要](docs/templates/发现访谈纪要.md)
- [问题陈述](docs/templates/问题陈述.md)
- [技术范围 PRD](docs/templates/技术范围PRD.md)
- [POC 验收表](docs/templates/POC验收表.md)
- [Go-Live 检查表](docs/templates/Go-Live检查表.md)
- [周报](docs/templates/周报.md)
- [高管周报 WES](docs/templates/高管周报WES.md)
- [决策备忘录](docs/templates/决策备忘录.md)
- [现场勘察 Site Survey](docs/templates/现场勘察SiteSurvey.md)

## 与其他知识库配合使用

如果你想继续深入模型推理或 Agent，可以配合作者的两个专题库：

- [AI 推理工程](https://github.com/VanGong1999/ai-inference)：GPU、显存、Serving、批处理、KV Cache、vLLM、性能与成本
- [AI Agent 知识库](https://github.com/VanGong1999/llm-agents-interview)：Agent 面试、系统设计、工具调用、多 Agent 和护栏

## 本地阅读与站点开发

课程正文是 Markdown，直接在 GitHub 阅读即可。仓库里的 `web/` 是在线阅读前端。开发与校验命令见 [前端说明](web/README.md)。

```bash
git clone https://github.com/VanGong1999/FDE.git
cd FDE/web
npm ci
npm run dev
```

模拟 GitHub Pages 的生产构建

```bash
GITHUB_PAGES=true npm run build
npm run verify
```

如果只想阅读内容，打开[在线站点](https://vangong1999.github.io/FDE/)即可，无需安装依赖。

## 如何贡献

欢迎补充案例、修正链接、完善模板、增加面试题或提出更好的学习路径。开始前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)，重点遵守：

- 新内容放入对应主题目录，并同步索引或 `_sidebar.md`
- 外部资料以原创综述、精读或意译为主，不整篇搬运
- 外部观点和资料在文末标注[参考与来源](references/sources.md)
- PR 描述中说明内容解决了什么问题，以及读者如何验证它

如果这个仓库帮你少走了一些弯路，欢迎点一个 Star；如果你想在自己的学习或团队知识库里继续整理，欢迎 Fork 后提交改进。

## 版权与引用

- 本仓库原创内容采用 [MIT License](LICENSE)。
- 外文精读、公众号文章和官方文档的版权归原作者或原发布方；引用时请保留原始出处。
- [读懂 FDE 系列](docs/12-读懂FDE系列/README.md)与[读懂 Ontology 系列](docs/13-读懂Ontology系列/README.md)为公众号「AI打工人小伊」的原文离线存档，具体作者、日期和来源见各篇文章。
- 全库来源见 [references/sources.md](references/sources.md)。

## 反馈与交流

欢迎通过 [GitHub Issues](https://github.com/VanGong1999/FDE/issues) 提交勘误、建议和新主题，也可以通过 [Discussions](https://github.com/VanGong1999/FDE/discussions) 交流转岗、面试和 AI 交付经验。

## 项目状态

这是一个持续更新的开放知识库。内容会随着 FDE 岗位、AI 工程实践和企业落地经验持续迭代；欢迎 Star 关注更新，也欢迎 Fork 建立自己的学习分支。
