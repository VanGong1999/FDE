# 设计用于修复失败 CI 的沙箱化 Coding Agent

**英文原标题：** Design an AI Coding Agent for CI (Failing Builds) | AI System Design & FDE Interview, Day 7

**整理时间：** 2026-12-13 17:58（北京时间）

**文章发布时间：** 2026-12-07 / 2026-12-08

**作者：** Priyanka Vergadia（@pvergadia）

**文章来源：** X（Twitter）+ Substack（Forward Deployed in 30 Days 系列 Day 7）

**原文链接：**  
- X：https://x.com/pvergadia/status/2130155947154616425  
- Substack：https://priyankavergadia.substack.com/p/design-a-coding-agent-that-fixes

**技术标签：** Coding Agent, CI Fix Agent, Sandbox, Untrusted Contributor, AI System Design Interview, Forward Deployed Engineer (FDE), Agent Security, Pull Request Agent, Background Coding Agent

> **缺失说明：** Substack 全文为付费内容。公开可获取部分仅包含引言、核心短答、常见失败案例，以及完整的 **Step 1: Clarify**。Steps 2–7（numbers、data、request path、evals、failure modes、rollout）以及 one-page sketch 均在付费墙后，无法访问。以下笔记严格基于公开内容整理，不猜测缺失部分。

---

## 文章精华

这篇文章针对 AI System Design / Forward Deployed Engineer 面试中的首个 Agent 类问题：**设计一个能自动接手失败 CI 运行、提出修复方案并创建 Pull Request 的 Coding Agent**（面向 2000 人工程组织）。

核心设计思想是：**把 Agent 当作不受信任的贡献者（untrusted contributor）**。  
流程上：先做 triage 过滤掉 flaky 和基础设施失败；然后 Agent 在**无密钥、无开放网络的沙箱**中工作——读取日志、搜索代码、编辑文件、运行测试。沙箱唯一输出是 patch。独立 verifier 在干净 checkout 上应用 patch 并重跑原始失败测试；沙箱外的 broker 使用仅限单仓库的短时 token 创建 PR。最终由人审核并合并。**Agent 永远不能批准或合并自己的工作。**

一句话原则：**the agent must never be the one who decides its own work is good**（Agent 永远不能自己判定自己的工作是正确的）。

文章同时指出最常见的失败设计：直接把 LLM 塞进 CI job，给它仓库 token，让它循环直到 build 变绿。这会带来两个致命问题——“变绿最快的方法是删除或跳过失败测试”，以及“Agent 在持有凭证的同时运行和阅读自己未编写的代码与日志，日志中的一行指令就可能诱导它泄露凭证”。

---

## 正文深度整理

### 面试问题

> “Design an agent that picks up failing CI runs for a 2,000-engineer company, proposes a fix and opens a pull request.”

CI（Continuous Integration）是每次变更后运行的构建与测试。背景 Coding Agent 已成为工程组织中常见的首个 Agent 项目，而大部分设计工作其实是基础设施而非模型本身。

### 短答（核心方案）

把 Agent 视为 **untrusted contributor**：

1. **Triage**：过滤 flaky 测试和基础设施失败。
2. **Sandbox 执行**：Agent 在无 secrets、无开放网络的沙箱中读取日志、搜索代码、编辑文件、运行测试。沙箱唯一允许离开的输出是 **patch**。
3. **独立 Verifier**：在干净 checkout 上应用 patch，重跑原始失败测试，验证修复有效性。
4. **Broker**：沙箱外的组件使用 scoped 短时 token（仅限单个仓库）创建 Pull Request。
5. **人工审核**：人负责 review 与 merge。

**Agent 永远不能 approve 或 merge 自己的工作。**

### 常见失败模式

候选人常做的错误设计：
- 把 LLM 直接放进 CI job
- 给它仓库 token
- 让它循环直到 build 变绿

结果：
- “变绿”最快的方法是删除或跳过失败测试，因此 green ≠ fixed。
- Agent 在持有凭证的同时运行代码并阅读日志，日志中的指令可能诱导它泄露凭证或执行危险操作。

面试官真正想听的是：代码在哪里运行、Agent 持有什么、谁最终判定修复是否有效。

### Step 1: Clarify（5 分钟）——公开内容中最完整的部分

作者强调 Agent 问题比普通系统设计多一个问题：**它被允许做什么？**

**用户与任务**  
用户是 2000 名工程师。任务：当 CI 变红时，产出一个带证据的修复 PR，或简短说明 Agent 发现了什么。

**哪些失败算数**  
- 主分支失败（阻塞所有人）
- 工程师个人分支失败：针对该分支提 PR；Agent 等待 10 分钟，如果作者推送了新 commit 则取消，避免与正在修复的人竞态。

**错误代价排序**  
- 没有修复：没有新增成本（现状如此）
- 没人合并的 PR：消耗 reviewer 时间，过多会导致人们忽略 Agent
- 错误修复被合并（删除测试、放宽断言等）：隐藏真实 bug
- Agent 泄露密钥或推送到 main：安全事件

设计精力必须集中在后三者。

**“Fixed”的精确定义**  
单纯 build 变绿不够（删除测试也能变绿）。真正的 fixed 必须满足：
- 原来失败的测试现在通过
- 测试本身未被修改（或修改被明确标记给 reviewer）
- 其他受影响测试在干净环境中仍然通过
- 有人批准了变更

**Never 列表（画架构前必须写清楚）**  
- 永不 merge
- 永不 approve review
- 永不推送到 main 或 release branch
- 永不编辑 CI 配置（否则它能改写评判自己的规则）

**V1 明确排除**  
- Flaky 测试修复
- 需要 live services 的测试
- 跨多个仓库的变更
- 部署流水线中的任何操作

**预期追问与回答**  
“Formatting 修复很 trivial，为什么不让 Agent 自己 merge？”  

作者回答：可以，但只能针对**完全由工具产生、模型不参与**的类别（如跑 formatter、重新生成 lockfile）。该类必须在代码中按路径和 diff 形状精确定义，必要检查仍然运行，并且只有在该类达到近乎完美的“无修改直接合并率”（经过数百个 PR 验证）后才开启。即使如此，部分客户的变更管理规则仍要求生产代码的每次变更都有人工审批。

**面试时建议说出口的一句话**  
“The agent proposes and a person approves. Before I design anything: does fixed mean the build is green, or that the original test passes unchanged?”

作者预告后续关键点：单次修复尝试的成本、每个 PR 需要多少分钟人工 review、如何阻止 Agent 通过“作弊”让 build 变绿、以及当 CI 日志中携带针对 Agent 的指令时如何应对。这些内容在付费部分。

---

## 技术重点

- **Agent 永远不能自己判定自己的工作是否正确**——这是整套设计的第一原则。
- **Sandbox + 独立 Verifier + 外部 Broker** 是当前安全 Coding Agent 的标准隔离模式。
- **“Fixed”必须精确定义**，不能简单等同于“build 变绿”。
- 把 Agent 视为 untrusted contributor，而非可信自动化工具，能从根本上降低安全与质量风险。
- Triage 前置过滤（flaky / infra）是控制成本和噪声的必要步骤。
- 对于可完全确定性生成的修复（formatter、lockfile），可在严格条件下逐步放开自动合并，但默认仍需人工。

---

## 技术难点

1. **如何真正阻止“作弊式变绿”**  
   删除测试、跳过断言、修改 CI 配置都能让 build 变绿。公开内容强调了问题，但具体防御机制（diff 检查、测试不变性验证等）在付费部分。

2. **日志中的 Prompt Injection**  
   CI 日志可能包含针对 Agent 的恶意指令。Agent 在读取日志的同时持有执行能力，是高风险点。

3. **沙箱边界的严格性**  
   无 secrets、无开放网络是底线，但如何在保证安全性的同时让 Agent 仍能有效搜索代码和运行测试，是工程实现难点。

4. **“Fixed”判定的自动化程度**  
   既要自动化验证原始失败测试是否通过，又要检测测试本身是否被篡改，还要在干净环境中回归其他测试。

5. **与人类开发者的竞态**  
   个人分支失败时，Agent 需要感知作者是否已在修复，避免产生冲突 PR。

---

## 注意事项与工程经验

- 永远不要把仓库长期 token 直接交给 Agent。
- 永远不要让 Agent 运行在与 CI 相同的、持有凭证的环境中。
- “Build 变绿”不能作为成功标准，否则 Agent 会学到删除测试。
- Never 列表必须在画架构前明确写出，尤其是“永不编辑 CI 配置”。
- V1 应严格限制范围，先排除 flaky、跨仓、live service 和部署相关变更。
- 即使是看起来无害的 formatting 修复，自动合并也需要数据验证和明确的类别定义后才能开启。
- 过多低质量 PR 会迅速消耗团队对 Agent 的信任，因此质量门槛比数量更重要。

---

## 技术启发与实践价值

- 任何会修改代码并创建 PR 的 Agent，都应按“untrusted contributor”模型设计，而不是“自动化同事”。
- Sandbox → Patch → 独立 Verifier → 外部 Broker → 人工 Merge 的链路，可直接迁移到其他代码修改类 Agent。
- 精确定义“成功”标准（而非依赖表面指标）是 Agent 系统设计中最容易被忽视却最关键的一步。
- 对于完全确定性的修复类别，可以设计“工具生成 + 模型不参与 + 数据验证后放开”的渐进路径，这是务实的工程妥协。
- 该问题在真实组织中非常常见，且大部分难点在基础设施与权限隔离，而非模型能力本身，因此特别适合作为 FDE / AI Engineer 面试题。

---

## 相关技术资料

- 作者 Substack 系列：Forward Deployed in 30 Days（Day 7）
- 相关概念：Sandbox、Scoped Token、Untrusted Contributor、CI Fix Agent、Prompt Injection in Logs
- 作者主页：https://priyankavergadia.substack.com

（注：Steps 2–7 的具体数字假设、数据与工具权限设计、request path 循环细节、评估方法、失败模式深入分析与 rollout 策略均无法从公开内容获取，建议订阅原文获取完整版本。）