<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/saved-search-around-v1/
  原文标题: Documentation | Graphs > Saved Search Around V1
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 已保存的 Search Around V1

:::callout{theme="neutral"}
本页介绍已保存的 Search Around V1。在启用 [Saved Search Around V2](/docs/foundry/vertex/saved-search-around-v2/)] 的租户中，V2 将取代 V1 的 **Search Around** 面板，并新增对每一步支持多个对象类型、通配符步骤、重复步骤以及对象支持的链接类型的功能。如果你可以在 **Search Around** 面板中添加 **Any Object Type** 步骤，则说明你的租户使用的是 V2。升级到 V2 后，你在 V1 中保存的 Search Around 仍然可用。
:::

## 构建多步 Search Around

从图中的对象运行基础 Search Around，是快速探索本体并将相关对象添加到图中的方式。要创建一个跨不同对象类型、包含多步过滤的图，请使用 **Search Around** 面板。该面板提供指点即用的界面，让你在生成新图时构建逻辑。

要打开 **Search Around** 面板，请选择 **Search Around** 下拉菜单中的筛选图标，或选择工作区右侧的 **Search Around** 标签页。要开始一个 Search Around，请选择一个或多个相同类型的对象，然后选择要在所选对象基础上创建 Search Around 的链接。


要更改起始对象，请选择一个或多个新对象。然后将鼠标悬停在起始对象框上，并选择 **Set starting objects**。

## 查找相关对象

选择要添加的相关对象后，面板会在结果对象类型旁显示找到的对象数量。要筛选返回的对象，请选择 **Add filter**，然后选择用于筛选的属性。


筛选对象集后，你可以立即将结果添加到图中。你也可以选择 **Add link**，继续构建多步 Search Around。

每个新链接都会将前一个链接生成的对象集作为其起始对象集。你可以在该对象集中查找更多相关对象并添加到图中。在本例中，第二个链接会找到链接 1 返回的航班所到达的机场。


随后，你可以筛选新的对象集。应用筛选条件后，起始对象集会缩减为与筛选结果相连的对象。在本例中，有 157 个航班从纽约州内的某个机场起飞。


选择 **Add to graph**，根据 **Search Around** 面板中定义的遍历生成新的图。复杂的 Search Around 可能需要更长时间才能生成。

## 添加参数

为了让 Search Around 可重复使用，你可以定义参数，并在整个 Search Around 中使用这些参数。要查看或创建参数，请选择面板右上角的 **View parameters**。要创建参数，请选择 **Add parameter**，然后选择参数类型。


添加参数后，你可以为其设置值，也可以选择编辑按钮来更改其名称、描述和默认值。每次加载 Search Around 时都会使用默认值。


你可以在任意匹配类型的筛选字段中使用参数。为此，请选择筛选字段旁边的参数切换按钮，然后从下拉菜单中选择一个参数。当更改参数值时，使用该参数的所有筛选条件都会更新为新值。


## 保存和加载

要在其他图或图模板中复用某个 Search Around，请将其保存为资源。为此，请选择 Search Around 标签页上的下拉菜单，然后在打开的对话框中指定名称和位置。


要打开已保存的 Search Around，请选择 **Search Around** 标签页标题中的 **+** 图标，然后选择 **Load Search Around**，并从资源选择器中选择相应的 Search Around。Search Around 加载完成后，请在图上选择对象作为其起始对象。您只能选择适当类型的对象。
