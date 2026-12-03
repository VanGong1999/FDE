<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/events-overview/
  原文标题: Documentation | Events and time series > Overview
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 事件和时间序列

Vertex 包含一系列功能，旨在帮助你了解组织随时间发生的变化。这些功能可用于分析过去的事件并预测未来的事件，尤其是在结合 Vertex 对[场景](/docs/foundry/vertex/scenarios-overview/)的支持时。

你需要熟悉两种主要的时间数据类型：**事件**和**时间序列**。

* 事件是在本体中通过事件元数据或旧版事件类型类配置的[对象类型](/docs/foundry/object-link-types/object-types-overview/)。通过指定属性标识事件的开始和结束时间。单个事件的结束值可以为空；事件时间过滤会将其视为开放结束。有关属性要求，请参阅[事件配置](/docs/foundry/vertex/configure-events/)。
* [时间序列](/docs/foundry/time-series/time-series-overview/)表示随时间变化的测量值，可以在本体中配置为[时间序列属性](/docs/foundry/time-series/time-series-setup/)。

首先了解如何[配置事件](/docs/foundry/vertex/configure-events/)，然后了解如何在 Vertex 中使用事件和时间序列：

* [探索相关事件](/docs/foundry/vertex/explore-related-events/)
* [探索相关时间序列](/docs/foundry/vertex/explore-time-series/)
* [使用时间选择](/docs/foundry/vertex/use-time-selection/)]
* [配置阈值](/docs/foundry/vertex/configure-thresholds/)]
