<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/visualize-tracks/
  原文标题: Documentation | Visualize Ontology data > Tracks (moving objects)
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 轨迹显示

地图包含用于呈现随时间移动对象的显示方式。这些显示方式旨在帮助你可视化对象所经过的路径，以及对象在地图上移动时呈现出的模式。

所有轨迹显示都支持使用[基于时间的透明度样式](/docs/foundry/map/visualize-objects/#opacity-styling)。除下方列出的轨迹显示外，你还可以使用轨迹几何源来定位[图标和圆](/docs/foundry/map/visualize-points/)。[详细了解如何在本体中配置轨迹。](/docs/foundry/map/integrate-objects/#track-objects)

下面的示意性示例使用轨迹几何源，为在温哥华市附近移动的船舶对象显示轨迹线、面包屑，以及当前位置的图标：

你还可以在控制面板中配置每条轨迹包含的时间序列点数量，配置范围可以[设为组织级别](/docs/foundry/map/control-panel/#data-loading)，也可以[在设置菜单中按地图配置](/docs/foundry/map/settings/#time-series-buckets)。

#### 移动几何插值

将轨迹用作几何源时，你可以使用其他选项来配置地图如何解读轨迹中的点位以及[所选时间](/docs/foundry/map/time-overview/#adjust-the-selected-time-time-range-and-filtered-time-window)。

* **插值模式**
  * **线性：**在轨迹中的已知点之间平滑插值。
  * **最后已知：**在所选时间之前，将对象显示在其最后记录的位置。
* **最大时间间隔：**当两个连续轨迹点的时间差大于所配置的值时，该轨迹被视为在此时间段内没有数据。

## 轨迹线

轨迹线通过用线连接相邻的记录位置，来可视化对象所经过的路径。如果两个点的时间差大于所配置的**最大时间间隔**，则不会在这两个点之间绘制连线。否则，轨迹线与[线条](/docs/foundry/map/visualize-polygons-lines/)具有相同的样式选项。

## 轨迹面包屑

轨迹面包屑是一种仅可视化对象确切记录位置的方式。每个对象的轨迹都会呈现为一系列小圆点（即面包屑），用于显示对象在不同时间的位置。除此以外，面包屑与[圆形](/docs/foundry/map/visualize-points/#circle-configuration)具有相同的样式选项。

轨迹面包屑也会显示在时间轴中，使你能够查看记录对象位置的确切时间。此示例可视化了卫星的地面轨迹，并根据卫星在每个点位的纬度为线条和面包屑着色。时间轴中的面包屑也会反映该颜色样式配置。

地图视口内不可见的面包屑会淡出，以帮助你了解对象随时间变化的路径，以及对象在哪些时间范围内会显示在地图上。如果当前[时间范围](/docs/foundry/map/time-overview/#adjust-the-selected-time-time-range-and-filtered-time-window)内没有面包屑，它们将不会出现在地图或时间轴中。


添加轨迹面包屑后，你可以从时间轴图例中的相应条目访问该几何图元的其他配置操作。

### 样式设置

若要让新的轨迹面包屑几何图层显示在时间轴上，请从**图层**面板中添加面包屑几何图元。


添加轨迹面包屑几何图形后，样式菜单中会显示一个 **轨迹面包屑** Section。您可以更改用于在地图上绘制所选路径的属性。

在 **轨迹面包屑** 几何图形中选择 **颜色** 菜单，以配置形状颜色在时间轴中的呈现方式。

您还可以通过更改 **着色依据** 下拉菜单中的所选项，使用属性和度量来配置轨迹面包屑的颜色样式。例如，下图已配置为根据 `Latitude` 属性使用彩虹色谱着色：
