<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/visualize-timeline/
  原文标题: Documentation | Visualize Ontology data > Timeline events
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 时间轴几何图形

若要在时间轴上可视化图层中所有对象基于时间的属性，可以配置一个时间轴几何图形，使其显示在[时间轴](/docs/foundry/map/timeline/)上。

![时间轴几何图形示例，用户可以在时间轴上查看 '\[Example\] Airports' 对象的时间属性。](/docs/resources/foundry/map/styling-timeline-event.webp)

时间轴几何图形与[事件对象](/docs/foundry/map/events/#event-objects)有所不同，因为您可以为每个对象图层配置多个时间轴几何图形，并应用其他样式选项，例如基于属性的颜色渐变。

添加时间轴几何图形后，可以通过时间轴图例中该几何图形对应的条目访问其他配置操作。

## 样式设置

若要让新的时间轴事件几何图形图层显示在时间轴上，请从 **Layers** 面板添加 **Timeline** 几何图形。


添加时间轴几何图形后，样式菜单中会显示一个 **Timeline** 区块，您可以在其中更改时间轴上所选形状所使用的属性。对于使用两个时间属性的形状，请选择 **Start property** 和 **End property** 下拉菜单；对于使用单个属性的形状，请选择 **Time property**。


除非所有属性均已设置，否则时间轴几何图形不会显示在时间轴上。


在 **Timeline** 样式配置区块中选择的 **Shape**，将应用于时间轴上该对象类型的每个实例。例如，下图使用菱形表示时间轴上的 `Flights` 对象类型。


在 **Geometry** 区块中选择 **Color** 菜单，以配置形状颜色在地图时间轴上的呈现方式。


您还可以通过更改 **Color by** 下拉菜单中所选的选项，使用属性和度量值来配置时间轴的颜色样式。例如，下图展示了一个时间轴几何图形，其配置为根据 `Arrival Latitude` 属性着色，并采用彩虹色谱。
