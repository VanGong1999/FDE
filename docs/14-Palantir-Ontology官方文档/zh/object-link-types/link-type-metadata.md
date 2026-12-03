<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/link-type-metadata/
  原文标题: Documentation | Link types > Metadata reference
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 元数据参考

链接类型在 Foundry 本体（Ontology）中通过以下元数据表示：

* **ID：** 链接类型的唯一标识符，主要用于在配置应用程序时引用该类型的链接。例如，`employee-employer` 可以是定义在 `Employee` 与 `Company` 对象类型之间的链接类型的 ID。
* **RID：** 为 Foundry 中每个资源自动生成的唯一标识符。链接类型的 RID 会在平台各处的错误消息中被引用。
* **状态：** 向用户和其他本体构建者发出的信号，用于说明链接类型当前处于开发流程的哪个阶段。它可以是 `active`、`experimental` 或 `deprecated`。默认情况下，`Employee → Employer` 链接类型的状态将为 `experimental`。有关详情，请参阅 [状态](/docs/foundry/object-link-types/metadata-statuses/)。
* **对象类型：** 通过链接类型定义关联的对象类型。例如，`Employee → Employer` 链接类型将引用 `Employee` 和 `Company` 对象类型。
* **基数：** 向应用程序指示链接类型中的每个对象类型对应一个对象还是多个对象。例如，在 `Employee → Employer` 链接类型中，Employee 对象类型的基数为 `many`，Company 对象类型的基数为 `one`，因为许多员工都链接到一个雇主。如果一名直接下属可以有多名经理，且一名经理也可以有多名直接下属，那么 `Direct Report ↔ Manager` 链接类型中的 Employee 对象类型将各自具有 `many` 的基数。
* **键：** 用于创建链接的属性或列。
  * 在一对一或一对多基数的链接类型中，一个对象类型的属性（外键）引用另一个对象类型的主键属性。外键与主键之间的这种引用定义了对象之间的链接。例如，在 `Employee → Employer` 链接类型中，`Employee` 对象类型可以具有一个 `employer ID` 属性（外键），该属性引用 `Company` 对象类型的 `company ID` 属性（主键）。
  * 在多对多基数的链接类型中，包含成对主键的表定义了对象之间的链接。这些链接类型必须指定连接表，并映射这些键，以告知应用程序连接表中的哪些列对应链接类型中各对象类型的主键。例如，为 `Direct Report ↔ Manager` 链接类型提供底层支持的连接表可能包含成对的 `employee numbers`，每一对表示一个 `Direct Report ↔ Manager` 链接。
* **显示名称：** 在用户应用程序中访问此类型的链接时显示给用户的名称。链接类型的每一侧都有一个显示名称。链接类型的一侧表示 *指向* 该对象类型的链接。例如，在 `Employee → Employer` 链接类型中，`Employee` 对象类型的显示名称为 `Employee`，`Company` 对象类型的显示名称为 `Employer`。
* **复数显示名称：** 在用户应用程序中访问此类型的链接时，针对关联有多个对象类型的一侧显示的名称。例如，在 `Employee → Employer` 链接类型中，`Employee` 对象类型的复数显示名称为 `Employees`，而 `Company` 对象类型没有复数显示名称，因为每名员工只能对应一家公司。
* **API 名称：** 在代码中以编程方式引用链接类型时使用的名称。链接类型某一侧的 API 名称可用于返回该类型的对象。例如，如果 `Employee → Employer` 链接类型 Employee 一侧的 API 名称是 `employee`，那么调用 `Company.employee.get()` 将返回与这些 `Company` 对象相链接的 `Employee` 对象。详细了解 [API 名称（TSv1）](/docs/foundry/functions/api-objects-links/)。
* **可见性：** 用于指示用户应用程序应如何醒目地显示链接类型的某一侧（即 *指向* 该侧对象类型的链接）。链接类型中标为 `prominent` 的一侧会使应用程序优先向用户显示链接类型的这一侧。链接类型中标为 `hidden` 的一侧不会出现在用户应用程序中。默认情况下，链接类型的 Employee 和 Company 两侧的可见性均为 `normal`。
* **类型类：** 由用户应用程序解释的附加元数据。详细了解 [类型类](/docs/foundry/object-link-types/metadata-typeclasses/)。

[详细了解如何在本体中创建和配置链接类型，以及链接类型元数据的验证要求。](/docs/foundry/object-link-types/create-link-type/)

[详细了解属性（对象类型的特征）。](/docs/foundry/object-link-types/properties-overview/)
