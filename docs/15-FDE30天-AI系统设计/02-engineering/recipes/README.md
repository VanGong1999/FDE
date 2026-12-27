# 30 天 AI 系统设计案例目录

系列共 30 天，目前已发布 25 篇。原作者计划更新至 12 月 30 日，此后仍会继续维护手册。

每篇围绕一道面试题，用[七步法](../seven-step-answer.md)展开解答，并附有按相同步骤实现的[可运行应用](../../apps/README.md)。

已发布的案例均含完整正文。

## 第 1 部分　知识系统

让人们对自己的数据提出问题。

| 天数 | 设计题 | 正文 | 应用 |
|---|---|---|---|
| 01 | [为 8,000 名现场技师设计 HVAC 维修助手](1-knowledge-systems/01-answer-framework/README.md) | [阅读](1-knowledge-systems/01-answer-framework/README.md) | [运行](../../apps/01-answer-framework/README.md) |
| 02 | [为银行的 1,000 万份文档设计权限感知搜索与问答](1-knowledge-systems/02-enterprise-search-permissions/README.md) | [阅读](1-knowledge-systems/02-enterprise-search-permissions/README.md) | [运行](../../apps/02-enterprise-search-permissions/README.md) |
| 03 | [能发放账单抵扣额的电信客服助手](1-knowledge-systems/03-support-assistant-credits/README.md) | [阅读](1-knowledge-systems/03-support-assistant-credits/README.md) | [运行](../../apps/03-support-assistant-credits/README.md) |
| 04 | [每天处理 20 万份理赔文档的提取流水线](1-knowledge-systems/04-document-extraction-review/README.md) | [阅读](1-knowledge-systems/04-document-extraction-review/README.md) | [运行](../../apps/04-document-extraction-review/README.md) |
| 05 | [在 Slack 中用 Text-to-SQL 查询零售销售数据](1-knowledge-systems/05-text-to-sql/README.md) | [阅读](1-knowledge-systems/05-text-to-sql/README.md) | [运行](../../apps/05-text-to-sql/README.md) |
| 06 | [让 RAG 不再引用已删除文档](1-knowledge-systems/06-index-freshness/README.md) | [阅读](1-knowledge-systems/06-index-freshness/README.md) | [运行](../../apps/06-index-freshness/README.md) |

## 第 2 部分　智能体

沙箱、权限、状态以及谁批准什么。

| 天数 | 设计题 | 正文 | 应用 |
|---|---|---|---|
| 07 | [自动修复 CI 失败的编程智能体](2-agents/07-coding-agent-ci/README.md) | [阅读](2-agents/07-coding-agent-ci/README.md) | [运行](../../apps/07-coding-agent-ci/README.md) |
| 08 | [连接智能体与 5,000 个内部服务的工具网关](2-agents/08-tool-gateway/README.md) | [阅读](2-agents/08-tool-gateway/README.md) | [运行](../../apps/08-tool-gateway/README.md) |
| 09 | [核对发票与采购订单的智能体](2-agents/09-durable-agent-workflows/README.md) | [阅读](2-agents/09-durable-agent-workflows/README.md) | [运行](../../apps/09-durable-agent-workflows/README.md) |
| 10 | [为 3,000 名销售人员的助手设计记忆系统](2-agents/10-agent-memory/README.md) | [阅读](2-agents/10-agent-memory/README.md) | [运行](../../apps/10-agent-memory/README.md) |
| 11 | [20 分钟内写出带引文简报的研究助手](2-agents/11-multi-agent-research/README.md) | [阅读](2-agents/11-multi-agent-research/README.md) | [运行](../../apps/11-multi-agent-research/README.md) |
| 12 | [为最高可退款 5,000 美元的智能体设计审批与撤销机制](2-agents/12-refund-approvals-undo/README.md) | [阅读](2-agents/12-refund-approvals-undo/README.md) | [运行](../../apps/12-refund-approvals-undo/README.md) |

## 第 3 部分　推理服务、延迟与成本

网关、GPU、语音延迟和每月账单。

| 天数 | 设计题 | 正文 | 应用 |
|---|---|---|---|
| 13 | [为 40 个团队和 3 家模型供应商设计统一 LLM 网关](3-serving-and-cost/13-llm-gateway/README.md) | [阅读](3-serving-and-cost/13-llm-gateway/README.md) | [运行](../../apps/13-llm-gateway/README.md) |
| 14 | [开放权重模型每秒处理 2,000 个请求需要多少 GPU](3-serving-and-cost/14-gpu-fleet-sizing/README.md) | [阅读](3-serving-and-cost/14-gpu-fleet-sizing/README.md) | [运行](../../apps/14-gpu-fleet-sizing/README.md) |
| 15 | [800 毫秒内响应的诊所电话智能体](3-serving-and-cost/15-voice-agent-latency/README.md) | [阅读](3-serving-and-cost/15-voice-agent-latency/README.md) | [运行](../../apps/15-voice-agent-latency/README.md) |
| 16 | [在不降低质量的前提下将每月 40 万美元的模型 API 费用减半](3-serving-and-cost/16-halving-the-bill/README.md) | [阅读](3-serving-and-cost/16-halving-the-bill/README.md) | [运行](../../apps/16-halving-the-bill/README.md) |
| 17 | [一周内完成 5 亿条商品信息的分类与改写](3-serving-and-cost/17-batch-pipeline/README.md) | [阅读](3-serving-and-cost/17-batch-pipeline/README.md) | [运行](../../apps/17-batch-pipeline/README.md) |
| 18 | [为 1 万家客户提供数据隔离的 SaaS AI 功能](3-serving-and-cost/18-multi-tenant-isolation/README.md) | [阅读](3-serving-and-cost/18-multi-tenant-isolation/README.md) | [运行](../../apps/18-multi-tenant-isolation/README.md) |

## 第 4 部分　评测、安全与治理

证明它有效，并防止它造成伤害。

| 天数 | 设计题 | 正文 | 应用 |
|---|---|---|---|
| 19 | [为每天更新提示词的团队设计评测系统](4-evals-and-safety/19-eval-system/README.md) | [阅读](4-evals-and-safety/19-eval-system/README.md) | [运行](../../apps/19-eval-system/README.md) |
| 20 | [如何证实助手上周表现变差并找出原因](4-evals-and-safety/20-llm-observability/README.md) | [阅读](4-evals-and-safety/20-llm-observability/README.md) | [运行](../../apps/20-llm-observability/README.md) |
| 21 | [为可能收到攻击者来信的邮箱设计 AI 助手](4-evals-and-safety/21-prompt-injection-email/README.md) | [阅读](4-evals-and-safety/21-prompt-injection-email/README.md) | [运行](../../apps/21-prompt-injection-email/README.md) |
| 22 | [根据医患对话安全起草就诊记录](4-evals-and-safety/22-regulated-deployment/README.md) | [阅读](4-evals-and-safety/22-regulated-deployment/README.md) | [运行](../../apps/22-regulated-deployment/README.md) |
| 23 | [哪些 AI 安全补丁需要人工审查](4-evals-and-safety/23-agent-patch-checks/README.md) | [阅读](4-evals-and-safety/23-agent-patch-checks/README.md) | [运行](../../apps/23-agent-patch-checks/README.md) |
| 24 | [将 300 条提示词和 200 万用户迁移到新模型](4-evals-and-safety/24-model-migration/README.md) | [阅读](4-evals-and-safety/24-model-migration/README.md) | [运行](../../apps/24-model-migration/README.md) |

## 第 5 部分　客户现场交付

澄清模糊需求、对接遗留系统、从试点走向生产。

| 天数 | 设计题 | 正文 | 应用 |
|---|---|---|---|
| 25 | [从“我们想用 AI”到一小时内界定银行反欺诈项目范围](5-in-the-field/25-vague-ask-scope/README.md) | [阅读](5-in-the-field/25-vague-ask-scope/README.md) | [运行](../../apps/25-vague-ask-scope/README.md) |
| 26 | 为没有 API 的 25 年老 ERP 系统接入 AI | 预告（12 月 26 日） | 待发布 |
| 27 | 用大模型为 1 亿条招聘信息匹配候选人并排序 | 预告（12 月 27 日） | 待发布 |
| 28 | 按企业规范审查合同，如何选择提示词、RAG 或微调 | 预告（12 月 28 日） | 待发布 |
| 29 | 将 20 人的 AI 试点扩展到六个国家的 8,000 人 | 预告（12 月 29 日） | 待发布 |
| 30 | 为保险公司设计 AI 理赔智能体 | 预告（12 月 30 日） | 待发布 |
