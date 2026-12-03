<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/visualize-clusters/
  原文标题: Documentation | Visualize Ontology data > Clusters
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 聚类

聚类显示非常适合基于地理点位置属性、规模较大的对象集合。聚类与点类似，但聚类显示不会为每个对象绘制单独的标记，而是根据待绘制对象在地理上与各聚类的邻近程度对其进行聚合。可以配置聚类的大小和/或颜色，以表示给定区域内的对象数量，或表示其他聚合指标，例如区域内所有对象的某项属性之和或平均值。当用户放大、缩小或平移地图以引入新数据时，每个聚类区域的内容都会自动更新。


可以使用 **添加几何图形** 选项将聚类显示添加到对象图层。聚类显示的 **中心** 配置仅接受 **Geopoint** 属性。

## 按聚合值设置样式

聚类显示的样式选项与[圆形几何图形](/docs/foundry/map/visualize-points/#circle-configuration)大致相同，但颜色和半径配置会按单个聚类中所有对象的聚合值计算。如需了解如何通过聚合值设置样式，请参阅分级设色图显示的[按聚合值设置样式](/docs/foundry/map/visualize-choropleths/#styling-by-aggregation)部分。

## 聚类文本标签

目前，聚类显示仍处于开发测试阶段。文本标签的内容将反映颜色配置中使用的聚合值；如果颜色样式为固定值，则反映半径配置中使用的聚合值。
