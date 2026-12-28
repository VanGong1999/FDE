# 15 FDE 30 天 AI 系统设计

> 译自 Priyanka Vergadia 的 [The FDE Cookbook](https://github.com/priyankavergadia/fde-cookbook/tree/64ff9c8eb627b6f78797033d644c9baa557aa150)。本版含 25 篇完整案例与配套应用，第 26–30 天仅有预告。下文第一人称指原作者。

**如何跻身前 1% 的 FDE？** 通过 30 道 AI 系统设计题和配套应用练习工程能力，同时学习代码教不了你的客户协作技巧。

[![Stars](https://img.shields.io/github/stars/priyankavergadia/fde-cookbook?style=for-the-badge&logo=github&color=D54852)](https://github.com/priyankavergadia/fde-cookbook/stargazers)
![十二月每天都有新案例](https://img.shields.io/badge/new_recipe-daily_in_December-4FB8BF?style=for-the-badge)
![应用无需 API 密钥即可运行](https://img.shields.io/badge/apps-no_API_key_needed-4FB8BF?style=for-the-badge)

[FDE 是什么](01-what-is-an-fde/README.md) · [案例目录](02-engineering/recipes/README.md) · [运行应用](apps/README.md) · [软技能](03-soft-skills/README.md) · [面试准备](04-interview-prep/README.md) · [路线图](05-roadmap/README.md)

⭐ 给原仓库加星，方便在新案例发布后回来查看。

## 关于作者

我是 **Priyanka Vergadia**。我为 GitHub Copilot 组建了以交付成果为目标的前沿部署工程团队，在 Google 和 Microsoft 等科技公司带领直接服务客户的团队近 15 年。这本手册源于这些实践。

**关注我的作品：** [Substack](https://priyankavergadia.substack.com) · [领英](https://www.linkedin.com/in/pvergadia/) · [Instagram](https://www.instagram.com/pvergadia) · [X](https://x.com/pvergadia) · [thecloudgirl.dev](https://thecloudgirl.dev)

<!-- status:start -->
> 原系列计划在 12 月 1–30 日每天发布一道题和一个应用，当前已发布 25 组。我会继续更新这本手册，欢迎关注。
<!-- status:end -->

![是什么造就了前 1% 的 FDE：工程只是冰山一角，五项软技能隐藏在水下](assets/top-1-percent-fde-iceberg.webp)

## 从这里开始

| | |
|---|---|
| 🤔 [**FDE 到底是什么？**](01-what-is-an-fde/README.md) | 角色以及为什么仅靠工程设计还不够 |
| 🛠️ [**第 1 部分：工程**](02-engineering/README.md) | 七步答案和 30 天系列案例 |
| 🤝 [**第 2 部分：软技能**](03-soft-skills/README.md) | 五种技能、CRAZY方法和模板 |
| 🎯 [**面试准备**](04-interview-prep/README.md) | 五轮和四周计划 |
| 🗺️ [**路线图**](05-roadmap/README.md) | 90 天，无论你现在身在何处 |

## 运行第一个应用

在本章目录下运行以下命令。只需 Python 3.9 或更高版本，无需 API 密钥或额外依赖。

```bash
cd apps/01-answer-framework
```

```bash
python3 app.py
```

## 按主题浏览案例

每道面试题都有七步解答，配套应用用代码实现相同的七个步骤。已发布的案例均含完整正文。

<!-- recipes:start -->
### 第 1 部分　知识系统

| 天数 | 设计题 | 正文 | 应用 |
|---|---|---|---|
| 01 | [为 8,000 名现场技师设计 HVAC 维修助手](02-engineering/recipes/1-knowledge-systems/01-answer-framework/README.md) | [阅读](02-engineering/recipes/1-knowledge-systems/01-answer-framework/README.md) | [运行](apps/01-answer-framework/README.md) |
| 02 | [为银行的 1,000 万份文档设计权限感知搜索与问答](02-engineering/recipes/1-knowledge-systems/02-enterprise-search-permissions/README.md) | [阅读](02-engineering/recipes/1-knowledge-systems/02-enterprise-search-permissions/README.md) | [运行](apps/02-enterprise-search-permissions/README.md) |
| 03 | [能发放账单抵扣额的电信客服助手](02-engineering/recipes/1-knowledge-systems/03-support-assistant-credits/README.md) | [阅读](02-engineering/recipes/1-knowledge-systems/03-support-assistant-credits/README.md) | [运行](apps/03-support-assistant-credits/README.md) |
| 04 | [每天处理 20 万份理赔文档的提取流水线](02-engineering/recipes/1-knowledge-systems/04-document-extraction-review/README.md) | [阅读](02-engineering/recipes/1-knowledge-systems/04-document-extraction-review/README.md) | [运行](apps/04-document-extraction-review/README.md) |
| 05 | [在 Slack 中用 Text-to-SQL 查询零售销售数据](02-engineering/recipes/1-knowledge-systems/05-text-to-sql/README.md) | [阅读](02-engineering/recipes/1-knowledge-systems/05-text-to-sql/README.md) | [运行](apps/05-text-to-sql/README.md) |
| 06 | [让 RAG 不再引用已删除文档](02-engineering/recipes/1-knowledge-systems/06-index-freshness/README.md) | [阅读](02-engineering/recipes/1-knowledge-systems/06-index-freshness/README.md) | [运行](apps/06-index-freshness/README.md) |

### 第 2 部分　智能体

| 天数 | 设计题 | 正文 | 应用 |
|---|---|---|---|
| 07 | [自动修复 CI 失败的编程智能体](02-engineering/recipes/2-agents/07-coding-agent-ci/README.md) | [阅读](02-engineering/recipes/2-agents/07-coding-agent-ci/README.md) | [运行](apps/07-coding-agent-ci/README.md) |
| 08 | [连接智能体与 5,000 个内部服务的工具网关](02-engineering/recipes/2-agents/08-tool-gateway/README.md) | [阅读](02-engineering/recipes/2-agents/08-tool-gateway/README.md) | [运行](apps/08-tool-gateway/README.md) |
| 09 | [核对发票与采购订单的智能体](02-engineering/recipes/2-agents/09-durable-agent-workflows/README.md) | [阅读](02-engineering/recipes/2-agents/09-durable-agent-workflows/README.md) | [运行](apps/09-durable-agent-workflows/README.md) |
| 10 | [为 3,000 名销售人员的助手设计记忆系统](02-engineering/recipes/2-agents/10-agent-memory/README.md) | [阅读](02-engineering/recipes/2-agents/10-agent-memory/README.md) | [运行](apps/10-agent-memory/README.md) |
| 11 | [20 分钟内写出带引文简报的研究助手](02-engineering/recipes/2-agents/11-multi-agent-research/README.md) | [阅读](02-engineering/recipes/2-agents/11-multi-agent-research/README.md) | [运行](apps/11-multi-agent-research/README.md) |
| 12 | [为最高可退款 5,000 美元的智能体设计审批与撤销机制](02-engineering/recipes/2-agents/12-refund-approvals-undo/README.md) | [阅读](02-engineering/recipes/2-agents/12-refund-approvals-undo/README.md) | [运行](apps/12-refund-approvals-undo/README.md) |

### 第 3 部分　推理服务、延迟与成本

| 天数 | 设计题 | 正文 | 应用 |
|---|---|---|---|
| 13 | [为 40 个团队和 3 家模型供应商设计统一 LLM 网关](02-engineering/recipes/3-serving-and-cost/13-llm-gateway/README.md) | [阅读](02-engineering/recipes/3-serving-and-cost/13-llm-gateway/README.md) | [运行](apps/13-llm-gateway/README.md) |
| 14 | [开放权重模型每秒处理 2,000 个请求需要多少 GPU](02-engineering/recipes/3-serving-and-cost/14-gpu-fleet-sizing/README.md) | [阅读](02-engineering/recipes/3-serving-and-cost/14-gpu-fleet-sizing/README.md) | [运行](apps/14-gpu-fleet-sizing/README.md) |
| 15 | [800 毫秒内响应的诊所电话智能体](02-engineering/recipes/3-serving-and-cost/15-voice-agent-latency/README.md) | [阅读](02-engineering/recipes/3-serving-and-cost/15-voice-agent-latency/README.md) | [运行](apps/15-voice-agent-latency/README.md) |
| 16 | [在不降低质量的前提下将每月 40 万美元的模型 API 费用减半](02-engineering/recipes/3-serving-and-cost/16-halving-the-bill/README.md) | [阅读](02-engineering/recipes/3-serving-and-cost/16-halving-the-bill/README.md) | [运行](apps/16-halving-the-bill/README.md) |
| 17 | [一周内完成 5 亿条商品信息的分类与改写](02-engineering/recipes/3-serving-and-cost/17-batch-pipeline/README.md) | [阅读](02-engineering/recipes/3-serving-and-cost/17-batch-pipeline/README.md) | [运行](apps/17-batch-pipeline/README.md) |
| 18 | [为 1 万家客户提供数据隔离的 SaaS AI 功能](02-engineering/recipes/3-serving-and-cost/18-multi-tenant-isolation/README.md) | [阅读](02-engineering/recipes/3-serving-and-cost/18-multi-tenant-isolation/README.md) | [运行](apps/18-multi-tenant-isolation/README.md) |

### 第 4 部分　评测、安全与治理

| 天数 | 设计题 | 正文 | 应用 |
|---|---|---|---|
| 19 | [为每天更新提示词的团队设计评测系统](02-engineering/recipes/4-evals-and-safety/19-eval-system/README.md) | [阅读](02-engineering/recipes/4-evals-and-safety/19-eval-system/README.md) | [运行](apps/19-eval-system/README.md) |
| 20 | [如何证实助手上周表现变差并找出原因](02-engineering/recipes/4-evals-and-safety/20-llm-observability/README.md) | [阅读](02-engineering/recipes/4-evals-and-safety/20-llm-observability/README.md) | [运行](apps/20-llm-observability/README.md) |
| 21 | [为可能收到攻击者来信的邮箱设计 AI 助手](02-engineering/recipes/4-evals-and-safety/21-prompt-injection-email/README.md) | [阅读](02-engineering/recipes/4-evals-and-safety/21-prompt-injection-email/README.md) | [运行](apps/21-prompt-injection-email/README.md) |
| 22 | [根据医患对话安全起草就诊记录](02-engineering/recipes/4-evals-and-safety/22-regulated-deployment/README.md) | [阅读](02-engineering/recipes/4-evals-and-safety/22-regulated-deployment/README.md) | [运行](apps/22-regulated-deployment/README.md) |
| 23 | [哪些 AI 安全补丁需要人工审查](02-engineering/recipes/4-evals-and-safety/23-agent-patch-checks/README.md) | [阅读](02-engineering/recipes/4-evals-and-safety/23-agent-patch-checks/README.md) | [运行](apps/23-agent-patch-checks/README.md) |
| 24 | [将 300 条提示词和 200 万用户迁移到新模型](02-engineering/recipes/4-evals-and-safety/24-model-migration/README.md) | [阅读](02-engineering/recipes/4-evals-and-safety/24-model-migration/README.md) | [运行](apps/24-model-migration/README.md) |

### 第 5 部分　客户现场交付

| 天数 | 设计题 | 正文 | 应用 |
|---|---|---|---|
| 25 | [从“我们想用 AI”到一小时内界定银行反欺诈项目范围](02-engineering/recipes/5-in-the-field/25-vague-ask-scope/README.md) | [阅读](02-engineering/recipes/5-in-the-field/25-vague-ask-scope/README.md) | [运行](apps/25-vague-ask-scope/README.md) |
| 26 | 为没有 API 的 25 年老 ERP 系统接入 AI | 预告（12 月 26 日） | 待发布 |
| 27 | 用大模型为 1 亿条招聘信息匹配候选人并排序 | 预告（12 月 27 日） | 待发布 |
| 28 | 按企业规范审查合同，如何选择提示词、RAG 或微调 | 预告（12 月 28 日） | 待发布 |
| 29 | 将 20 人的 AI 试点扩展到六个国家的 8,000 人 | 预告（12 月 29 日） | 待发布 |
| 30 | 为保险公司设计 AI 理赔智能体 | 预告（12 月 30 日） | 待发布 |
<!-- recipes:end -->

## 走得更远

- 🎓 [**前 1% FDE 大师班**](https://maven.com/pvergadia/fde-masterclass?promoCode=LLPEEPS250)：现场练习发现、范围界定和讲故事
- 📬 [**Substack**](https://priyankavergadia.substack.com)：获取每个发布的新案例

- 💬 [**讨论**](https://github.com/priyankavergadia/fde-cookbook/discussions)：分享你对案例的答案，或提出问题
- 🛠️ [**贡献**](CONTRIBUTING.md)：修复错误或改进应用

如果这本手册对你有帮助，欢迎给原仓库加星，方便更多人找到它。
