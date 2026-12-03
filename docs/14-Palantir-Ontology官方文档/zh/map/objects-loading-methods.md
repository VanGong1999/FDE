<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/objects-loading-methods/
  原文标题: Documentation | Visualize Ontology data > Loading methods
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 加载方式

默认情况下，地图应用会加载图层中的所有对象，并将其渲染到地图上。这必然会造成规模限制，因为您只能渲染从 Palantir 本体（Ontology）加载到浏览器中的数据量。**加载方式**配置通过将应用限制为仅加载显示地图可见范围所需的数据，从而支持呈现大规模对象集。

## 配置加载方式

您可以使用样式面板中的 **加载方式**下拉菜单为显示配置加载方式。


加载方式选项如下：

* **自动：** 默认情况下，应用会使用图层内容来推断最佳选项，即在基于图块和基于对象的加载方式之间进行选择。
* **图块：** 加载地图视口范围内的简化几何数据。此选项最适合大规模对象集，并可优先保证性能。
* **对象：** 加载单个对象的完整详细信息。此选项最适合复杂的样式设置。

只有在以下条件均满足时，您才能为显示选择加载方式：

* 图层对应的对象类型至少包含一个 [地理点或地理形状属性](/docs/foundry/geospatial/ontology/)。
* 几何属性在本体管理器中启用了 **可搜索** [渲染提示](/docs/foundry/object-link-types/metadata-render-hints/)。如果未启用 **可搜索**，图块将为空，地图上将不会显示任何对象。
* 显示类型支持基于图块的渲染。目前仅支持基于图标、圆形和地理形状的显示类型。

## 使用基于图块的加载方式添加对象

对于支持基于图块的加载方式的对象类型，搜索对话框不会限制可添加到地图中的对象数量。因此，**全部添加**选项将始终处于启用状态。

## 基于图块的加载方式兼容性

在基于图块的显示中渲染的对象无法与许多其他地图应用功能正确配合使用。许多不兼容的功能需要从服务加载数据，而相关服务无法支持基于图块的图层所渲染的数据规模。

以下章节列出了与基于图块的加载方式不兼容的地图功能。

### 样式

地理点和地理形状属性是 [对象图层显示](/docs/foundry/map/visualize-objects/#displays) 唯一支持的几何数据源，并且所有 [基于值的样式选项。](/docs/foundry/map/visualize-objects/#value-based-styling) 都仅支持属性值。

因此，以下选项*不受支持*：

* 基于时间序列的样式（度量和 TSPs）
* 函数
* [按时间调整不透明度](/docs/foundry/map/visualize-objects/#opacity-styling)
* [标签](/docs/foundry/map/visualize-objects/#labels)
* [时间轴几何图形](/docs/foundry/map/visualize-timeline/)
* [Search Arounds](/docs/foundry/map/integrate-searcharounds/)

### 过滤

在基于图块的显示中显示的对象不会遵循在 [直方图](/docs/foundry/map/histogram/#filtering) 或 [时间轴](/docs/foundry/map/timeline/#filter-the-time-window) 中应用的过滤条件。

### 形状

在基于图块的显示中显示的对象，在 [从当前选择创建形状](/docs/foundry/map/shapes/#from-selection) 时不会被包含。
