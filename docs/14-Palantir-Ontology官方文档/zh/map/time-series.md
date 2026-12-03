<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/time-series/
  原文标题: Documentation | Time > Time series
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 时间序列

[时间序列](/docs/foundry/time-series/time-series-overview/)是随时间变化的测量值。您可以在本体中将时间序列值配置为[时间序列属性](/docs/foundry/time-series/time-series-setup/)。地图提供了一系列功能，可帮助您查看和分析与地理空间对象关联的时间序列数据。


## 浏览相关时间序列

在地图上选择一个关联有时间序列数据的对象。您可以在选择面板的 **序列** 选项卡中查看所有相关时间序列。序列旁显示的值反映该序列在当前[选定时间](/docs/foundry/map/time-overview/#selected-time-and-time-range)的值。


您也可以右键单击某个对象并选择 **添加到序列视图**，将[时间序列](/docs/foundry/time-series/time-series-overview/)显式添加到序列面板中。此外，您可以先选择一个对象以显示[**选择**面板](/docs/foundry/map/selection/#selection-panel)，然后再导航至 **序列** 选项卡。在 **序列** 选项卡中，将鼠标悬停在某个序列行上时会显示省略号图标；单击该图标可打开一个菜单，其中包含与时间序列相关的其他操作，您可以在此选择 **添加到序列视图**。

<table>
  <tr>
    <th>右键单击以添加时间序列</th>
    <th>使用 <b>选择</b>面板添加时间序列</th>
  </tr>
  <tr>
  </tr>
</table>

将时间序列添加到时间线后，地图底部会显示该序列随时间变化的可视化视图。您可以使用[时间线](/docs/foundry/map/timeline/)检查该序列，并通过其在时间线图例中的条目访问更多时间序列操作。

## 使用时间序列进行样式设置

当地图上的对象关联有时间序列数据时，您可以根据关联的时间序列为对象着色。这样可以让地图随当前的[时间选择](/docs/foundry/map/time-overview/#selected-time-and-time-range)动态变化，并帮助您了解数据随时间发生的变化。欲了解有关使用时间序列进行[基于值的样式设置](/docs/foundry/map/visualize-objects/#value-based-styling)的更多信息，请参阅相关文档。

## 在时间线中与时间序列交互 \[测试版\]

:::callout{theme="neutral" title="测试版"}
在地图时间线中与时间序列交互的功能仍处于[测试版](/docs/foundry/platform-overview/development-life-cycle/)开发阶段，您所注册的环境可能尚不支持此功能。在持续开发期间，功能可能有所变更。如需申请使用此功能，请联系 Palantir Support。
:::

您可以通过两种方式将时间序列添加到地图的时间线：

* **右键菜单：** 在地图上右键单击某个对象，然后选择 **将序列添加到时间线**，再从菜单中选择一个序列。
* **选择面板：** 在地图上选择一个对象，[打开 **选择** 面板](/docs/foundry/map/selection/#selection-panel)，然后导航至 **序列** 选项卡。接着，将鼠标悬停在某个序列行上，此时会显示 **…**；单击该图标可打开一个菜单，其中包含与所选时间序列相关的其他操作，然后选择 **添加到时间线**。

将时间序列添加到时间线后，您可以配置其渲染样式，并可选择通过时间线图例切换其可见性。
