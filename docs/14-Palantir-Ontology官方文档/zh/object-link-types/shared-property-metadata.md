<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/shared-property-metadata/
  原文标题: Documentation | Shared properties > Metadata reference
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 元数据参考

在 Palantir 本体（Ontology）中，共享属性由以下元数据表示：

* **名称：** 共享属性的名称。
* **描述：** 关于共享属性的说明性文本，任何人都可以在用户应用中读取。例如，`start date` 共享属性的描述可以是 `The day the employee began new hire training`。
* **RID：** 为 Foundry 中的每个资源自动生成的唯一标识符。属性的 RID 会在整个平台的错误消息中被引用。
* **基础类型：** 指示该属性的值类型，并决定用户应用中可用的操作集。例如，`start date` 属性的基础类型为 `date`。用户应用将允许你使用此属性配置时间线小部件。
* **值格式化：** 根据属性的基础类型，可以对属性应用数值格式化、日期和时间格式化、用户 ID 及资源 ID 格式化，从而在用户应用中将其原始值转换为更易读的版本。了解有关[值格式化](/docs/foundry/object-link-types/value-formatting/)的更多信息。
* **类型类：** 由用户应用解释的附加元数据。了解有关[类型类](/docs/foundry/object-link-types/metadata-typeclasses/)的更多信息。
* **渲染提示：** 向用户应用指示如何呈现该属性，呈现方式可能与同一基础类型下的大多数属性不同。许多渲染提示可用于影响重新索引定义了该属性的对象类型时的性能。例如，如果你预期不会有任何用户在用户应用中搜索或排序 `start date` 属性，可以取消选择 `searchable` 和 `sortable` 渲染提示，从而提升 `Employee` 对象类型的重新索引性能。了解有关[渲染提示](/docs/foundry/object-link-types/metadata-render-hints/)的更多信息。
* **可见性：** 向用户应用指示应以何种醒目程度显示该属性。`prominent` 属性会使应用优先向用户显示该属性。`hidden` 属性不会出现在用户应用中。默认情况下，`start date` 属性的可见性为 `normal`。
* **使用情况：** 使用该共享属性的对象类型。例如，`start date` 属性可以由本体中的 `Employee`、`Contractor` 及其他对象类型使用。
