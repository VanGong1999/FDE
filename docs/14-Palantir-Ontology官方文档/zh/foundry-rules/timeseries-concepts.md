<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/timeseries-concepts/
  原文标题: Documentation | Time series > Time series rules [Sunset]
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 时间序列规则 \[弃用\]

:::callout{theme="warning" title="弃用"}
Foundry 规则中的时间序列能力正处于[弃用](/docs/foundry/platform-overview/development-life-cycle/)阶段]，并将在未来某个日期被正式弃用。目前仍提供完整支持。如果有任何新的时间序列规则需求，我们建议将工作流迁移至[时间序列警报自动化](/docs/foundry/time-series/alerting-overview/)]。
:::

除了对数据集和对象进行操作外，Foundry 规则还允许用户管理使用时间序列数据的规则。借助 Foundry 规则，用户可以编写规则来识别数据中值得关注的时间段。这些时间区间由 Foundry 规则以行的形式输出，可在下游用于警报或其他用例。Foundry 规则目前支持转换现有时间序列，例如使用聚合、公式和导数，也支持根据多个条件识别区间。

Foundry 规则构建于 Foundry 的[时间序列](/docs/foundry/time-series/time-series-overview/)]能力之上，并支持[时间序列属性](/docs/foundry/time-series/time-series-concepts-glossary/#time-series-property-tsp)]和度量值。

要将时间序列与 Foundry 规则结合使用，请遵循[部署说明](/docs/foundry/foundry-rules/deploy-timeseries-foundry-rules/)]。

## 时间序列面板

规则可以包含 Foundry 规则的标准[逻辑](/docs/foundry/foundry-rules/rule-logic/)]，以及两种类型的时间序列面板：**Add Timeseries** 和 **Timeseries Search**。

### Add Timeseries 面板

Add Timeseries 面板以一个时间序列为输入，并生成修改后的时间序列，供后续面板使用。转换后的时间序列通过名称 ](/docs/foundry/time-series/alerting-overview/) 和操作 ](/docs/foundry/time-series/time-series-overview/) 定义，并为该操作提供必要的配置。例如，下图所示的面板会添加一个新的时间序列 `$baseline`，该序列通过 1000 天的滚动聚合创建。可以使用‘预览时间序列’按钮 ](/docs/foundry/time-series/time-series-concepts-glossary/#time-series-property-tsp) 预览生成的时间序列。


### Timeseries Search 面板

Timeseries Search 面板根据指定条件，为输入集中的每个对象生成时间区间。条件既可以引用与原始根对象相链接的时间序列，也可以引用之前由 **Add Timeseries** 面板创建的任何时间序列。对象上已有的度量值以 `@` 为前缀，而作为规则一部分添加的任何时间序列则以 `$` 为前缀。还可以使用‘预览区间’按钮预览与条件匹配的区间。

对于输入中的每个根对象，输出数据集中都会存在一组匹配的区间；这些区间通过一系列列来表示，列中包含区间数据：开始时间、结束时间和持续时间。
