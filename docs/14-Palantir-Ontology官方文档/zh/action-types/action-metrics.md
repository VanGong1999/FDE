<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/action-metrics/
  原文标题: Documentation | Action types > Action metrics
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 操作指标

操作指标显示过去 30 天内操作类型的近实时使用情况。您可以在 [本体管理器](/docs/foundry/ontology-manager/overview/) 的操作类型概览页中访问这些指标，也可以在 [Workflow Lineage](/docs/foundry/workflow-lineage/overview/) 中选择指定执行的操作节点进行访问。可用指标包括：

* **成功/失败指标：**通过成功和失败次数监控操作的当前状态。这有助于快速识别问题并支持主动排查，让您能够在失败发生后立即采取措施。
* **P95 时长指标：**跟踪每种操作类型执行时长的第 95 百分位（P95）。该指标突出显示执行时长的较高区间，帮助您发现性能瓶颈并优化工作流，使其持续高效运行。

您还可以访问 [运行历史](/docs/foundry/aip-observability/run-history/)，其中提供了给定操作在过去七天内的执行情况完整视图。详细了解 [本体与 AIP（AI 平台）可观测性能力](/docs/foundry/aip-observability/overview/)。


所有指标均使用 Foundry Telemetry Service (FTS) 提供的最新数据以近实时方式更新。这可确保您获取最新信息，用于监控、调试以及维护操作的运行状况。

您还可以使用 [Observability Chart 控件](/docs/foundry/workshop-widgets/observability-chart/)，在 [Workshop](/docs/foundry/workshop/overview/) 中直接将操作指标嵌入运营应用，以便与工作流的其他部分一同监控资源运行状况。

## 操作失败类型

操作指标无需依赖 [操作日志](/docs/foundry/action-types/action-log/) 即可显示。与操作日志不同，操作指标会跟踪失败。

操作指标可显示多种失败类别，具体如下：

* **无效参数失败：**提交操作时，所带参数在当前操作上下文中无效。
* **规模限制失败：**该操作影响的对象类型数量超过允许的上限（默认通常为 10,000）。
* **身份验证失败：**用户未通过该操作的安全提交条件。
* **副作用失败：**该操作因 Webhook 或副作用配置错误而失败。
* **函数失败：**该操作因底层函数执行失败而失败。此失败模式仅可能发生在基于函数的操作中。
* **面向用户的函数失败：**为该操作提供支持的函数抛出了应向用户显示的错误。此失败模式仅可能发生在基于函数的操作中。
* **冲突失败：**该操作因发生冲突（例如并发修改）而失败。
* **未分类失败：**该操作失败未归入上述任何类别。

## 权限

要查看操作指标，您必须是该操作的 `viewer`。
