<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/overview/
  原文标题: Documentation | Action types > Overview
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 操作类型

在 Palantir 本体（Ontology）中，用户可以执行操作来更改对象、属性和链接。操作是一个单一事务，依据用户定义的逻辑更改一个或多个对象的属性。操作使用户能够围绕总体目标处理和管理数据，而无需专注于具体的属性编辑。

**操作类型**是对用户可一次性执行的对象、属性值和链接更改或编辑集合的定义。它还包括提交操作时发生的副作用行为。

**示例：**

您可以创建一个 `Assign Employee` 操作类型，用于定义用户如何更改给定 `Employee` 对象的 `role` 属性值。该操作类型可以要求定义参数，使用户能够以标准化表单输入新角色，并且可以包含相关规则，用于定义如何在 `Employee` 对象与新的 `Manager` 对象之间自动创建链接。

该操作还可以：

* 包含一个通知副作用，将变更通知给原管理者和新任管理者。
* 验证经授权的员工（例如人力资源部门员工）可以执行此操作。

设置这些参数后，例如，HR 员工便可执行操作，将 "Melissa Chang" 切换为 "Product Manager" `role`。

Foundry 本体并非抽象数据模型，而是将每个本体概念映射到组织的实际数据，使这一数据资产能够支持现实世界中的应用。随着用户决策和洞察通过编辑本体被记录下来，数据资产的内容会日益丰富，价值也会不断提升。

用户执行操作时，对对象、属性值和链接所做的任何更改都会提交到本体中，并反映在所有用户应用中。同样，相同的操作逻辑和验证机制可以在所有面向用户的应用中提供，从而确保对本体的编辑保持一致。纳入用户编辑内容的最新对象数据版本将记录在对象类型的回写数据集中。

要开始使用，请了解如何 [创建操作类型](/docs/foundry/action-types/getting-started/) 和 [浏览其他操作类型](/docs/foundry/action-types/explore-action-types/)，或了解 [规则](/docs/foundry/action-types/rules/)、[参数](/docs/foundry/action-types/parameter-overview/) 和 [提交条件](/docs/foundry/action-types/submission-criteria/)。
