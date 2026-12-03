<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/use-actions/
  原文标题: Documentation | Action types > Use actions in the platform
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 在平台中使用操作

操作类型可以在 Foundry 的各个应用中无缝集成。请继续阅读，了解如何在 [对象浏览器](/docs/foundry/object-explorer/overview/) 和 [Workshop（低代码应用构建器）](/docs/foundry/workshop/overview/) 中配置和应用操作。

在下面的示例中，我们使用术语 **单个操作类型** 来指代使用对象引用参数的操作类型，并使用 **批量操作类型** 来指代使用对象引用列表参数的操作。

下面每个位置仅列出适用于当前所选项的操作类型。在批量上下文中，即列表视图显示多个对象时，这意味着只会列出对象列表参数与所选对象类型匹配的批量操作类型。

## 对象视图

可以使用 **操作区块** 将操作添加到 [对象视图](/docs/foundry/object-views/overview/) 中。


配置 **操作区块** 时，您可以选择：

* 将任意操作作为按钮添加到该区块中。
* 为每个按钮设置独立的标签和颜色。
* 将点击按钮时的默认行为从打开表单更改为使用默认值立即应用操作（如果默认值有效）。
* 指定当不可见参数无效时，按钮应隐藏还是禁用（这样在打开表单后即可更正可见参数）。
* 为每个参数提供默认值；默认值可以是当前对象的属性值，也可以是“本地”值（当前用户、当前时间戳、当前对象或手动输入的值）。
* 覆盖每个参数的可见性。

因此，如上图所示，您可以使用此区块，以多个结构化版本提供同一通用操作（“延迟 10 分钟”、“延迟 30 分钟”等）。

## 对象浏览器

操作会自动显示在 [对象浏览器](/docs/foundry/object-explorer/overview/) 中的三个位置：

1. 在探索视图（右上角）的 **操作** 下拉菜单中。


该下拉菜单会根据当前对象集合自动填充适用的批量操作。

2. 在对象视图（右上角）的 **对象操作** 下拉菜单中。


该下拉菜单会根据当前对象自动填充适用的单个和批量操作类型。

3. 在对象视图（顶部）的 **链接对象视图区块** 中。


该下拉菜单会根据所选对象自动填充适用的单个和/或批量操作类型。

## Workshop

在 [Workshop](/docs/foundry/workshop/overview/) 中，可以使用 [**按钮组** 控件](/docs/foundry/workshop-widgets/button-group/) 配置和应用操作。


此控件具有与对象视图中的 [操作区块](#object-views) 相同的配置选项，但有几项值得注意的扩展：

* 有三种可能的布局，均如上图所示。
* 按钮提供额外的显示选项，包括左/右图标、极简样式和标签样式。
* 除操作外，单个按钮还可以触发 Workshop 事件、URL 或对象集导出。

还有一项差异：

* 默认值可以是 [变量](/docs/foundry/workshop/concepts-variables/)、当前用户或当前时间戳

详细了解 [Workshop 中的操作](/docs/foundry/workshop/actions-use/)，或阅读 [按钮组控件](/docs/foundry/workshop-widgets/button-group/) 的完整参考文档，以了解所有可用的配置选项。
