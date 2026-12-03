<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/layer-editor/
  原文标题: Documentation | Integrate data for the map > Map Layer Editor
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 地图图层编辑器

地图图层编辑器应用允许您创建、编辑和预览地图图层。地图图层包含地理空间数据，并定义数据的可视化方式。您可以在 [地图应用](/docs/foundry/map/add-to-map/#add-map-overlays) 和 [Workshop 地图微件](/docs/foundry/workshop-widgets/map/#layers) 中使用地图图层。

地图图层编辑器提供点选式 UI，用于配置包含矢量或栅格数据的地图图层。如果需要更多控制或希望使用更高级的映射功能，您也可以选择编写 [Mapbox GL JS 样式规范文档 ↗](https://docs.mapbox.com/mapbox-gl-js/style-spec/)。

## 创建新的地图图层

在 Foundry 中，导航至您希望创建地图图层的文件夹，然后从 **新建** 菜单中选择 **地图图层**：


然后，添加一个数据源，或选择编写 Mapbox JSON 文档，以开始配置图层。


:::callout{theme="success"}
我们建议仅在需要矢量或栅格图层不支持的功能时才使用 Mapbox JSON 文档。
:::

您可以在右侧的 **图层预览** 面板中实时预览地图图层。

创建或修改地图图层后，请始终点击 **保存**，以使该图层可在地图应用中使用。

## 矢量图层

矢量图层显示来自 GeoJSON 或矢量瓦片源的几何数据。指定数据源的方式共有四种：

* **GeoJSON 文件：** 选择[手动上传的](/docs/foundry/compass/manually-upload-data/) GeoJSON 文件。
* **数据集 GeoJSON 文件：** 选择一个数据集，然后选择该数据集中包含的 GeoJSON 文件。
* **GeoJSON URL：** 输入 GeoJSON 文件的 URL。
* **MVT URL：** 输入矢量瓦片集的 URL。

添加源后，您可以添加一个或多个显示配置，以设置数据在地图上的可视化方式。


## 栅格图层

栅格图层显示栅格瓦片集中的位图数据。通过指定瓦片集的 URL 配置栅格数据源。


栅格图层可用的显示选项包括：

* **不透明度：** 图层显示时不透明或透明的程度。
* **采样：** 当地图放大到必须对栅格影像进行缩放时所用的插值方法。
  * **线性：** 使用最近的源像素平均值进行插值，过度放大时可能导致画面模糊。
  * **最近邻：** 通过选择最近的源像素进行插值，过度放大时会呈现清晰但有像素块的效果。
* **缩放级别：** 显示图层时的最大和最小缩放级别。

## 对象图层

对象图层直接显示来自您本体的数据。只有已同步至 OSS 或 OQL（已弃用）且具有 geopoint 或 geoshape 属性类型的对象类型，才能通过对象图层显示。


:::callout{theme="neutral"}
尽管对象图层需要 OSS 或 OQL（已弃用），但并非所有实例都支持。请联系您的 Palantir 代表了解更多信息。
:::

对象图层提供两种方式来指定要呈现的数据：

* **对象类型：** 选择一个对象类型，并可选择定义过滤器。所有匹配的对象都会显示在地图图层中。
* **保存的对象集：** 选择[从对象浏览器保存的探索](/docs/foundry/object-explorer/save-explorations/)。图层应用将显示保存的探索中存在的所有对象。

配置对象图层显示的选项与矢量图层相同。

## Mapbox JSON 图层

对于 Mapbox JSON 图层，您可以在地图图层编辑器中编辑该 JSON 文档。编辑器会验证 JSON，并突出显示所有错误。

JSON 内容必须符合 [Mapbox GL JS 样式规范 ↗](https://docs.mapbox.com/mapbox-gl-js/style-spec/)，但仅支持 `sources` 和 `layers` 属性（且两者均为必填项）。
