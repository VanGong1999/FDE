<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/value-types-overview/
  原文标题: Documentation | Value types > Overview
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 值类型

**值类型**是围绕[字段类型](/docs/foundry/data-integration/datasets/#supported-field-types)的语义封装，包含元数据和约束，可增强类型安全、提高表达能力并提供额外上下文。值类型封装特定领域的数据类型，并以可在整个平台复用的方式执行数据验证。与对象类型、属性、链接类型或用于定义和构建 Palantir 本体（Ontology）的其他类型不同，值类型与平台中的[空间](/docs/foundry/security/orgs-and-spaces/#spaces)关联。一个空间只能容纳一个本体。值类型只能在其定义所在的空间中使用。默认本体中不能使用值类型。

数据集[字段类型](/docs/foundry/data-integration/datasets/#supported-field-types)和属性[基础类型](/docs/foundry/object-link-types/base-types/)对应编程语言中的基本类型。这些类型与领域无关，不提供任何领域上下文。相比之下，值类型能够捕获数据的上下文和语义，并将数据验证集中管理。用户直接从值类型定义并使用其含义，无需依赖列名或属性说明等周边信息。值类型还会在 Builder 数据管道和本体中对其数据强制执行验证约束，使数据集成人员和本体管理器能够确保数据流和模型采用正确的语义类型。

例如，用户可以定义一个“email”值类型，并为它设置正则表达式约束，以确保使用该值类型的任何属性都表示有效的电子邮件地址。随后，该值类型可以复用于多个对象类型和数据管道，无需为每个此类属性重复编写验证逻辑。此外，每个使用该值类型的属性都会被明确理解为包含电子邮件地址。

由于值类型旨在复用于多个数据管道和对象类型，因此它们需要经过[权限控制](/docs/foundry/object-link-types/value-types-permissions/)，以确保用户能够在需要的位置应用这些类型；同时还需要进行[版本管理](/docs/foundry/object-link-types/value-types-versions/)，以处理破坏性修改和非破坏性修改。

首先，了解如何[创建新值类型](/docs/foundry/object-link-types/create-value-type/)，或在属性上[使用现有值类型](/docs/foundry/object-link-types/use-value-type/)。
