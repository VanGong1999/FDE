<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/edit-shared-property/
  原文标题: Documentation | Shared properties > Edit shared properties
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 编辑共享属性

### 编辑共享属性元数据

要编辑共享属性的元数据，请先在本体管理器的 **共享属性** 页面中选择要编辑的共享属性。


可用于编辑共享属性元数据的选项分为四个不同的选项卡：**常规**、**显示**、**交互**和**详细信息**。这些选项卡包含以下配置项：

* **名称：** 共享属性的名称。
* **描述：** 关于共享属性的说明性文本。例如，`start date` 共享属性的描述可以是 `The day the employee or contractor began working`。
* **基础类型：** 指示该属性的值类型，并确定用户应用中可用的操作集。例如，`start date` 属性的基础类型为 `date`。用户应用将允许您使用此属性配置时间线小部件。
* **值格式化：** 根据属性的基础类型，可以对该属性应用数值格式、日期和时间格式、用户 ID 格式及资源 ID 格式，将其原始值转换为用户应用中更易读的呈现形式。详细了解[值格式化](/docs/foundry/object-link-types/value-formatting/)。
* **类型类：** 由用户应用解读的其他元数据。详细了解[类型类](/docs/foundry/object-link-types/metadata-typeclasses/)。
* **渲染提示：** 向用户应用指示如何呈现该属性；其呈现方式可能不同于大多数基础类型相同的属性。许多渲染提示都会影响定义该属性的对象类型重建索引时的性能。例如，如果您预计用户不会在用户应用中搜索或排序 `start date` 属性，则可以取消选择 `searchable` 和 `sortable` 渲染提示，从而提升 `Employee` 对象类型的重建索引性能。详细了解[渲染提示](/docs/foundry/object-link-types/metadata-render-hints/)。
* **可见性：** 向用户应用指示应如何突出显示该属性。`prominent` 属性会使应用优先向用户显示该属性。`hidden` 属性不会出现在用户应用中。默认情况下，`start date` 属性的可见性为 `normal`。

此外，您可以在 **使用情况** 选项卡中查看使用此共享属性的对象类型，并在 **权限** 选项卡中更新共享属性的权限。

### 删除共享属性

要删除共享属性，请完成以下步骤：

1. 前往本体管理器的 **共享属性** 页面。
2. 选择一个或多个要删除的共享属性，然后选择 **删除属性**。


3. 在模态框中确认删除操作。


4. 选择右上角的 **保存**。

:::callout{theme="warning"}
删除共享属性后，所有使用该共享属性的对象类型都将恢复为常规属性。
:::
