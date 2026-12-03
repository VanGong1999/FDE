<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/visualize-points/
  原文标题: Documentation | Visualize Ontology data > Points (icons and circles)
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 点位显示

地图中有两种点位显示方式：图标和圆形。要显示图标或圆形，需要使用能为每个对象提供位置的几何源。支持的几何源包括 [地理点属性](/docs/foundry/geospatial/ontology/) 和 [轨迹](/docs/foundry/map/integrate-objects/#track-objects)。

将轨迹用作点位几何时，地图会从轨迹中提取与当前[所选时间](/docs/foundry/map/time-overview/#selected-time-and-time-range)对应的位置。可以通过一些配置选项控制该位置的插值方式，详见[轨迹](/docs/foundry/map/visualize-tracks/)页面。

## 图标配置

图标是可视化点数据最常用的方式之一。每个图标都会放置在几何源所提供的位置，并可采用多种样式，以生成适合您工作流的可视化效果。

### 图标

**图标**部分可用于控制每个对象所显示的图标。用于指定所显示图标的选项包括：

* **对象默认值：** 图标将使用对象类型的默认图标，该图标在 Ontology Management 应用中配置。
* **媒体图像：** 选择一个图像媒体项，用于显示图层中的所有对象。
* **固定图标：** 选择一个特定图标，用于显示图层中的所有对象。
* **属性：** 每个对象均使用由对象自身某个属性确定的图标显示。

下面的示例使用带有颜色和图标样式的降雨状态时间序列，直观呈现太平洋西北地区各气象站在所选日期是否观测到降雨。


### 图像媒体项

属性选项支持[媒体引用](/docs/foundry/media-sets-advanced-formats/media-overview/#media-references)类型的对象属性，并将其底层媒体显示为图标。对于图标，唯一支持的媒体格式是图像媒体引用。

### 旋转

您可以通过任意一种[基于值的样式](/docs/foundry/map/visualize-objects/#value-based)选项控制图标的旋转。对于轨迹几何源，还有一个**自动**选项，可根据轨迹沿对象的移动方向旋转图标。

下面的示例使用固定箭头图标和旋转样式来显示船舶对象的移动方向。


### 标记形状

您可以为图标配置三种样式的标记：

| 圆形 | 图钉 | 无 |
| --- | --- | --- |
|  |  |  |

## 圆形配置

每个圆形都以所提供的位置为中心进行绘制，半径值可在样式的 **半径** 部分中配置。


其他圆形样式选项与[多边形显示选项](/docs/foundry/map/visualize-polygons-lines/)相同。

## 加载方式

在显示大量对象时，图标和圆形显示还可以支持基于图块的[加载方式](/docs/foundry/map/objects-loading-methods/)。
