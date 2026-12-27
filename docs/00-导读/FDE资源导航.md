# FDE 资源导航

想弄清岗位边界，先对照 OpenAI 和 Palantir 的一手文章。准备面试可以先看个人复盘，再用[题库](../09-面试题/README.md)独立作答。做项目时，优先看评测和权限相关的材料。

以下是英文资源的中文导读，标题为内容概括。热度采用 Hacker News 对应讨论帖的历史积分，统计于 2026-12-27，点击积分可查原帖。这些数字用于说明讨论规模，不代表实时排名或内容质量。个人面试复盘仅供练习，具体流程以招聘团队为准。

## 热门文章

| 推荐阅读 | 来源 | 主题 | 阅读任务 | 讨论 |
|---|---|---|---|---|
| [为什么企业需要 FDE？](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers) | The Pragmatic Engineer | 岗位认知 | 列出你会交给产品团队的两类客户反馈，再对照一份真实 JD。 | [106](https://news.ycombinator.com/item?id=48900432) |
| [如何构建有效的 AI Agent](https://www.anthropic.com/research/building-effective-agents) | Anthropic | AI 工程 | 拿一个客服需求，比较固定工作流与自主决策的成本和风险。 | [763](https://news.ycombinator.com/item?id=42470541) |
| [Agent 的上下文工程](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | Anthropic | AI 工程 | 画出一次工具调用前后需要保留、压缩和移除的信息。 | [148](https://news.ycombinator.com/item?id=45418251) |
| [从 2024 年的 LLM 实践学到了什么](https://simonwillison.net/2024/Dec/31/llms-in-2024/) | Simon Willison | 行业观察 | 从这篇年度回顾里挑一条技术判断，找近期证据检查它是否仍成立。 | [984](https://news.ycombinator.com/item?id=42560558) |

## YouTube

| 推荐观看 | 频道 | 主题 | 观看任务 | 讨论 |
|---|---|---|---|---|
| [AI 创业团队如何开展 FDE 工作](https://www.youtube.com/watch?v=Zyw-YA0k3xo) | Y Combinator | 客户交付 | 听 Bob McGrew 谈现场交付，为试点写一条值得产品化的标准。 | — |
| [经历 15 场 FDE 面试后，我被问了什么](https://www.youtube.com/watch?v=VnIDWlOzb6s) | Anu Sharma | 面试准备 | 暂停视频，先独立回答一个问题，再对照作者的个人经历。 | — |
| [Palantir 如何培养创业者](https://www.youtube.com/watch?v=xQkSenlJvwA) | Lenny’s Podcast | 岗位认知 | 听 Nabeel Qureshi 回顾工作经历，用一个自己的项目解释端到端负责。 | — |
| [从参考项目理解 Ontology](https://www.youtube.com/watch?v=GONnAl2wwvw) | Palantir Developers | 本体建模 | 挑一个订单场景，标注对象、属性、链接与可执行操作。 | — |
| [如何为 AI 产品设计评测](https://www.youtube.com/watch?v=mF4CaijvJos) | Hamel Husain | 评测 | 带着十条失败样本观看，给每条样本写清通过条件。 | — |
| [DevCon 5 的 AI FDE 产品演示](https://www.youtube.com/watch?v=pyudERNI1Qo) | Palantir Developers | 本体建模 | 区分 AI FDE 产品与工程师岗位，记录哪些决策仍需人来确认。 | — |
| [用评测启动 AI 产品迭代](https://www.youtube.com/watch?v=tvrfCPXmRMY) | Arize AI | 评测 | 为一个反复出现的失败模式设计回归测试。 | — |
| [Palantir 早期团队的故事](https://www.youtube.com/watch?v=fgaWlM2z8ng) | University of Austin | 岗位认知 | 记录一次技术方案随现场信息改变的例子，练习讲取舍。 | — |

## 专业网站

| 推荐入口 | 来源 | 主题 | 练习任务 | 讨论 |
|---|---|---|---|---|
| [在 OpenAI 做 FDE 意味着什么](https://openai.com/index/forward-deployed-engineering-means/) | OpenAI | 岗位认知 | 从一手文章提取三项能力，为每项写一个可核实的经历。 | — |
| [Dev 与 Delta 的分工](https://www.palantir.com/careers/students-and-early-talent/) | Palantir | 岗位认知 | 在 New Grads + Early Talent 的 FAQ 中查找 Forward Deployed，再从产品开发与现场部署两个角度重写项目故事。 | — |
| [企业 FDE 项目与交付方式](https://openai.com/business/forward-deployed-engineering/) | OpenAI | 客户交付 | 选一个业务流程，写清实施前的基线与试点后的结果指标。 | — |
| [Foundry 入门概念](https://www.palantir.com/docs/foundry/getting-started/introductory-concepts/) | Palantir | 本体建模 | 对照本站中文本体文档，画出从数据源到应用的路径。 | — |
| [OpenAI Cookbook 实践示例](https://developers.openai.com/cookbook/) | OpenAI | AI 工程 | 找一个相关示例，标注输入输出和出错时的处理策略。运行前先看依赖与费用。 | — |
| [工程团队技术博客](https://www.anthropic.com/engineering) | Anthropic | AI 工程 | 选一篇近期工程文章，写一页适用条件与局限。 | — |
| [怎样评估 AI Agent](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | Anthropic | 评测 | 分开检查任务结果和执行过程，设计一条结果正确但过程越界的反例。 | — |
| [FDE 岗位说明样本](https://openai.com/careers/forward-deployed-engineer-sydney-sydney-australia/) | OpenAI Careers | 面试准备 | 从职位描述提取能力要求。岗位可能关闭，申请前查看最新招聘信息。 | — |

## 把阅读变成作品

- [做一份可检查的作品集](./转岗实战-客服工单试点.md)
- [按客户情境练习提问](../04-面试通关/客户模拟操练.md)
- [准备演示与答辩](../04-面试通关/Take-home与演示.md)
