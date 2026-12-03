<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/overview/
  原文标题: Documentation | Map > Overview
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 地图

**地图**应用提供强大的地理空间与时间分析和可视化能力，让您能够集成来自 Foundry 各处的数据，形成统一的地理空间体验：

* 探索地理空间对象之间的连接，遍历物理网络。
* 使用边界框和多边形相交查询，对点数据和多边形数据进行地理空间搜索。
* 可视化来自各种数据源的上下文地理空间数据，包括大规模向量数据和卫星影像，以及对象移动路径和事件等时间数据。
* 通过绘制图形和执行地理空间操作进行交互。
* 使用地图模板构建地理空间应用。


## 地图中的地理空间数据

地图应用使用 [Web 墨卡托投影 ↗](https://en.wikipedia.org/wiki/Web_Mercator_projection) (EPSG:3857) 渲染地图，并要求使用 WGS 84 度数表示的经纬度坐标 (EPSG:4326)。有关在 Foundry 中转换地理空间数据的更多信息，请参阅 [Foundry 中的地理空间数据](/docs/foundry/geospatial/overview/)。
