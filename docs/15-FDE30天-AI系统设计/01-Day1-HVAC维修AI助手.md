# 设计面向 8000 名现场技术人员的 HVAC 维修 AI 助手（7 步面试回答框架）

**英文原标题：** Design an AI Assistant for 8,000 Field Technicians (HVAC) | Forward Deployed Engineer in 30 Days, Day 1

**整理时间：** 2026-12-13 21:02（北京时间）

**文章发布时间：** 2026-12-03

**作者：** Priyanka Vergadia（@pvergadia）

**文章来源：** X（Twitter）+ Substack（Forward Deployed in 30 Days 系列 Day 1）

**原文链接：**  
- X：https://x.com/pvergadia/status/2128384421543723501  
- Substack：https://priyankavergadia.substack.com/p/design-an-ai-assistant-for-8000-field

**技术标签：** AI System Design Interview, Forward Deployed Engineer (FDE), 7-Step Framework, RAG, HVAC Technician Assistant, Cost of Wrong Answer, Fail Loud, Grounding, Clarify First

> **缺失说明：** Substack 全文为付费内容。公开可获取部分包含 7 步框架总览、Step 1（Clarify）的完整展开、常见失败模式，以及面试问题示例。Steps 2–7 的详细内容（numbers、data、request path、evals、failure modes、rollout）及 one-page sketch 均在付费墙后，无法访问。以下笔记严格基于公开 X 内容整理，不猜测缺失部分。

---

## 文章精华

这篇文章是作者“Forward Deployed Engineer in 30 Days”系列的 Day 1，系统化介绍了在 45 分钟 AI System Design / FDE 面试中如何结构化回答问题的**7 步框架**。核心发现是：多数候选人一上来就画 LLM + Vector DB 架构，导致后面无话可说；面试官真正想听的是用户是谁、任务是什么、错误答案代价几何、成本与延迟如何、数据权限、评估标准、失败模式及上线计划。

作者提出的解决方案是严格按顺序走 7 个步骤，每个步骤有明确时间预算和需绘制的单页草图：Step 1 Clarify 用户/任务/错误代价（5min）、Step 2 量化 load/token/cost/latency（5min）、Step 3 数据与权限映射（5min）、Step 4 绘制 request path（12min）、Step 5 定义 evals（7min）、Step 6 遍历 failure modes（5min）、Step 7 规划 rollout（4min）。以“为 8000 名 HVAC 现场技术人员设计 AI 助手”为例，强调**先明确错误答案代价**（二次出车 $300、安全事故），由此导出两条设计原则：每个答案必须指向手册原始页面，且助手必须能说“I don’t know”。

这篇文章值得阅读，因为它把 AI 系统设计面试从“随意画架构”转变为“可重复、可记忆、可评判”的结构化方法，特别适合 AI Engineer 和 Forward Deployed Engineer 角色，帮助候选人在有限时间内展示对业务真实性、成本意识和生产可靠性的理解。

---

## 正文深度整理

### 面试问题

> “Design an AI assistant for 8,000 field technicians who repair commercial heating and cooling (HVAC) units.”

这是一个典型的 FDE 场景：真实一线用户（现场技术员）、业务明确（故障诊断与维修）、文档 messy、错误答案有清晰可量化的代价（二次出车或安全事故）。

### 7 步回答框架（总览）

作者提出在 45 分钟内按以下顺序完成回答，每步对应一个草图，最终形成单页可记忆的完整设计：

1. **Clarify the user, the task and the cost of a wrong answer**（5 分钟）
2. **Put numbers on load, tokens, cost and latency**（5 分钟）
3. **Map the data and who may see it**（5 分钟）
4. **Draw the request path**（12 分钟）
5. **Define the evals**（7 分钟）
6. **Walk the failure modes**（5 分钟）
7. **Plan the rollout**（4 分钟）

剩余 2 分钟留给提问。框架的核心逻辑是**先业务与约束，再技术实现**，避免过早陷入架构细节。

### Step 1: Clarify（公开内容中最完整部分）

在画任何框图前，必须先澄清三个核心问题：**谁用、要做什么、错误答案代价有多大**。这三个答案将决定后续几乎所有设计决策。

**用户画像**  
- 8000 名现场 HVAC 技术员  
- 通常站在故障设备旁，使用手机  
- 可能戴手套、信号差  

**任务定义**  
高度聚焦：“这个设备显示故障码 E47，它是什么意思？我应该怎么修？”

**错误答案代价（最关键）**  
- 错误的修复步骤 → 需要第二次出车，成本约 $300  
- 更严重的错误（如处理燃气管线或带电面板）→ 安全事故  

由此立即导出两条设计原则：  
- 每个答案**必须指向手册原始页面**（grounding）  
- 助手**必须被允许说 “I don’t know”**（fail loud）

**范围控制（V1 明确排除）**  
- 订购零件  
- 预约上门服务  

作者建议大声说出：“Before I design anything, can I check who uses this and what happens when it gets an answer wrong?”

**常见失败模式**  
候选人直接画 LLM + Vector DB 框图，然后剩下 35 分钟无话可说。面试官其实在等待候选人讨论：答案如何保证正确、一次请求成本多少、模型出错时系统如何应对。

作者强调：Top 1% FDE 不仅需要系统设计能力，还需要对业务真实场景的深刻理解。

---

## 技术重点

- **7 步框架是可复用的结构化方法**，将 45 分钟面试拆解为有明确时间预算和产出的步骤，避免结构混乱。
- **错误答案代价是设计的第一性输入**：它直接决定 grounding 要求、是否允许“I don’t know”、以及后续 evals 和 failure modes 的优先级。
- **先 Clarify 再画架构**是与传统系统设计面试的最大区别，特别适用于 AI 系统因为其输出具有不确定性。
- **Grounding + Fail Loud** 是现场作业类 AI 助手的底线原则，尤其当错误有真实金钱和安全代价时。
- 单页 sketch 是最终交付物，便于记忆和在任何面试中快速重现。

---

## 技术难点

1. **错误答案代价的量化与优先级排序**  
   为什么是难点：不同错误（金钱 vs 安全 vs 用户体验）代价差异巨大。底层原理是 AI 输出不确定性导致的“静默失败”风险。常规方法（仅依赖 prompt）无法可靠保证。作者解决方式是通过 Step 1 显式讨论并导出设计规则。未解决的问题：如何在多类错误并存时动态平衡。

2. **从业务约束到技术决策的映射**  
   难点在于候选人容易过早跳到技术方案，而忽略业务输入会使后续所有决策失去依据。

---

## 注意事项与工程经验

- 永远不要在面试一开始就画架构图，先花 5 分钟 Clarify。
- 错误答案代价必须在 Step 1 明确讨论，它比技术细节更重要。
- V1 范围控制要大声说出来，避免在 45 分钟内试图覆盖所有功能。
- 对于现场作业类助手，“必须能说 I don’t know” 是比追求高准确率更务实的安全原则。
- 框架中每步都有时间预算和草图要求，实际面试中需严格把控节奏。

---

## 技术启发与实践价值

- 7 步框架可直接应用于真实 AI 系统设计工作，而非仅限面试，能帮助工程师养成“先业务约束、再技术方案”的习惯。
- 在任何高风险场景（现场作业、医疗、金融等），**先量化错误答案代价**并转化为设计原则，是提升系统可靠性的关键方法。
- 该框架特别适用于 FDE 角色，因为 FDE 工作本质就是把 AI 技术落地到具体业务场景中。
- 值得进一步学习和复现：在准备 AI 面试或实际项目启动时，尝试用这 7 步完整走一遍当前项目。
- 普适性高：适用于 RAG、Agent、文档提取等各类 AI 落地项目；特定于现场技术员场景的部分（如信号差、需 grounding）可根据业务调整。

---

## 相关技术资料

- 作者 Substack 系列：Forward Deployed in 30 Days（后续 Day 2–30 将逐日展开具体设计问题）
- 相关概念：Grounding、Fail Loud、Cost of Wrong Answer、AI System Design Framework
- 作者主页：https://priyankavergadia.substack.com

（注：Steps 2–7 的详细执行、具体数字假设、request path、evals 定义、failure modes 分析及 rollout 计划均在 Substack 付费内容中，建议订阅原文获取完整版本。）