<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/create-shared-property/
  原文标题: Documentation | Shared properties > Create shared properties
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 创建共享属性

在本体管理器应用的共享属性页面中，创建并配置新的共享属性。

要访问该页面，请按以下步骤操作：

1. 在本体管理器中选择 **共享属性** 菜单选项。


2. 进入共享属性页面后，选择右上角的 **新建共享属性**。


3. 随后会打开共享属性创建模态窗口，您可以在其中配置名称、描述、类型和其他元数据，以创建共享属性。


共享属性可使用常规属性元数据的一个子集进行配置：

* **名称：** 共享属性的名称。
* **描述：** 用于解释共享属性的文本。例如，`start date` 共享属性的描述可以是 `The day the employee or contractor began working`。
* **基础类型：** 指示此属性的值类型，并确定用户应用中可用的操作集。例如，`start date` 属性的基础类型为 `date`。用户应用将允许您使用此属性配置时间线组件。基础类型与底层列类型相关，且必须与列类型匹配，才能应用于对象类型
* **值格式化：** 根据属性的基础类型，可以对属性应用数字格式、日期和时间格式、用户 ID 格式及资源 ID 格式，从而在用户应用中将其原始值转换为更易读的版本。详细了解[值格式化](/docs/foundry/object-link-types/value-formatting/)。
* **类型类：** 由用户应用程序解释的额外元数据。详细了解[类型类](/docs/foundry/object-link-types/metadata-typeclasses/)。
* **渲染提示：** 向用户应用指示如何呈现属性的信息，该呈现方式可能不同于大多数基础类型相同的属性。许多渲染提示会影响在定义该属性的对象类型上重新索引时的性能。例如，如果不希望任何用户在用户应用中搜索或排序 `start date` 属性，可以取消选择 `searchable` 和 `sortable` 渲染提示，从而提升 `Employee` 对象类型的重新索引性能。详细了解[渲染提示](/docs/foundry/object-link-types/metadata-render-hints/)。
* **可见性：** 向用户应用指示应如何突出显示该属性。`prominent` 属性会使应用优先向用户显示该属性。`hidden` 属性不会出现在用户应用中。默认情况下，`start date` 属性将具有 `normal` 可见性。

4. 要将共享属性保存到本体，请选择本体管理器右上角的 **保存**。
