# 设计可持久化的发票对账 Agent 工作流

**英文原标题：** Design Durable AI Agent Workflows (Invoice Matching) | AI System Design & FDE Interview, Day 9

**整理时间：** 2026-12-13 17:11（北京时间）

**文章发布时间：** 2026-12-09 / 2026-12-10

**作者：** Priyanka Vergadia（@pvergadia）

**文章来源：** X（Twitter）+ Substack（Forward Deployed in 30 Days 系列 Day 9）

**原文链接：**  
- X：https://x.com/pvergadia/status/2131051366063972583  
- Substack：https://priyankavergadia.substack.com/p/design-an-agent-that-reconciles-invoices

**技术标签：** AI Agent, Durable Workflow, Idempotency, Long-running Agent, Invoice Reconciliation, Three-way Match, AI System Design Interview, Forward Deployed Engineer (FDE), Failure Recovery

> **缺失说明：** Substack 全文为付费内容。公开可获取部分仅包含引言、核心短答、常见失败案例，以及完整的 **Step 1: Clarify**。Steps 2–7（numbers、data、request path、evals、failure modes、rollout）以及 one-page sketch 均在付费墙后，无法访问。以下笔记严格基于公开内容整理，不猜测缺失部分。

---

## 文章精华

这篇文章针对 AI System Design / Forward Deployed Engineer 面试中的经典场景：**设计一个需要运行数小时、会真实移动资金、并触碰多个外部系统的长周期 Agent**（供应商发票与采购订单的三方匹配）。

作者核心观点非常清晰：**把 Agent 放进 Durable Workflow 中**。每个发票对应一个独立 workflow；每一次模型调用和工具调用都是一个 step，结果在进入下一步前必须持久化保存。崩溃后从最后一个已保存 step 恢复，而不是从头开始。所有写操作携带由「发票 + step」构成的 idempotency key，保证重复执行安全。持续失败的发票被 park 给人工，并附带完整历史。

文章一针见血地指出面试中最常见的失败模式：候选人画一个带工具的 agent loop，说“失败就 retry”，但状态只存在内存中。部署重启后，已发出的支付会被重复执行。

核心设计原则只有一句话：**any step may run more than once, so every write has to be safe to repeat**。面试官真正在等的是：Agent 的状态存在哪里，以及什么机制保证写操作可安全重试。

---

## 正文深度整理

### 面试问题

> “Design an agent that reconciles supplier invoices against purchase orders. One run can take hours and touch four systems.”

这里的 reconcile 指的是 Accounts Payable（AP）团队在付款前做的 **三方匹配（three-way match）**：
- Purchase Order：订了什么、什么价格
- Goods Receipt：实际到了什么
- Invoice：供应商开了多少票

这道题重点考察 **durable execution**，而大多数 Agent demo 都会跳过这一部分。

### 短答（核心方案）

把 Agent 放进 durable workflow 中：

- 每个发票拥有自己独立的 workflow
- 每一次 model call 和 tool call 都是一个 step，结果在下一步开始前必须被保存
- 崩溃后从最后一个已保存 step 恢复，而不是重新开始
- 每一个写操作都携带基于「发票 + step」构建的 **idempotency key**，保证即使发送两次也只生效一次
- 失败调用带 backoff 重试
- 反复失败的发票被 park 给 clerk，并附带完整执行历史

### 常见失败模式（面试中最容易踩坑的地方）

候选人通常会：
1. 画一个带四个系统工具的 agent loop
2. 在一个进程里跑今晚的全部发票
3. 说“如果失败就 retry”

结果：运行两小时后，部署导致 worker 重启。Agent 状态只在内存中，整个 run 从第一张发票重新开始，已经发出的支付被再次发送。

### Step 1: Clarify（5 分钟）——公开内容中最完整的部分

作者强调必须先澄清三个关键问题：谁用、任务是什么、错误代价是什么，以及最容易被忽略的 **“什么是一个 run？”**。

**用户与任务**  
用户是 AP clerks 和最终签字的 controller。  
任务：对每张供应商发票，找到对应的 PO 和 goods receipts，判断是否在容差范围内一致，然后决定：批准付款、hold、向供应商提问，或转交 clerk。

**Run 的定义与两个时间尺度**  
假设 run 是 nightly batch：处理当天到达的约 4000 张发票，并在 clerks 早上上班前完成。  
但单张发票可能保持 open 状态数天（等待货物到达、供应商回复或人工审批）。因此存在两个时钟，设计必须同时能在两个时间尺度上承受中断。

**四个系统与写权限**  
- AP inbox（发票进入、向供应商发消息）
- ERP（财务系统 of record：PO、供应商列表、vouchers）
- Warehouse system（goods receipts）
- Payment platform（支付指令）

发票字段抽取属于前一天（Day 4）的话题。

**错误代价排序（Never 列表）**  
- 发票转给 clerk：几乎无新增成本
- 错误匹配：为未到货的商品付款
- **重复支付**：真实资金被打出两次，通常要花数周才能以 credit 形式追回，且属于审计会记录的控制失效

因此 Never 列表很短且严格：
- 绝不对同一张发票支付两次
- 绝不重复 post 同一 voucher
- 绝不在处理到一半时丢失发票跟踪

**V1 范围外**  
- 没有 PO 的发票
- 修改供应商银行信息

**预期追问与回答**  
“Three-way matching 本质上是规则问题，为什么还需要 Agent？”  

作者建议：大部分情况用代码规则处理（精确匹配的干净发票，无需模型调用）。Agent 只处理剩余复杂情况：PO 号缺失或打错、发票按 case 计价而订单按 unit、部分交货、额外运费行等，这些需要搜索与判断。  
无论走规则路径还是 Agent 路径，**durable workflow 都是必须的**，因为两者最终都会执行相同的写操作。

**面试时建议说出口的一句话**  
“Before I design anything: is a run one invoice or the nightly batch, and which of the four systems does the agent write to? I’ll assume any step can run twice and design so that a payment can’t.”

作者还预告：整个答案的转折点将是「worker 在 payment call 发出后、结果保存前死亡」的场景（该场景及后续步骤在付费部分）。

---

## 技术重点

- **Durable Workflow 是长周期、涉及资金的 Agent 的正确形态**：状态必须外置且可恢复，而不是依赖进程内存。
- **“Any step may run more than once” 是第一性设计原则**：所有副作用写操作都必须具备幂等性（idempotency key 基于 invoice + step）。
- **三方匹配并非纯 Agent 问题**：规则路径处理干净 case，Agent 只处理需要判断的例外；但两者共享同一套 durable 写路径。
- **明确 Never 列表并优先于功能设计**：重复支付的代价远高于漏处理一张发票。
- **两个时间尺度必须同时考虑**：nightly batch 的小时级 + 单发票的天级等待。

---

## 技术难点

1. **状态持久化与恢复边界**  
   最危险的点是“支付调用已发出，但结果尚未保存”时发生崩溃。公开内容明确指出这是后续答案的转折案例，但具体处理方式（是否依赖支付平台自身的幂等、如何确认结果等）在付费部分。

2. **幂等键的设计粒度**  
   必须精确到「发票 + 具体 step」，否则重试时仍可能产生重复副作用。

3. **规则路径与 Agent 路径的统一**  
   即使大部分发票走确定性规则，写操作仍需进入同一 durable workflow，否则会出现两套不一致的失败与恢复语义。

4. **长等待（天级）与短运行（小时级）的统一模型**  
   Workflow 既要能高效跑完 nightly 4000 张，也要能安全暂停等待外部事件（货物到达、供应商回复、人工审批）。

---

## 注意事项与工程经验

- 不要把“失败就 retry”简单等同于“从头再跑一遍”。在有副作用的系统中，这几乎必然导致重复支付。
- 状态放在内存中在生产环境不可接受，尤其是涉及资金移动的场景。
- 面试时先花时间澄清 run 的定义、写权限和 Never 列表，比急着画架构图更重要。
- V1 刻意排除无 PO 发票和银行信息变更，体现了良好的范围控制意识。
- 公开内容反复强调：规则路径和 Agent 路径都必须共享 durable 写保障。

---

## 技术启发与实践价值

- 对于任何会真实写外部系统、运行时间超过分钟级、且失败代价高的 Agent，**优先考虑 Durable Execution 框架**（如 Temporal、Inngest、Restate、DBOS 等），而不是简单的 agent loop + 内存状态。
- “假设任何 step 都可能被执行多次”是设计所有有副作用工具的默认心态，应成为 Agent 工程的肌肉记忆。
- 在面试和真实项目中，先定义 Never 列表和错误代价排序，再决定架构，能显著降低后期返工。
- 规则 + Agent 混合是更务实的路径：确定性逻辑处理绝大多数干净 case，模型只介入真正需要判断的例外，同时两者共享同一套可靠的执行与恢复基础设施。

---

## 相关技术资料

- 系列前序相关：Day 4 文档抽取管道（发票字段提取）——作者在文中提及。
- 作者 Substack 主页与系列：https://priyankavergadia.substack.com
- 作者提到的 FDE Cookbook：https://github.com/priyankavergadia/fde-cookbook
- 相关概念（公开内容中直接出现）：Durable Workflow、Idempotency Key、Three-way Match、Long-running Agent。

（注：Steps 2–7 的具体技术细节、数据假设、request path、评估方法、失败模式深入分析与 rollout 策略均无法从公开内容获取，建议订阅原文获取完整版本。）