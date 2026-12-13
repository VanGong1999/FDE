# 设计带权限感知的企业级 RAG 搜索系统（银行 1000 万内部文档）

**英文原标题：** Design Permission-Aware RAG for Enterprise Search (10M Documents) | AI System Design & FDE Interview, Day 2

**整理时间：** 2026-12-13 20:35（北京时间）

**文章发布时间：** 2026-12-03

**作者：** Priyanka Vergadia（@pvergadia）

**文章来源：** X（Twitter）+ Substack（Forward Deployed in 30 Days 系列 Day 2）

**原文链接：**  
- X：https://x.com/pvergadia/status/2128517545393086651  
- Substack：https://priyankavergadia.substack.com/p/design-search-and-q-and-a-over-10

**技术标签：** Permission-Aware RAG, ACL Synchronization, Enterprise Search, Access Control, Fail Closed, Metadata Filtering, AI System Design Interview, Forward Deployed Engineer (FDE)

> **缺失说明：** Substack 全文为付费内容。公开可获取部分主要为引言、核心短答、常见失败案例，以及完整的 **Step 1: Clarify**。Steps 2–7（numbers、data、request path、evals、failure modes、rollout）以及 one-page sketch 均在付费墙后，无法访问。以下笔记严格基于公开 X 内容整理，不猜测缺失部分。

---

## 文章精华

这篇文章是 Forward Deployed in 30 Days 系列 Day 2，聚焦企业级 RAG 最核心的生产难题：**在 5 万员工、1000 万内部文档的银行环境中实现权限感知搜索**，确保用户绝不会看到自己无权访问的文档内容。

作者核心观点明确：**权限必须在代码层面强制执行，而非依赖 prompt 指令**。从源系统复制文档 ACL 作为索引元数据并保持同步；查询时从身份提供商展开用户组并在搜索阶段进行过滤；最终返回给 LLM 前再次对候选文档向源系统 recheck。系统采用 fail closed 策略：不确定时直接排除文档，且不泄露受限文档的存在性。

文章指出最常见的失败模式是：在标准 RAG 流程上加一条 system prompt“只使用该用户有权查看的文档”。此时受限文本已进入上下文窗口，模型仍可能引用或改写内容。面试官真正等待听到的是：ACL 从哪里来、过滤在 request path 的哪一步执行、以及如何证明没有泄漏。

这篇文章值得阅读，因为它把权限问题从“事后 prompt 补救”提升为“架构第一原则”，清晰展示了在银行、金融机构等高合规场景下，**泄漏代价远高于错误答案**，必须从设计源头就 fail closed。

---

## 正文深度整理

### 面试问题

> “Design search and Q&A over 10 million internal documents for a 50,000-person bank. Nobody may see an answer built from a document they can't open.”

这是许多大客户落地企业搜索时的首个真实项目：文档和访问规则都已存在，新系统不能削弱原有权限控制。

### 短答（核心方案）

构建 **permission-aware RAG**：

- 从每个源系统复制文档的访问控制列表（ACL）到搜索索引，作为元数据，并持续保持同步。
- 查询时，从身份提供商展开当前用户的组（groups），并将其作为过滤条件应用于搜索阶段。
- 最终返回给 LLM 前的候选文档，再次向源系统 recheck 权限。
- 所有权限检查都在代码中强制执行，**绝不依赖 prompt 指令**。

### 常见失败模式

候选人通常：
- 画出标准 RAG 流水线（retriever + LLM）
- 当面试官问到权限时，在 system prompt 中加一句“only use documents this user is allowed to see”

问题在于：此时受限文档的内容已经进入 context window，模型仍可能直接引用或改写，从而造成泄漏。面试官等待听到的是权限过滤在 request path 中的具体位置、ACL 的来源，以及如何证明系统不会泄漏信息。

### Step 1: Clarify（5 分钟）——公开内容中最完整的部分

作者强调权限感知 RAG 的设计必须从“泄漏代价”这一核心约束开始。

**用户与任务**  
用户是银行 5 万名员工（分支行职员、投资银行家、合规官等）。任务是用自然语言提问（如“关于客户礼品的政策是什么？”），得到简短答案并附带来源文档链接。

**两种错误类型及代价排序**  
1. 错误答案：可以通过引用文档让用户自行核查，代价相对可控。  
2. 泄漏答案：基于用户无权访问的文档生成正确答案。在银行环境中，这可能导致交易员获知投行正在处理的交易信息，或经理查看他人 HR 文件，属于监管级问题。

因此核心设计规则是：**当系统不确定用户是否有权查看某文档时，必须排除该文档（fail closed）**。第二个推导规则是：系统不得透露受限文档的存在（“无结果”在有文档但无权限和完全无文档时表现一致）。

**进一步澄清的问题**  
- 源系统的权限今天是否可信？  
- 权限移除后需在多长时间内生效？  

假设答案为“基本可信”和“几分钟内”。明确 V1 范围外：邮件、聊天记录、面向客户的系统可暂不考虑。

**预期追问与回答**  
“结果是否至少应该显示受限文档存在，并提供申请访问按钮？”  
默认不应显示。在银行等高敏感环境中，文档的存在本身就是信息（例如以收购目标命名的 deal room 会泄露交易信息）。可按源系统设置：wiki 等低风险源开启，deal room 和 HR 文件关闭。

**面试时建议说出口的一句话**  
“If I have to choose between showing no answer and showing an answer from a document this person can't open, I'll show no answer. Is that the right priority for you?”

作者强调 Step 3（data）在今天比 Day 1 更重要，并预告后续步骤（2-7）及 one-page sketch 在 Substack 付费内容中。

---

## 技术重点

- **Fail closed 是权限感知 RAG 的第一原则**：不确定时直接排除，而非尝试让模型遵守 prompt。
- **ACL 作为元数据同步 + 查询时过滤 + 最终 recheck** 是三层防御，确保受限内容永不进入 LLM 上下文。
- 权限检查必须在代码中硬执行，不能放在 prompt 里（prompt 可被绕过，且内容已泄漏）。
- 系统不得通过任何方式暗示受限文档的存在，避免间接信息泄漏。
- 泄漏代价远高于错误答案，这一认知直接决定了整个架构的保守性。

---

## 技术难点

1. **ACL 同步的实时性与准确性**  
   源系统权限变更后需在几分钟内反映到索引，延迟可能导致短暂泄漏窗口。

2. **用户组展开与过滤性能**  
   50,000 人规模下，用户可能属于大量 group，如何高效展开并在向量搜索或关键词搜索阶段应用过滤，是性能瓶颈。

3. **“存在即信息”问题**  
   是否显示受限文档的存在本身需要权衡，不同源系统敏感度不同。

4. **Prompt  vs 代码执行权限**  
   传统做法把权限交给模型判断，容易失效；代码强制执行则要求检索阶段就完成过滤。

5. **Fail closed 的用户体验影响**  
   频繁“无结果”可能降低用户信任，但优先于安全。

---

## 注意事项与工程经验

- 永远不要把权限规则写进 system prompt，受限内容一旦进入上下文就已泄漏。
- ACL 同步必须是生产级可靠机制，而非事后补丁。
- V1 应聚焦核心内部文档，明确排除邮件、聊天等高动态内容。
- “无结果”文案需保持中性，避免暗示文档是否存在。
- 不同源系统的敏感度不同，可配置是否显示“申请访问”按钮。
- 权限可信度假设需在 Step 1 明确确认，作为后续设计的输入。

---

## 技术启发与实践价值

- 在任何企业级 RAG 项目中，**权限感知必须从架构层面设计**，而非事后添加，这是从 Demo 到生产的关键分水岭。
- “Fail closed + 代码强制”原则可直接迁移到金融、医疗、政府等高合规场景的搜索与 Agent 系统。
- ACL 元数据同步 + 查询时过滤 + 最终 recheck 的三层模式，是当前企业 RAG 权限控制的实用参考架构。
- 该问题在 FDE 面试中出现频率极高，能有效考察候选人对安全约束的优先级理解和系统设计能力。
- 后续可探索的方向包括：动态权限缓存、分布式 ACL 同步机制、以及与零信任架构的结合。

---

## 相关技术资料

- 作者系列前序：Day 1（7 步回答框架）
- 相关概念：Permission-Aware RAG、ACL Metadata、Fail Closed、Group Expansion Filtering、Access Control in Vector Search
- 作者 Substack 主页：https://priyankavergadia.substack.com

（注：Steps 2–7 的具体数字假设、数据模型、request path 详细流程、评估方法、失败模式深入分析与 rollout 策略均无法从公开内容获取，建议订阅原文获取完整版本。）