<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/configure-events/
  原文标题: Documentation | Events and time series > Configure events
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 配置事件

在 Vertex 中，事件是[对象类型](/docs/foundry/object-link-types/object-types-overview/)]的一种对象，用于表示在一段时间内发生的某件事。例如设备警报、维护窗口或货运延迟。要将对象类型配置为事件，该类型必须包含时间戳属性，用于记录每个事件的开始和结束时间。事件与[时间序列属性](/docs/foundry/time-series/time-series-setup/)]不同，后者用于存储随时间变化的测量值；有关更多信息，请参阅[事件与时间序列](/docs/foundry/vertex/events-overview/)]。

要将对象类型配置为事件，请在 Ontology 管理器中打开其**能力**选项卡，并启用**事件**开关。为**事件开始时间**和**事件结束时间**指定时间戳属性，也可以选择设置**描述**和**关联对象**，然后选择**保存**。

Ontology 管理器会将这些分配保存为事件元数据，并使用主键作为事件标识符。Vertex 会优先使用指定的事件开始时间、结束时间和描述属性，而非对应的旧版类型类。

按事件时间筛选时，必须同时指定开始属性和结束属性。单个事件的结束值可以为空；筛选器会将此类事件视为无结束时间。空值与未配置结束属性的对象类型不同。

## 旧版类型类

没有事件元数据的对象类型仍可使用以下属性类型类。下面的表示法结合了**种类**（`timeseries`）和**名称**值；有关详细信息，请参阅[类型类参考](/docs/foundry/object-link-types/metadata-typeclasses/)]：

| 类型类 | 属性 |
| --- | --- |
| `timeseries.event_id` | 事件标识符，通常为主键。 |
| `timeseries.event_start_time` | 事件开始时的时间戳。 |
| `timeseries.event_end_time` | 事件结束时的时间戳。该属性必须指定，但单个事件的值可以为空。 |
| `timeseries.event_description` | Vertex 的可选字符串描述。 |

使用 Vertex 时，无需移除现有配置。要在 Ontology 管理器中配置或更新这些分配，请使用本页顶部介绍的**事件**能力控件。

## 事件颜色和严重程度

添加 Vertex 类型类以设置事件颜色或严重程度。可以将其放在任意属性上，通常为主键：

* 橙色：`kind`：`vertex`，`name`：`event_intent.warning`
* 红色：`kind`：`vertex`，`name`：`event_intent.danger`
* 蓝色：`kind`：`vertex`，`name`：`event_intent.primary`
* 绿色：`kind`：`vertex`，`name`：`event_intent.success`

您可以在 Ontology 管理器中该事件对象的**能力**选项卡中配置这些类型类，也可以在对象的属性类型类中直接配置。
