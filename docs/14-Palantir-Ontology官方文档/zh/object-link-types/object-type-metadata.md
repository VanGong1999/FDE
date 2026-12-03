<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/object-type-metadata/
  原文标题: Documentation | Object types > Metadata reference
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 元数据参考

对象类型在 Palantir 本体（Ontology）中通过以下元数据表示：

* **ID：** 对象类型的唯一标识符，主要用于在配置应用程序时引用该类型的对象。例如，`employee` 可以是 `Employee` 对象类型的 ID。
* **RID：** 为 Foundry 中每个资源自动生成的唯一标识符。对象类型的 RID 会在整个平台的错误消息中被引用。
* **图标：** 用作对象类型视觉标识符的图片和颜色。当用户查看该类型的对象时，该标识符会显示在用户应用程序中。例如，可以使用人物图标来表示 `Employee` 对象类型。
* **显示名称：** 任何访问用户应用程序中该类型对象的人都会看到的名称。例如，`Employee` 对象类型的显示名称可以是 `Employee`。
* **复数显示名称：** 任何访问用户应用程序中多个该类型对象的人都会看到的名称。例如，`Employee` 对象类型的复数显示名称可以是 `Employees`。
* **描述：** 任何人都可以在用户应用程序中阅读的、有关该对象类型的说明文字。例如，`Employee` 对象类型的描述可以是 `All full-time and part-time employees of Organization X`。
* **组：** 组是帮助您对对象类型进行分类的标签。例如，`Employee` 对象类型可以属于 `HR` 和 `Employee 360` 组。
* **API 名称：** 在代码中以编程方式引用对象类型时使用的名称。例如，`Employee` 对象类型的 API 名称可以是 `Employee`。详细了解 [API 名称（TSv1）](/docs/foundry/functions/api-objects-links/)。
* **可见性：** 向用户应用程序指示应如何突出显示对象类型。`prominent` 对象类型会使应用程序优先向用户显示该对象类型。`hidden` 对象类型不会出现在用户应用程序中。默认情况下，`Employee` 对象类型的可见性为 `normal`。
* **状态：** 向用户和其他本体构建者发出的信号，用于说明对象类型在开发流程中所处的阶段。其状态可以是 `active`、`experimental` 或 `deprecated`。默认情况下，`Employee` 对象类型的状态为 `experimental`。详细了解 [状态](/docs/foundry/object-link-types/metadata-statuses/)。
* **索引状态：** 对象类型及其底层数据源上次重新索引的状态。其状态可以是 `success`、`failed` 或 `not started`。详细了解 [索引状态](/docs/foundry/object-databases/object-storage-v1/)。
* **回写：** 用于指示是否已为对象类型生成回写数据集，以及是否允许最终用户编辑该类型的对象；后者可以是 `enabled` 或 `disabled`。详细了解 [回写数据集](/docs/foundry/object-link-types/allow-editing/)。

[详细了解如何在本体中创建和配置对象类型，以及对象类型元数据的验证要求。](/docs/foundry/object-link-types/create-object-type/)

[详细了解属性（对象类型的特征）。](/docs/foundry/object-link-types/properties-overview/)
