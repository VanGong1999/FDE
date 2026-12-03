<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/graphs-template/
  原文标题: Documentation | Graphs > Create a graph template
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 创建图模板

顶点图模板是一类资源，可根据参数生成具有指定样式的图。它们支持多种工作流，例如：

* 将针对某个对象/对象集的图分析转换到另一个对象/对象集。
* 创建可复用资源，为使用者编码图生成工作流。
* 将图模板嵌入到其他 Foundry 应用中，例如对象视图或 Workshop 应用。

任何顶点分析都可以转换为图模板。将分析转换为模板后，未来开展同类分析会更为便捷。

在本例中，我们使用 Search Around 函数分析航空公司的航班延误情况：同一天（于 `Airports`）发生延误的航班 `Delay Event` 与 `Aircrafts` 以及其他延误航班 `Flights` 存在关联。生成下方航班延误调查图的分析是以自由形式执行的，未施加固定结构。通过从该分析创建图模板，我们可以在未来的调查工作中复用此分析模板。


要将此分析转换为图模板，请打开右上角工具栏中的保存选项，然后选择 **另存为模板...**。


这将打开一个辅助界面，其中可以选择 **配置参数**。图模板参数包括对象输入和非对象输入。在启用了接口参数的租户（Palantir 实例）中，还可以基于本体[接口](/docs/foundry/interfaces/interface-overview/)]配置输入。

对象参数是模板中的对象输入，当使用该模板时，这些对象会被添加到图中。添加对象参数后，还可以对图模板使用者提供的对象执行 Search Around 和函数。接口参数接受实现所配置接口的对象，并支持兼容的 Search Around。

非对象参数为兼容输入提供值，包括自定义 Search Around 函数的参数、已保存的 Search Around，以及在可用情况下用于设置样式的[派生属性](/docs/foundry/ontology/derived-properties/)]函数。可用的参数类型取决于具体输入。如果输入提供 **添加为图参数** 选项，请使用该选项将该值公开为参数。


接下来，可以 **配置与模板关联的 Search Around**。每个对象参数都可以关联 Search Around，这些 Search Around 可以是使用本体链接的简单 Search Around、Search Around 函数，也可以是使用 Search Around 侧边栏构建的已保存 Search Around。Search Around 函数或已保存 Search Around 的所有非对象参数都可以映射到一个值，该值可以是常量，也可以是参数。要将输入映射到参数，请选择输入框左侧的参数按钮，然后从下拉列表中选择参数。


添加所需参数和 Search Around 后，可以 **配置与模板关联的图层**及图层样式。图层样式设置将保存图当前已有的样式。排除的图层不会在已保存的模板中保留图层样式。


最后，选择要应用的布局以及要从当前分析中保留哪些图设置后，可以查看 **模板摘要**并选择保存模板。


## 编辑图模板

在可以使用专用模板编辑器的情况下，打开模板进行编辑，以更新其参数、Search Arounds、图层和布局。提供预览输入值，以便在保存更改前检查生成的图。保存由模板生成的探索不会更改源模板。

你也可以在[Workshop 中的 Vertex 组件配置](/docs/foundry/vertex/embed-graph-workshop/)中创建或编辑模板（如果这些控件可用）。使用组件输入值，在模块的上下文中预览模板。

## 使用图模板

打开模板后，系统会提示你提供模板参数的值。

也可以使用 URL 查询参数将对象或对象集预加载到模板中：

* **对象：** 使用查询参数 `objectRid=<your_object_rid_here>`
* **对象集：** 使用查询参数 `objectSetRid=<your_object_set_rid_here>`

若要与给定的参数值交互，请使用顶部工具栏中的**参数**按钮。这样，你就可以选择用作特定对象参数值的所有对象，或更改参数值以重新生成图。


也可以使用 [Vertex 组件](/docs/foundry/vertex/embed-graph-workshop/)将模板嵌入 Workshop。
