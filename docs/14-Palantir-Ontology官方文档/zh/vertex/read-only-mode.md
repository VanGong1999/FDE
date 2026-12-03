<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/read-only-mode/
  原文标题: Documentation | Graphs > Read-only mode
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 只读模式

在某些情况下，可以以只读模式打开 Vertex 图。
在只读模式下，将适用以下限制：

* 无法向图中添加新对象（包括通过 Search Around 添加）。
* 无法重新排列图节点（无论是通过拖放还是其他方式）。
* 页面顶部的工具栏会被隐藏。

## 何时以只读模式打开 Vertex 图？

以下是以只读模式打开图的部分情况，列表并不完整。

* 图嵌入 Workshop，且在[组件配置](/docs/foundry/vertex/embed-graph-workshop/#configure-the-widget)中明确启用只读模式设置时。
* 在[Carbon](/docs/foundry/carbon/overview/)中打开图时。
* 图嵌入[Notepad](/docs/foundry/notepad/widgets-vertex-graph/)时。
