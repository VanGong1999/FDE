# 设计可发放账单信用的电信客服 LLM Agent（带工具调用与审批限制）

**英文原标题：** Design an LLM Support Agent with Tool Calling (Telecom Credits) | AI System Design & FDE Interview, Day 3

**整理时间：** 2026-12-13 20:20（北京时间）

**文章发布时间：** 2026-12-03 / 2026-12-04

**作者：** Priyanka Vergadia（@pvergadia）

**文章来源：** X（Twitter）+ Substack（Forward Deployed in 30 Days 系列 Day 3）

**原文链接：**  
- X：https://x.com/pvergadia/status/2128668451451375687  
- Substack：https://priyankavergadia.substack.com/p/design-a-telecom-support-assistant

**技术标签：** LLM Agent, Tool Calling, Human-in-the-Loop, Approval Limits, Policy Engine, Intent Router, Customer Support Agent, AI System Design Interview, Forward Deployed Engineer (FDE), Actionable Agent

> **缺失说明：** Substack 全文为付费内容。公开可获取部分仅包含引言、核心短答、常见失败案例，以及完整的 **Step 1: Clarify**。Steps 2–7（numbers、data、request path、evals、failure modes、rollout）以及 one-page sketch 均在付费墙后，无法访问。以下笔记严格基于公开内容整理，不猜测缺失部分。

---

## 文章精华

这篇文章针对 AI System Design / FDE 面试中的关键转折点：**助手从“只回答”变为“可以行动”，并且能真实花费公司的钱**。面试题是为一家拥有 4000 万用户的电信公司设计支持助手，既要回答账单问题，又要能发放信用（credit）。

核心设计原则是：**模型只提出行动建议，代码决定是否执行**。通过意图路由器把对话分流到不同路径（各自拥有有限工具集）；答案必须 grounded 在客户真实账单和书面政策上；发放信用时，模型只指定账单行和原因代码，由策略引擎（policy engine）在账单系统中核查证据、计算金额并应用限额——小额自动通过、中额等待一键人工审批、大额转交人工客服并附带完整上下文。成功指标是 **resolved contacts**（问题真正解决、无需人工、7 天内不再复现），同时用“每千次接触的信用支出”作为护栏，防止助手靠“发钱”刷解决率。

文章指出最常见失败设计：在 RAG 聊天机器人上直接加一个 `issue_credit(account_id, amount)` 工具，并在 system prompt 里写“不要超过 25 美元”。此时模型在选择账户和金额，唯一限制是可被说服的指令。面试官真正关心的是：谁最终决定金额、如何防止重复发放、以及最坏一天的成本是多少。

---

## 正文深度整理

### 面试问题

> “Design a support assistant for a telecom with 40 million subscribers. It should answer billing questions and be able to issue credits.”

客服是许多公司首次让 LLM 执行真实动作的场景，而 credit 是最简单却会真实花钱的动作。

### 短答（核心方案）

构建带工具调用的 LLM Agent，但**模型只提议，代码做决定**：

- 意图路由器（intent router）把对话分流到不同路径，每条路径只暴露少量相关工具。
- 回答必须 grounded 在客户真实账单和书面政策。
- 发放信用时：模型只输出账单行 + 原因代码；策略引擎核查证据、计算金额并执行限额逻辑：
  - 小额 → 自动通过
  - 中额 → 一键人工审批
  - 大额 → 转交人工客服，附带完整上下文
- 成功指标：resolved contacts（问题解决、无人工介入、7 天内不复现）
- 护栏指标：每千次接触的信用支出，与人工客服同类型问题对比

### 常见失败模式

候选人常做：
1. 直接复用 Day 1 的 RAG 聊天机器人
2. 添加 `issue_credit(account_id, amount)` 工具
3. 在 system prompt 写“never give more than $25”

问题：
- 模型同时决定“给谁”和“给多少”
- 限额只是可被绕过的自然语言指令
- 缺少对重复发放、金额计算、最坏成本的硬性控制

### Step 1: Clarify（5 分钟）——公开内容中最完整的部分

作者强调今天必须多问一个问题：**哪些动作可以不经人工直接执行？**

**用户与任务**  
用户是已登录的电信订阅者，通过 App 或网站询问账单。多数问题是“为什么这个月账单高了？”（只需回答）；部分是“我被重复收费了，要退钱”（需要行动）。两者从一开始就应视为不同路径。

**三种错误类型**  
1. 错误回答：误导一个客户  
2. 错误行动：真实移动资金或修改账户，且可能重复  
3. 错误承诺（“已经帮你退了”但实际没做）：可能形成公司需兑现的债务  

因此设计规则是：**模型可提议行动，代码决定是否真正发生**。

**动作空间假设**  
V1 只允许一种写操作：对账单发放 credit。人工客服已有财务设定的限额表（新客服有上限，主管更高），该表是助手限额的起点。套餐变更、取消、分期付款、电话渠道均不在 V1 范围，优先做 App 内聊天。

**成功指标定义**  
业务不关心“发起了多少聊天”，只关心 **resolved contacts**：
- 客户问题被真正解决
- 无需人工客服介入
- 客户在 7 天内任何渠道都没有因同一问题再次联系

这个定义必须提前确认，因为它决定后续日志与评估内容。

**预期追问与回答**  
“客服 VP 要求 70% containment，你接受吗？”  
不作为主指标。Containment 把“客户放弃后第二天打电话”也算作成功，容易通过提高转人工门槛来刷高。应提出 resolved contacts（含 7 天复现检查），并额外报告“每千次接触的信用支出 vs 人工客服同问题分布”，后者能抓住“靠发钱解决问题”的助手。

**面试时建议说出口的一句话**  
“Before I draw anything: which actions may it take alone, and up to what amount? And can we agree that success means the contact is resolved, not that a chat was started?”

作者预告后续重点：信用金额的分布如何决定审批阈值位置、唯一写路径如何进入账单系统、以及“模型告诉客户已退款但实际未执行”这类失败模式。这些内容在付费部分。

---

## 技术重点

- **模型提议 + 代码决策**是可行动 Agent 的核心安全模式，尤其当动作涉及资金时。
- 意图路由器 + 路径级有限工具集，可显著缩小模型可执行的动作空间。
- 信用发放应拆解为“模型指定证据与原因 + 策略引擎计算金额与限额”，而不是让模型直接决定金额。
- 成功指标必须从“对话次数/containment”转向“真正解决 + 不复现”，并用信用支出作为护栏。
- 限额表应继承现有人工客服的财务规则，而不是从零发明。

---

## 技术难点

1. **静默错误承诺**  
   模型告诉客户“已退款”但实际未执行，会形成公司可能需兑现的债务。

2. **金额与限额的最终决定权**  
   必须从模型手中拿走金额计算与最终批准权，交给确定性策略引擎。

3. **重复发放防护**  
   公开内容明确提出“什么阻止同一笔 credit 被付两次”，但具体幂等机制在付费部分。

4. **Containment 指标的误导性**  
   容易通过降低人工可达性刷高，掩盖真实解决率问题。

5. **动作路径与回答路径的严格分离**  
   从一开始就区分“只需解释”和“需要写操作”，避免工具被滥用。

---

## 注意事项与工程经验

- 永远不要把金额上限只写在 system prompt 里，模型可以被说服。
- V1 严格限制为单一写操作（账单 credit），并明确排除套餐变更等复杂动作。
- 成功指标必须提前与业务对齐：resolved contacts + 7 天不复现。
- 信用支出必须作为与解决率并列的护栏指标进行监控。
- 人工审批层级（自动 / 一键 / 转人工）应基于现有财务限额表设计。
- “模型说已执行”与“系统真正执行”必须解耦，且以系统状态为准。

---

## 技术启发与实践价值

- 任何会真实改变账户或花费金钱的 Agent，都必须采用“模型提议 + 确定性代码决策”架构。
- 将复杂工具调用拆解为“模型提供结构化证据 + 策略引擎执行计算与限额”，是降低风险的有效模式，可迁移到退款、优惠券、权限变更等场景。
- 用“resolved + 不复现”替代纯 containment，能更真实反映业务价值，并避免刷指标行为。
- 该问题高度贴近企业首次落地“可行动 Agent”的真实痛点，适合作为 FDE / AI Engineer 面试题，重点考察对资金安全与指标设计的理解。

---

## 相关技术资料

- 作者系列前序：Day 1（7 步回答框架）
- 相关概念：Tool Calling、Policy Engine、Intent Router、Human-in-the-Loop Approval、Resolved Contacts、Credit Spend Guardrail
- 作者 Substack 主页：https://priyankavergadia.substack.com

（注：Steps 2–7 的具体数字假设、信用金额分布、request path 详细设计、评估方法、失败模式深入分析与 rollout 策略均无法从公开内容获取，建议订阅原文获取完整版本。）