# 设计面向 5000 内部服务的 MCP Tool Gateway

**英文原标题：** Design an MCP Tool Gateway for AI Agents (5,000 Services) | AI System Design & FDE Interview, Day 8

**整理时间：** 2026-12-13 17:43（北京时间）

**文章发布时间：** 2026-12-08 / 2026-12-09

**作者：** Priyanka Vergadia（@pvergadia）

**文章来源：** X（Twitter）+ Substack（Forward Deployed in 30 Days 系列 Day 8）

**原文链接：**  
- X：https://x.com/pvergadia/status/2130536604821328056  
- Substack：https://priyankavergadia.substack.com/p/design-a-tool-gateway-between-ai

**技术标签：** MCP Gateway, Tool Gateway, AI Agent Security, Confused Deputy, Tool Discovery, Identity & Access Control, AI System Design Interview, Forward Deployed Engineer (FDE), Enterprise Agent Infrastructure

> **缺失说明：** Substack 全文为付费内容。公开可获取部分仅包含引言、核心短答、常见失败案例，以及完整的 **Step 1: Clarify**。Steps 2–7（numbers、data、request path、evals、failure modes、rollout）以及 one-page sketch 均在付费墙后，无法访问。以下笔记严格基于公开内容整理，不猜测缺失部分。作者另有一篇相关文章《Uber's 5,000-Tool MCP Gateway, Explained》同样为付费内容，仅提供了部分公开摘要。

---

## 文章精华

这篇文章针对 AI System Design / Forward Deployed Engineer 面试中的高频问题：**公司有 5000 个内部服务，如何设计一层让 Agent 安全调用它们的中间层**。这是 MCP（Model Context Protocol）Gateway 的面试精简版。

核心方案是构建一个 **Tool Gateway**，由两部分组成：
1. **Registry**：每个 tool 一条记录，由 owner 主动开启。
2. **Proxy**：处理每一次调用。

Agent 只能搜索 registry 并拉取它真正需要的一两个 tool schema，而不是加载全部工具描述。Proxy 负责校验（用户权限 + Agent 允许的工具 + owner 批准），将用户 token 换成仅对单一服务有效的短时 token，发起调用，裁剪返回结果（去除个人数据并只保留批准字段），并写入审计日志。**Agent 自身不持有任何服务凭证，也永远看不到完整工具目录。**

一句话设计原则：**an agent must never be able to do more than the person it is acting for, and it can't read the whole menu**（Agent 永远不能比它代表的人拥有更多权限，也不能看到完整菜单）。

文章同时指出最常见的失败设计：把所有服务都包装成 tool、把全部描述塞进 prompt、再给 Agent 一个能调用一切的 service account。这不仅会让工具描述体积远超上下文窗口，还会制造经典的 **confused deputy** 问题。

---

## 正文深度整理

### 面试问题

> “The company has 5,000 internal services. Agents need to call them safely. Design the layer in between.”

这是 MCP Gateway 的面试规模版本。MCP 是当前让 Agent 发现并调用工具的通用协议：每个 server 用 name、description 和 JSON schema 描述工具。Uber 已公开分享过将超过 5000 个内部工具放在单一 gateway 后面的实践。几乎每个公司在第二个 Agent 落地时都会撞上这个问题。

### 短答（核心架构）

在 Agent 与服务之间放置 Tool Gateway，包含两个核心组件：

- **Registry**：每个 tool 一条记录，必须有 owner 主动开启（switched it on）。
- **Proxy**：拦截并处理每一次调用。

工作流：
1. Agent 搜索 registry，只获取真正需要的 1–2 个 tool schema。
2. Proxy 校验调用是否同时满足：用户权限、该 Agent 被允许使用该 tool、owner 已批准。
3. 将用户 token 换成仅对目标服务有效的 short-lived token。
4. 发起真实调用。
5. 裁剪返回结果（只保留批准字段 + 去除个人数据）。
6. 写入完整审计记录。

**Agent 不持有服务凭证，也永远看不到完整工具目录。**

### 常见失败模式

候选人通常会：
- 把每个服务都包装成 tool
- 把所有 tool description 全部加载进 prompt
- 给 Agent 一个能调用一切的 service account

后果：
- 工具描述体积约为一个 context window 的 **75 倍**（Step 2 会给出具体数字）
- 任何人只要能和 Agent 对话，就能以 Agent 的权限做任何事（confused deputy 问题）

面试官真正关心的是：
- Agent 如何发现工具
- 调用以谁的权限运行
- 返回内容经过了什么处理

### Step 1: Clarify（5 分钟）——公开内容中最完整的部分

作者强调 Gateway 两边都有人，必须分别澄清。

**三方角色**  
1. **Agent 及其代表的员工**：假设工作日有 10,000 名员工使用 Agent，另有少量无人工附着的后台 Agent。  
2. **Service Owners**：5000 个服务属于数百个团队，这些团队本来并没有要求做这个项目。  
3. **Security & Privacy**：事后必须能回答“谁做了什么，以及模型看到了什么”。

**任务定义**  
让被批准的 Agent 找到正确服务上的正确操作，以正确的人的身份调用，并只拿回它真正需要的数据。

**规模假设**  
- 每个服务平均暴露约 6 个 operation → 约 30,000 个候选 tool  
- 其中 70% 读、30% 写  
- 约 5% 为高风险操作（删除、支付、授权）  
- 大多数服务已有机器可读接口描述（OpenAPI / Protobuf）  
- 公司有统一的员工身份提供商

**错误代价排序**  
- 找不到工具 → 只是重试成本  
- 返回结果过于臃肿 → token 成本  
- **真正昂贵的三类**：  
  1. 以超出用户权限的方式完成调用  
  2. 个人数据进入模型上下文  
  3. 写操作被执行两次，或用户本无意执行的写操作

因此设计精力必须集中在这三类高代价错误上。

**核心规则与 Never 列表**  
一次调用被允许的前提是三者同时同意：
- 用户本身有权执行该操作
- 该 Agent 被允许使用该 tool
- Service Owner 已开启该 tool

Never 列表（在画任何架构前必须写清楚）：
- Agent 永远不持有服务凭证
- Agent 永远不能以超出用户权限的方式行动
- Agent 永远不能调用未经 owner 批准的 tool

**V1 明确排除**  
- 高风险操作
- 外部供应商提供的工具
- 需要跨多个服务原子提交的变更

**预期追问与回答**  
“为什么要做中心化 Gateway？每个团队在自己服务前挂一个 MCP server 不就行了？”

作者回答：可以这样做，但结果是公司会有数百种不同的登录方式、日志规范、工具发现机制，且每个都需要单独安全审查。Gateway 把应该全局一致的部分（identity、policy、audit、discovery）集中起来；Owner 只保留自己最了解的部分（tool definition）。代价是中心团队可能成为瓶颈和单点故障，因此必须做到：注册自服务（self-service）、Proxy 无状态。

**面试时建议说出口的一句话**  
“Before I design anything: when an agent calls a service, whose permissions does that call run under? I’ll assume the user’s, narrowed by what this agent is allowed to use.”

作者预告后续关键问题：完整工具目录占用多少 token（对比单个 context window）、当 40 个服务都有名为 `get_user` 的操作时如何消歧、写操作被发送两次时如何处理。这些内容在付费部分。

---

## 技术重点

- **权限最小化 + 菜单不可见**是设计第一原则：Agent 永远不能比它代表的人拥有更多权限，也不能看到完整工具目录。
- **三方同意机制**（用户权限 + Agent 允许列表 + Owner 开启）是安全调用的硬门槛。
- **Tool Registry + Proxy** 的双组件结构是当前企业级 MCP Gateway 的主流形态。
- **Token 交换**（用户长 token → 单服务短时 token）是防止凭证泄露和权限扩大的关键机制。
- **返回结果裁剪**（字段级 + 去个人数据）同时解决了隐私和 token 成本问题。
- 中心化 Gateway 的价值在于统一 identity、policy、audit、discovery，而不是替代 Owner 对工具本身的定义权。

---

## 技术难点

1. **工具发现与上下文窗口冲突**  
   直接把全部 tool schema 塞进 prompt 在规模下完全不可行（公开内容已指出约为 context window 的 75 倍）。必须依赖搜索 + 按需拉取。

2. **同名工具消歧**  
   当多个服务都有 `get_user` 这类通用操作名时，如何让 Agent 准确找到正确工具，是后续设计的关键点（公开内容仅点出问题）。

3. **Confused Deputy 问题**  
   给 Agent 一个高权限 service account，等于把“谁能让 Agent 做事”的控制权交给了任何能与 Agent 对话的人。

4. **写操作幂等与重复执行**  
   公开内容明确将“写操作被发送两次”列为高代价错误，但具体处理机制在付费部分。

5. **中心化 vs 分布式的权衡**  
   中心 Gateway 带来一致性，但也引入单点故障和潜在瓶颈，需要通过 self-service 注册和无状态 Proxy 来缓解。

---

## 注意事项与工程经验

- 不要把“把所有服务都暴露成 tool”当作默认方案，工具描述体积会迅速失控。
- 永远不要让 Agent 持有长期服务凭证。
- 注册必须做成 self-service，否则中心团队会成为所有业务团队的阻塞点。
- Proxy 应设计为无状态，以降低单点故障影响并方便水平扩展。
- V1 应刻意排除高风险操作、外部工具和跨服务事务，先把核心安全模型跑通。
- 审计日志必须能回答“谁（用户 + Agent）在什么时候用什么权限调用了什么工具，模型实际看到了什么”。

---

## 技术启发与实践价值

- 企业一旦从“第一个 Agent”进入“第二个 Agent”，Tool Gateway 几乎是必然要建设的基础设施，而不是可选项。
- “Agent 永远不能比它代表的人拥有更多权限”这一原则可直接迁移到任何涉及工具调用的 Agent 系统设计中。
- 按需搜索 + 拉取 schema 的模式，比“全量加载工具描述”更符合真实生产约束，也是当前大规模 MCP 实践的共识方向。
- 将 identity、policy、audit、discovery 集中，把 tool definition 留给 Owner，是兼顾安全与组织自治的有效分工方式。
- 相关公开参考：作者本人关于 Uber 5000+ 工具 MCP Gateway 的解析文章（同样建议阅读完整版以获取更多实现细节）。

---

## 相关技术资料

- 作者相关文章：Uber's 5,000-Tool MCP Gateway, Explained（https://priyankavergadia.substack.com/p/ubers-5000-tool-mcp-gateway-explained）
- MCP（Model Context Protocol）：Agent 发现与调用工具的标准协议
- 系列上下文：Day 1 七步回答框架；前一天（Day 7）涉及 coding agent 的 scoped token 设计
- 作者 Substack 主页：https://priyankavergadia.substack.com

（注：Steps 2–7 的具体数字假设、工具目录 token 计算、request path 详细流程、评估方法、失败模式深入分析与 rollout 策略均无法从公开内容获取，建议订阅原文获取完整版本。）