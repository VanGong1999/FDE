<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/property-metadata/
  原文标题: Documentation | Properties > Metadata reference
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 元数据参考

属性在本体（Ontology）中使用以下元数据表示：

* **ID：** 属性的唯一标识符，主要用于配置应用程序时引用该属性。例如，`start-date` 可以是开始日期属性的 ID。
* **显示名称：** 用户应用程序中，任何访问此属性值的人所看到的名称。例如，`start date` 属性的显示名称可以是 `Start date`。
* **描述：** 关于该属性的说明性文本，用户应用程序中的任何人都可以读取。例如，`start date` 属性的描述可以是 `The day the employee began new hire training`。
* **RID：** 为 Foundry 中的每个资源自动生成的唯一标识符。属性在平台各处的错误消息中都会引用其 RID。
* **状态：** 向用户和其他本体构建者指示该属性在开发流程中所处阶段的信号。它可以是 `active`、`experimental` 或 `deprecated`。默认情况下，`start date` 属性的状态为 `experimental`。有关 [状态](/docs/foundry/object-link-types/metadata-statuses/) 的更多信息，请参阅。
* **API 名称：** 在代码中以编程方式引用属性时使用的名称。例如，`start date` 属性的 API 名称可以是 `startDate`。有关 [API 名称（TSv1）](/docs/foundry/functions/api-objects-links/) 的更多信息，请参阅。
* **键：** 指示该属性是对象类型的标题键还是主键。
  * **标题键**是充当此类型对象显示名称的属性。例如，将 `full name` 属性设置为 `Employee` 对象类型的标题键后，将使用该属性的值作为每个相应 `Employee` 对象的显示名称，例如名义上的员工“Melissa Chang”和“Diego Rodriguez”。
  * **主键**是充当对象类型每个实例唯一标识符的属性，这意味着底层数据源中的每一行在此属性上的值都必须不同。例如，可以使用 `employee number` 属性的值将组织中的“Melissa Chang”识别为一名唯一员工。
* **基础类型：** 指示该属性的值类型，并确定用户应用程序中可用的操作集合。例如，`start date` 属性的基础类型为 `date`。用户应用程序将允许您使用此属性配置时间线组件。
* **值格式化：** 根据属性的基础类型，可以对属性应用数字格式、日期和时间格式、用户 ID 和资源 ID 格式，将其原始值转换为用户应用程序中更易读的版本。有关 [值格式化](/docs/foundry/object-link-types/value-formatting/) 的更多信息，请参阅。
* **条件格式化：** 设置在属性上的规则，用于决定该属性值在面向用户的应用程序中的呈现方式（例如着色、对齐等）。例如，您可以在 `full name` 属性上设置一条规则：如果 `start date` 属性的值早于 2 周前，则将其值显示为绿色，以便在用户应用程序中标识新员工。有关 [条件格式化](/docs/foundry/object-link-types/conditional-formatting/) 的更多信息，请参阅。
* **类型类别：** 由用户应用程序解释的附加元数据。有关 [类型类别](/docs/foundry/object-link-types/metadata-typeclasses/) 的更多信息，请参阅。
* **渲染提示：** 向用户应用程序指示如何呈现属性的信息，该呈现方式可能不同于同一基础类型下的大多数属性。许多渲染提示都可用于影响属性所属对象类型重建索引的性能。例如，如果您预计没有用户会在用户应用程序中搜索或排序 `start date` 属性，则可以取消选择 `searchable` 和 `sortable` 渲染提示，从而提升 `Employee` 对象类型的重建索引性能。有关 [渲染提示](/docs/foundry/object-link-types/metadata-render-hints/) 的更多信息，请参阅。
* **可见性：** 向用户应用程序指示如何突出显示该属性。`prominent` 属性会使应用程序首先向用户显示该属性。`hidden` 属性不会出现在用户应用程序中。默认情况下，`start date` 属性的可见性为 `normal`。

[进一步了解如何在本体中创建和配置属性，以及属性元数据的验证要求。](/docs/foundry/object-link-types/create-object-type/)

## 支持有限的属性基础类型

某些属性基础类型的支持有限。这些类型标有 `Limited support` 标签，您可以在属性基础类型选择器中看到该标签。

* `byte`：
  * 此类型的属性无法在操作类型中使用。
* `float`：
  * 此类型的属性无法在操作类型中使用。
* `short`：
  * 此类型的属性无法在操作类型中使用。
* `vector`：
  * 只能通过 [KNN (TSv1)](/docs/foundry/functions/api-object-sets/#k-nearest-neighbors-knn)] 查询向量。
  * 最大向量维度为 2048。

有关操作类型中支持的属性类型的限制，请参阅[支持的属性类型文档](/docs/foundry/action-types/scale-property-limits/#supported-property-types)]。
