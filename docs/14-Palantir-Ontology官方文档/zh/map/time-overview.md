<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/time-overview/
  原文标题: Documentation | Time > Overview
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 地图中的时间与时态数据

地图提供了一系列功能，用于可视化及处理随时间变化的数据。时态数据有多种形式，每种形式都有不同的使用和可视化方式。

## 地图中可用的基于时间的数据类型

### 时间序列

[时间序列](/docs/foundry/map/time-series/)是随时间变化的测量值。您可以在 Palantir 本体（Ontology）中将时间序列值配置为[时间序列属性](/docs/foundry/time-series/time-series-setup/)。使用时间序列在地图中[设置对象样式](/docs/foundry/map/visualize-objects/#value-based-styling)，并在[时间轴](/docs/foundry/map/time-series/#explore-related-time-series)中查看这些对象。


### 事件

[事件对象](/docs/foundry/map/events/)是带有额外元数据的对象，这些元数据会将对象与特定时间或时间范围关联起来。事件对象可用于[控制地图上对象的不透明度](/docs/foundry/map/visualize-objects/#opacity-styling)，也可在[时间轴](/docs/foundry/map/visualize-timeline/)中进行可视化。


### 轨迹

使用[轨迹](/docs/foundry/map/integrate-objects/#track-objects)来表示位置随时间变化的对象。[轨迹样式选项](/docs/foundry/map/visualize-tracks/)可让您自定义对象位置随时间变化的可视化方式。


## 所选时间与时间范围

地图上显示的所有时态数据均遵循当前所选的时间和时间范围，让您能够查看数据如何随时间变化，并检视过去的特定时间点。

选择 **查看最新** 可打开 **最新数据** 视图，在该视图中，所选时间会自动更新为当前时间。将 **最新数据** 视图与[流式数据](/docs/foundry/building-pipelines/pipeline-types/#streaming)结合使用，即可在地图中可视化实时更新的数据。

您可以在[时间轴](/docs/foundry/map/timeline/)中查看地图所选的时间和时间范围。即使未打开时间轴，所选时间和时间范围也会影响数据在地图上的显示方式。

例如，基于时间的样式颜色会随所选时间而变化。


## 调整所选时间、时间范围和筛选后的时间窗口

使用[时间轴](/docs/foundry/map/timeline/)调整以下内容：

* [所选时间](/docs/foundry/map/timeline/#adjust-the-selected-time)
* [时间范围](/docs/foundry/map/timeline/#adjust-the-time-range)
* [筛选后的时间窗口](/docs/foundry/map/timeline/#filter-the-time-window)
