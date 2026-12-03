<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/explore-object-relationships/
  原文标题: Documentation | Graphs > Explore object relationships
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 探索对象关系

Vertex 可帮助你对现实组织数字孪生中的因果关系进行可视化和量化。使用 Vertex，你可以访问和探索组织已发布的现有图，也可以构建新图。

## 开始新的探索

可以从 Foundry 工作区侧边栏的 **应用** 区域，在 **运营应用** 标题下启动 Vertex。要开始新的探索，请从应用列表中选择 **Vertex**，然后选择 **+ 新建图** 图标。

开始新的探索时，会打开一个空白工作区。你可以在其中选择 **+ 添加对象** 以开始操作。从对象搜索弹出窗口中，选择要探索的对象，以开始创建图。


### 对象选择面板

在图上选择对象时，选择面板会自动打开并显示该对象的属性。


选择选择面板右下角的 **(+)** 符号，以添加[派生属性函数](/docs/foundry/vertex/derive-property-functions/)]。在此示例中，一个简单函数会计算与机场相关路线上的警报总数。派生属性显示在选择面板顶部。


## 探索相关对象

Vertex 允许你遍历运营关系，以扩展图可视化。你可以右键单击单个节点或一组节点，查看选择、布局和探索选项。

### 周边搜索

从相关对象列表中选择对象，将其添加到图中。下拉列表中会显示每种类型的对象总数。如果对象数量较多，可考虑选择对象数量旁的 **打开**，以添加更多筛选条件。这将打开 **周边搜索** 面板，你可以在其中添加筛选条件并执行多步搜索。

**周边搜索** 菜单还包含以下默认选项，以应对常见用例：

* **所有关联对象：** 立即将所有关联对象添加到图中。也可以通过 **添加所有关联对象** 快速编辑按钮或 `Cmd+Shift+S`（macOS）/ `Ctrl+Shift+S`（Windows）键盘快捷键使用此选项。
* **最短路径：** 查找从第一个所选对象到第二个所选对象的最短路径，并在找到第一个结果时停止。仅当恰好选择两个对象时，此选项才可用。
* **指向图中对象的链接：** 查找所选对象与图中其他现有对象之间的链接。也可以通过 `Cmd+Option+S`（macOS）/ `Ctrl+Alt+S`（Windows）键盘快捷键使用此选项。


:::callout{theme="neutral"}
对于[由对象支持的链接类型](/docs/foundry/object-link-types/create-link-type/#object-backed-links)，**周边搜索** 菜单会列出链接另一端的对象类型。菜单会隐藏起始对象与支撑对象之间的链接。例如，如果 `Flight Manifest` 对象类型是 `Aircraft` 与 `Flight` 之间某个链接的支撑类型，那么从 `Aircraft` 执行周边搜索时会列出 `Flight`，但不会列出 `Flight Manifest`。执行周边搜索后，支撑对象会显示为两个对象之间的边；选择该边即可查看其属性。直接从支撑对象执行周边搜索，会显示由对象支持的链接两侧的链接。
:::

### 周边搜索的类型

Vertex 支持三种类型的 Search Around：

* **Ontology Search Around：** 也称为关系（relations），用于遍历在[本体中定义的链接类型](/docs/foundry/object-link-types/link-types-overview/)。在本体中定义的关系会自动显示在 Vertex 的 Search Around 菜单中。
* **Search Around 函数：** 运行一个[从��个或多个对象出发并返回结果图的函数](/docs/foundry/vertex/generate-graph-functions/)。对于不存在直接本体关系的遍历场景，函数会非常有用。
* **已保存的 Search Around：** 在 **Search Around** 面板中逐步构建一个 Search Around，然后将其保存为资源，以便在多个图和模板中复用。根据你所在的租户（Palantir 实例），请参阅 [Saved Search Around V1](/docs/foundry/vertex/saved-search-around-v1/) 或 [Saved Search Around V2](/docs/foundry/vertex/saved-search-around-v2/)。

## 导航当前图选择

若要浏览已加载到图中的对象，请使用以下选择操作：

* 按 `L` 选择链接对象。
* 按 `Shift+L` 将当前选择扩展至链接对象。
* 使用选择菜单按类型选择链接对象，或沿特定链接进行追踪。

这些操作会改变当前选择。如果你想从本体中获取更多对象，请使用 Search Around。

按 `?` 可查看键盘快捷键。在启用操作面板（operation palette）的位置，可使用 `Cmd+K`（macOS）或 `Ctrl+K`（Windows）查找操作。

## 直方图筛选器

构建对象图后，你可以使用直方图筛选器来浏览和筛选该图。直方图会显示所选对象的属性，并提供每个属性的合计值。在直方图中进行的选择会同步反映在图中，从而让你能够以更细粒度进行探索。
