<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/generate-graph-apps/
  原文标题: Documentation | Graphs > Generate a graph from other applications
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 从其他应用程序生成图

您可以在其他 Foundry 应用程序中配置一个链接，用于自动生成预先填充的 Vertex 图。

## 使用 URL 参数生成图

您可以使用 URL 参数执行以下操作：

* 从现有图开始，或创建新图。
* 通过指定对象 ID 或对象集 ID，向图中添加对象。
* 运行 [**Search Around** 函数](/docs/foundry/vertex/generate-graph-functions/)。
* 设置时间选择器的时间范围。

以下参数仅适用于创建新图的 URL（`/workspace/vertex/graph/create`）：

* `selectObjectRid`：如果指定的对象存在，则选择该对象并将图以其为中心。
* `objectRid`：将指定对象作为节点添加到图中。
* `objectSetRid`：将指定对象集中的所有对象作为节点添加到图中。
* `searchAroundFnRid`：将指定 **Search Around** 函数的结果添加到图中。如果与 `objectRid` 参数一起使用，该函数将接收单个对象；如果与 `objectSetRid` 对象集一起使用，则将接收该对象集中的所有对象。
  * 必须与 `objectSetRid` 或 `objectRid` URL 参数之一结合使用。

以下参数适用于现有图（`/workspace/vertex/graph/{graphRid}`）和新创建图（`/workspace/vertex/graph/create`）的 URL：

* `selectedTime`：设置所选时间。
* `startTime`：设置时间范围的开始时间。
* `endTime`：设置时间范围的结束时间。

所有时间都可以是毫秒级 UNIX 时间戳，也可以是 ISO 格式的日期/日期时间（例如 `2020-02-15/2020-02-15 13:45:00 UTC`）。如果指定了 `selectedTime`，但 `startTime` 和 `endTime` 中至少有一个未指定，则时间范围将采用默认时长，并以所选时间为中心。如果指定了 `startTime` 和 `endTime`，但未指定 `selectedTime`，则所选时间将与 `startTime` 相同。

## 从其他应用程序生成 Vertex 图

设置 URL 参数后，您可以使用此链接从其他应用程序生成预配置的图。例如，在对象浏览器中使用 Hyperlinks Widget：
