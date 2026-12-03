<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/core-concepts/
  原文标题: Documentation | Map > Core concepts
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 核心概念

## 图层

**图层**是用于构建地图的地理数据集合。Foundry Map 应用支持多种图层，可将它们组合起来，形成强大的地理空间可视化效果：

* **基础图层：**基础图层通过呈现世界各地的地理要素（包括道路、城市、边界、地名等）为地图提供基础。可用的基础图层包括浅色主题、深色主题和卫星影像等。可使用**图层**面板中的选择器切换基础图层。<br><br>
   <br><br>

您也可以选择使用以下类型的图层：

* **对象图层：**用于利用来自您的 Palantir 本体（Ontology）的[对象上的地理空间数据](/docs/foundry/map/integrate-objects/)。
* **链接图层：**在执行 Search Around 后显示对象之间的关系。
* **叠加图层：**只需使用一次[地图图层编辑器](/docs/foundry/map/layer-editor/)即可创建高质量的可视化效果，并将其导入一个或多个地图。
* **注释图层：**绘制形状，以突出显示地图中的特定区域并提供上下文信息。详细了解如何[创建注释](/docs/foundry/map/annotations/)。

## 对象样式

您应用于对象的[样式](/docs/foundry/map/visualize-objects/)决定了对象在地图上的外观。

## 时间选择

每个地图都有一个**选定时间**，且始终位于当前选定的**时间窗口**内。时间窗口决定地图加载并显示[时间序列](/docs/foundry/map/time-series/)数据的时间范围。[基于时间的样式](/docs/foundry/map/visualize-objects/#opacity-styling)可以利用时间选择，选择性地控制具有时间数据的对象的不透明度。详细了解如何调整[时间选择](/docs/foundry/map/time-overview/#selected-time-and-time-range)。
