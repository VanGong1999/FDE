# 设计永不引用已删除文档的 RAG 摄入流水线

**英文原标题：** Design a Fresh RAG Ingestion Pipeline (No Deleted Docs) | AI System Design & FDE Interview, Day 6

**整理时间：** 2026-12-13 18:16（北京时间）

**文章发布时间：** 2026-12-06

**作者：** Priyanka Vergadia（@pvergadia）

**文章来源：** X（Twitter）+ Substack（Forward Deployed in 30 Days 系列 Day 6）

**原文链接：**  
- X：https://x.com/pvergadia/status/2129713866544468174  
- Substack：https://priyankavergadia.substack.com/p/design-rag-ingestion-that-never-quotes

**技术标签：** RAG Ingestion, Change Capture, Tombstone, Document Registry, Incremental Indexing, RAG Freshness, AI System Design Interview, Forward Deployed Engineer (FDE), Deleted Document Handling

> **缺失说明：** Substack 全文为付费内容。公开可获取部分仅包含引言、核心短答、常见失败案例，以及完整的 **Step 1: Clarify**。Steps 2–7（numbers、data、request path、evals、failure modes、rollout）以及 one-page sketch 均在付费墙后，无法访问。以下笔记严格基于公开内容整理，不猜测缺失部分。

---

## 文章精华

这篇文章聚焦 RAG 系统上线半年后最常见的生产问题：**文档已删除，但助手仍在引用它**。面试题是“A policy document was deleted yesterday and the assistant still quotes it today. Design ingestion so that can't happen.”

作者核心观点非常明确：**停止按计划全量重建索引，改为实时处理每一次变更**。从每个源系统捕获 edit、delete、rename、move；用稳定 ID 在 document registry 中标识文档；对 delete 先写 tombstone（墓碑），再做后续较慢的工作。Worker 只对变化部分重新 chunk 和 embed，并原子性地切换版本。夜间 reconcile 通过比对源与索引的 ID 列表，捕获那些从未到达的事件。把“从删除到彻底消失”的时间作为核心指标，并设定目标（例如 5 分钟）。

最常见的失败回答是“我每天晚上重新索引一次”或“每小时一次”。这完全没抓住问题本质：爬虫只能发现“存在”的文档，而删除是“不存在”，爬取管道永远不会报告一个已经消失的文件。因此只做 add/update 的流水线会永远保留已删除的内容。

面试官真正想听到的是：删除事件如何到达索引、如何发现那些从未被通知的删除、以及除了索引之外，旧文本还可能存在于哪些地方。

---

## 正文深度整理

### 面试问题

> “A policy document was deleted yesterday and the assistant still quotes it today. Design ingestion so that can't happen.”

这是大多数 RAG 系统上线六个月后的真实状态：Demo 时一次性索引了文档，生产中却全天都有 edit、delete、rename 和 move。假设场景是一家保险公司，3 万员工，内部助手覆盖 200 万文档。

### 短答（核心方案）

- 停止按时间表全量重建索引，改为**事件驱动处理每一次变更**。
- 从每个源系统捕获 edit、delete、rename、move。
- 每个文档用**稳定 ID** 在 document registry 中标识。
- 对 delete **先写 tombstone**，再执行后续较慢的工作。
- Worker 只对变化部分重新 chunk 与 embed，并**一步完成版本切换**。
- 夜间 reconcile：比对源与索引的 ID 列表，捕获漏掉的事件。
- 核心指标：从删除到彻底从索引消失的时间，目标例如 5 分钟。

### 常见失败模式

候选人说“每天晚上重新索引”或“每小时一次”。两者都忽略了问题的根源：

- 爬虫只能发现“当前存在”的文档。
- 删除是一种“缺失”，没有任何爬取动作会主动报告它。
- 只做 add 和 update 的管道会永远保留已删除内容。

面试官等待的是：删除如何进入索引、如何发现“从未被告知”的删除，以及旧文本除了索引还可能存在于哪些地方（缓存、对话历史、已保存答案等）。

注意：Day 2 已讨论过权限同步问题，本文刻意排除权限，只聚焦内容本身。

### Step 1: Clarify（5 分钟）——公开内容中最完整的部分

作者强调问题中两个看起来清晰实则模糊的词：**“deleted”** 和 **“can't”**。

**“Deleted” 至少覆盖四类事件**  
1. 文件被永久删除  
2. 被移入回收站（可恢复数周）  
3. 被归档或取消发布  
4. 被新版本替换，但旧文件仍留在某个文件夹中  

再加上 rename 和 move（对按路径追踪的管道来说，看起来像“删除 + 新建”）。通常客户希望所有这些情况都被覆盖。

**“Can't happen” 需要量化**  
索引永远是源的副本，必然存在延迟。必须把“不能发生”转化为客户同意的目标：  
- 政策在 9:00 被撤回后，助手最晚可以在哪一分钟仍引用它？  
- 假设答案是：删除 5 分钟内消失，编辑 15 分钟内更新。  

两者故意不同：新文档晚出现 15 分钟很少被注意到；但已撤回的政策如果还带着引用被引用，看起来像官方文件，有人会据此行动。

**“Still quotes it” 的范围**  
- 新生成的答案基于旧文本（最明显）  
- 缓存答案  
- 已保存的答案  
- 昨天的对话历史  

后三者即使索引修好了也不会自动消失，需要在后续步骤（Step 6）单独处理。

**范围控制**  
- 权限变更是独立 feed，有自己的规则（Day 2 已覆盖）。  
- 从备份和日志中彻底清除文本属于法律合规项目，V1 明确排除。

**预期追问与回答**  
“旧政策其实没被删除，只是 Version 4 替换了 Version 3，两个文件都还在。这是你的问题吗？”  

是的，且这种情况下永远不会触发 delete 事件。解决方式是**元数据**：由政策库的 owner 为每份政策设置 status 或 effective date，让 retriever 只返回当前生效的版本。如果源系统没有这个字段，客户必须新增，或者指定一个代表“当前”的文件夹。Ingestion 可以把这个信号带入索引，但无法自己发明它。

**面试时建议说出口的一句话**  
“When you say deleted, do you also mean archived, replaced or moved? And after a policy is withdrawn, how many minutes may the assistant keep quoting it?”

作者预告后续关键问题：全量爬取需要多长时间（对比 5 分钟目标）、每个源是否真的会通知删除、以及索引释放后旧文档还可能被从哪些地方读到。这些内容在付费部分。

---

## 技术重点

- **删除是“缺失”，爬虫无法发现缺失**——这是定时全量重建无法解决问题的根本原因。
- **事件驱动 + Tombstone** 是保证删除及时生效的正确模式：先写 tombstone，再做重计算。
- **稳定 Document ID + Registry** 是处理 rename/move 的基础，路径不能作为主键。
- **删除与编辑的 SLA 应分开设定**（删除更严格），因为错误引用已撤回内容的代价更高。
- **“Still quotes it” 不只发生在索引中**，缓存、对话历史、已保存答案都需要单独处理。
- 版本替换（而非真正删除）必须依赖源系统的元数据（status / effective date），Ingestion 无法凭空创造这个信号。

---

## 技术难点

1. **如何可靠捕获“删除”事件**  
   不同源系统对 delete、archive、unpublish、recycle bin 的通知能力差异巨大。部分系统可能根本不发事件。

2. **Tombstone 与后续清理的时序**  
   必须先写 tombstone 让检索立刻失效，再异步做重 chunk / 删除向量等慢操作，否则存在窗口期。

3. **Rename / Move 的正确建模**  
   对按路径追踪的系统，rename 看起来像 delete + create。必须用稳定 ID 才能正确关联。

4. **漏事件的发现与补偿**  
   即使有 change capture，事件仍可能丢失。夜间 ID 列表 reconcile 是必要的安全网。

5. **索引之外的旧文本残留**  
   修好索引后，缓存答案、会话历史、用户保存的回复仍可能继续引用旧内容，需要额外机制处理。

---

## 注意事项与工程经验

- 永远不要把“定时全量重建”当作删除问题的解决方案。
- 删除的 SLA 应显著严于新增/编辑的 SLA。
- Document ID 必须稳定且与路径解耦。
- Tombstone 应优先于任何耗时操作写入。
- 版本替换问题不能靠“等 delete 事件”，必须推动源系统提供 status / effective date。
- V1 应明确排除权限同步和合规级数据擦除，聚焦内容新鲜度。
- 衡量指标要从“索引是否更新”升级为“从源删除到助手不再引用的端到端时间”。

---

## 技术启发与实践价值

- 任何生产 RAG 系统都必须把“删除与更新的及时性”作为一等公民设计，而不是上线后的补丁。
- “爬虫只能发现存在，无法发现缺失”是理解增量摄入必要性的第一性原理。
- Tombstone + 稳定 ID + 夜间 reconcile 的组合，是当前处理大规模文档新鲜度的实用模式。
- 将“删除”和“编辑”的时效要求分开，能更精准地分配工程资源。
- 除了索引本身，还必须系统性地思考答案缓存、对话历史等二次存储中的旧内容清理问题。

---

## 相关技术资料

- 作者系列前序：Day 2（权限列表同步）
- 相关概念：Change Data Capture (CDC)、Tombstone、Document Registry、Incremental Embedding、RAG Freshness
- 作者 Substack 主页：https://priyankavergadia.substack.com

（注：Steps 2–7 的具体数字假设、摄入路径详细设计、评估方法、失败模式深入分析与 rollout 策略均无法从公开内容获取，建议订阅原文获取完整版本。）