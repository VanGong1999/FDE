<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/
  原文标题: Documentation | Action types > Overview
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 操作类型

在 Palantir 本体（Ontology）中，用户可以通过执行操作更改对象、属性和链接。操作是基于用户定义的逻辑，更改一个或多个对象属性的单次事务。操作使用户能够围绕整体目标而非具体的属性编辑来处理和管理数据。

**操作类型**是对用户可一次性执行的一组对象、属性值和链接更改或编辑的定义。它还包括提交操作时产生的副作用行为。

**示例：**

您可以创建一个 `Assign Employee` 操作类型，用于定义用户如何更改给定 `Employee` 对象的 `role` 属性值。该操作类型可以要求提供参数定义，使用户能够通过标准化表单输入新角色，并且可以包含相关规则，用于定义如何在 `Employee` 对象与新的 `Manager` 对象之间自动创建链接。

该操作还可以：

* 包含一项通知副作用，用于将此次更改通知原管理者和新任管理者。
* 验证获授权的员工（例如人力资源部门员工）是否能够执行该操作。

例如，设置这些参数后，HR 员工便可执行操作，将 "Melissa Chang" 切换为 "Product Manager" `role`。

Foundry 本体并非仅仅是一个抽象数据模型；它将每个本体概念映射到组织的实际数据，使这一数据资产能够为现实世界中的应用提供支持。随着用户决策和洞察以本体编辑的形式被捕获，这一数据资产会不断丰富并提升价值。

用户执行操作时，对对象、属性值和链接所做的任何更改都会提交到本体，并反映在所有用户应用中。同样，同一套操作逻辑和验证机制可以在所有面向用户的应用中提供，从而确保对本体进行一致的编辑。纳入用户编辑后的最新对象数据将记录在对象类型的回写数据集中。

要开始使用，请了解如何[创建操作类型](/docs/foundry/action-types/getting-started/)以及[探索其他操作类型](/docs/foundry/action-types/explore-action-types/)，或了解[规则](/docs/foundry/action-types/rules/)、[参数](/docs/foundry/action-types/parameter-overview/)和[提交条件](/docs/foundry/action-types/submission-criteria/)。
