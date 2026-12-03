<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-row-level-triggering-actions-and-events/
  原文标题: Documentation | Row-level interactions > Triggering actions and events
  所属栏目: dynamic-scheduling
  抓取时间: 2026-12-02
-->
# 在行上触发操作和事件

Palantir 本体（Ontology）操作支持您在本体中创建、修改和删除对象。Workshop（低代码应用构建器）事件支持您触发弹出窗口、切换区块的显示状态、切换标签页、更新变量值等。在每一行上，您都可以配置可由最终用户触发的操作和事件。

操作和事件可通过以下方式触发：

* **行右键菜单**
* **“选择行时”事件**


## 行右键菜单

您可以在**行配置 > 右键菜单**下配置行级右键菜单。拖动菜单项即可重新排列菜单选项。可用的右键菜单选项详见以下各节：

* [操作类型](#action-types)
* [Workshop 事件](#workshop-events)

### 操作类型

常见用途：

* 编辑行对象的属性；
* 在甘特图中右键单击的时间点创建一个新对象。

1. 为此菜单选项提供自定义名称。
2. 选择要在单击时触发的任意本体操作类型。该操作可以与 `resource object type` 相关，但这种关联并非必需。
3. 使用 Workshop 变量或 Scheduling 甘特图专用变量预填充操作类型的参数：
   * **资源对象：** 自动填充为您右键单击的行对象。
   * **所选开始时间戳：** 自动填充为您右键单击的行内位置对应的时间戳。当您在行的空白区域右键单击时尤其有用。

### Workshop 事件

常见用途：

* 触发一个弹出浮层，展示所选行的更多详细信息
* 打开另一个 Workshop 应用或页面，并将所选行预填充为输入内容。

1. 为此菜单选项提供自定义名称。
2. 选择要在单击时触发的 Workshop 事件。通常使用甘特图的选择输出变量来引用所选行。


## “选择行时”事件

您可以在配置中的右键菜单下方配置“选择行时”事件。启用后，当用户选择（单击）行标头时，这些事件便会触发。事件可以是任意 Workshop 事件。
