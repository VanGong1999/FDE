<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/timeline/
  原文标题: Documentation | Time > Timeline
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 时间线

您可以使用时间线查看基于时间的数据，也可以配置时间窗口和[所选时间](/docs/foundry/map/time-overview/#adjust-the-selected-time-time-range-and-filtered-time-window)。您可以设置[所选时间和时间范围](/docs/foundry/map/time-overview/#selected-time-and-time-range)，进一步检查对象的基于时间的属性，并筛选出给定时间范围内的特定对象。


时间线可用于查看[事件](#events)，例如[事件对象](/docs/foundry/map/events/#event-objects)和[时间线几何图形](/docs/foundry/map/events/#timeline-geometries)、[轨迹导航点](#track-breadcrumbs)以及[时间序列](#time-series-beta)。

即使未打开时间线，时间线的时间范围和[所选时间](/docs/foundry/map/time-overview/#selected-time-and-time-range)仍可能影响地图上可见的任何基于时间的数据。

## 基本控件

### 打开并启用时间线

在地图画布左下角选择 **时间线**，以显示或隐藏时间线。


在 [Workshop（低代码应用构建器）](/docs/foundry/workshop/overview/)中使用[地图小组件](/docs/foundry/workshop-widgets/map/)嵌入地图时，可以配置时间线默认打开。


### 调整所选时间

游标在时间线上的位置表示地图的[所选时间](/docs/foundry/map/time-overview/#selected-time-and-time-range)。您可以通过以下方式调整所选时间：

* 双击或右键单击时间线。
* 将游标拖动到新位置。
* 选择时间线标头中间的日期或时间戳，以显示日期和时间选择器。


如需为游标设置更精确的日期，可以点击游标表单，输入具体的日期和时间。


选择 **查看最新**，将所选时间设为当前时间。在 **最新数据** 视图中，所选时间会自动更新以与当前时间保持一致。将 **最新数据** 模式与[流式数据](/docs/foundry/building-pipelines/pipeline-types/#streaming)结合使用，即可在地图上可视化实时更新的数据。

:::callout{theme="neutral"}
使用日期和时间选择器时，您只能选择位于对象图层当前时间范围内的时间。
:::

您可以[在 Control Panel 中为所有地图配置时间序列在 **查看最新** 模式下的默认时间选择和轮询间隔](/docs/foundry/map/control-panel/)。此外，您可以在设置面板中配置[每张地图的轮询间隔、时区和时间格式](/docs/foundry/map/settings/#polling-interval)。

### 调整时间范围

您既可以在时间线右上方的标头中查看[时间范围](/docs/foundry/map/time-overview/#selected-time-and-time-range)，也可以从时间线视图的开始时间和结束时间查看该范围。您可以使用鼠标或触控板，按照以下说明调整时间范围。

滚动控件：

* 使用鼠标滚轮在时间线上放大或缩小，并在滚动前按 `Cmd` (macOS)/`Ctrl` (Windows)，以平移时间范围。
* 使用触控板在时间线上垂直滑动或捏合，以放大或缩小。

在时间线标头右上角的工具栏中选择 **时间范围**，为时间线输入具体的日期和时间范围。


要根据时间线中的数据自动确定时间窗口，请选择标有双向箭头的 **缩放至适应** 按钮。


### 筛选时间窗口

您可以通过以下方式筛选地图上的事件：

* 按住 `Shift`，在时间线中选择一个点，然后在时间线上拖动光标，创建时间筛选窗口。
* 使用时间线控制栏中的 **时间筛选** 按钮。


地图画布顶部也提供 **时间筛选**。地图上符合筛选条件的对象完全不透明，而不符合时间筛选条件的对象则淡化显示。


### 时间线回放

您可以使用播放按钮 (⏵) 让时间游标自动移动；也可以通过速度预设（1x、2x、5x、10x、100x 等）调整回放速度。


游标会自动循环浏览时间线上的时间窗口；如果存在时间筛选，则循环浏览该筛选范围。


### 展开时间线

时间线折叠时，添加到时间线的数据不可见。但您仍可更改时间范围、筛选后的时间窗口和[选定时间](/docs/foundry/map/time-overview/#selected-time-and-time-range)。

若要在时间线上为每种对象类型分别显示一行，请选择时间线控制栏中的 **展开** ()。

## 将数据添加到时间线

添加到时间线的所有数据都会按对象类型分组。

### 事件

#### 事件对象

[事件对象](/docs/foundry/map/events/#event-objects)会自动向时间线添加一个事件图层。


#### 时间线几何图形

若要在时间线上显示新的时间线事件几何图形图层，请从 **图层** 面板添加[时间线几何图形](/docs/foundry/map/visualize-timeline/)]。[详细了解如何为时间线几何图形应用自定义样式。](/docs/foundry/map/visualize-timeline/#styling)


### 轨迹路径节点

带有轨迹路径节点几何图形的轨迹也会根据[时间范围](#adjust-the-time-range)和地图视口呈现在时间线上。

通过将选定时间移至其他点，可以播放对象沿其轨迹移动的路径。

若要在时间线上呈现新的轨迹路径节点图层，请从 **图层** 面板添加[轨迹路径节点几何图形](/docs/foundry/map/visualize-tracks/#track-breadcrumbs)]。


将轨迹路径节点图层添加到时间线后，可以从时间线图例中该图层的条目访问更多时间线几何图形操作，例如在 **图层** 面板中[进一步设置样式](/docs/foundry/map/visualize-tracks/#styling)]。

### 时间序列 \[Beta]

请查看[时间序列文档](/docs/foundry/map/time-series/#interact-with-time-series-in-the-timeline-beta)，了解如何在地图的时间线中添加和配置时间序列。

## 常见问题

### 对于大型对象集，基于时间的数据会显示在地图或时间线上吗？

如果您添加大型对象集（对象数量超过 1,000 个），地图将自动通过[基于图块的加载](/docs/foundry/map/objects-loading-methods/)加载地图上的对象。

在基于图块的加载模式下，将无法使用时间线事件、基于时间的样式设置和[筛选时间窗口](#filter-the-time-window)。要解决此问题，请切换到**基于对象**的加载模式。为提升性能，此操作还可能需要减少对象数量。

### 为什么我在地图上看不到时间序列样式？

如果看不到基于时间序列属性的样式设置，说明地图无法从时间属性中推导颜色。请确认[所选时间](/docs/foundry/map/time-overview/#selected-time-and-time-range)]包含您的数据。

### 为什么我在地图上看不到对象的基于时间的透明度？

选择一个当前不可见的具体对象，检查该对象的时间戳或日期属性是否与[所选时间](/docs/foundry/map/time-overview/#selected-time-and-time-range)]一致。
您只能对[事件对象](/docs/foundry/map/events/#use-event-objects-for-styling)]配置基于时间的对象透明度。

### 为什么我在地图上看不到任何轨迹点？

带有轨迹点几何的轨迹也会根据[时间范围](#adjust-the-time-range)在时间线上呈现。

### 为什么我在时间线上看不到任何基于时间的数据？

如果时间线上没有任何可见内容，请使用 **缩放以适配** 按钮，在时间线的 **时间范围**内显示地图上的时间事件。

时间线可见后，会显示用于表示对象时间属性的线条。


此外，时间线还会显示用于表示对象属性中时间范围的条形。
