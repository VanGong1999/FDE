<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/interfaces/
  原文标题: Documentation | Interfaces > Overview
  所属栏目: interfaces
  抓取时间: 2026-12-02
-->
# 接口

**接口**是一种本体类型，用于描述对象类型的结构及其能力。接口可让具有共同结构的对象类型以一致的方式建模和交互。例如，`Facility` 接口可以包含 `Facility Name` 和 `Location` 属性。`Facility` 可以由 `Airport`、`Manufacturing Plant` 或 `Maintenance Hangar` 等对象类型实现，每个对象类型还可以包含额外的类型特定属性。


通过使用 `Facility` 接口，工作流可以聚合或独立地与 `Airport`、`Manufacturing Plant` 和 `Maintenance Hangar` 对象类型交互，而无需了解这些对象类型的具体细节。此外，如果引入实现 `Facility` 接口的新对象类型，工作流将立即兼容这些新对象类型，无需额外重构。

查看[当前支持级别](/docs/foundry/interfaces/interface-overview/#current-levels-of-support)，进一步了解有关在平台中使用接口的更多信息。

## 接口功能

接口由接口属性、[链接类型约束](/docs/foundry/interfaces/interface-link-types-overview/)、[操作类型约束](/docs/foundry/interfaces/interface-action-type-constraints/) 和有关接口的[元数据](/docs/foundry/interfaces/interface-metadata/)组成。接口属性可以在接口本地定义（推荐），也可以使用[共享属性](/docs/foundry/object-link-types/shared-property-overview/)定义。一个接口可以由多个对象类型实现。

与编程语言中的接口非常相似，您可以[扩展接口](/docs/foundry/interfaces/extend-interface/)，创建继承原接口属性的子接口，然后向子接口添加新的、更具体的属性。对象类型随后可以[实现该接口](/docs/foundry/interfaces/implement-interface/)，表示其符合接口定义。对象类型可以实现多个接口，以用于不同的工作流。接口还可以扩展多个其他接口，包括本身又扩展了其他接口的接口，从而形成通过多层接口继承的属性。

## 接口与对象类型之间的差异

本体中的接口与对象类型在功能和风格上均存在差异。

对象类型是具体的：其模式由共享属性或本地属性定义，由包含属性值的数据集提供支持，并且可以实例化为对象。

相较之下，接口是抽象的：其模式由接口属性定义，不由数据集提供支持，且不能直接实例化，必须实例化为特定的对象类型。

在风格上，平台中的接口图标外围使用虚线，以在视觉上与对象类型区分开来。


## 接口可搜索性

每个接口都配置为可搜索或不可搜索。可搜索性决定您能否一次查询某个接口的所有对象，以及可实现该接口的对象类型数量。新建接口默认情况下可搜索。

| | 可搜索 | 不可搜索 |
|---|---|---|
| 在单个对象集中搜索、过滤和排序该接口的所有对象 | 支持 | 不支持 |
| 将某个实现该接口的对象类型的对象集转换为该接口 | 支持 | 支持 |
| 可实现该接口的最大对象类型数量 | 90 | 5,000 |

**可搜索接口**允许你直接从接口本身创建对象集，例如 [Workshop（低代码应用构建器）中的基于接口的对象集](/docs/foundry/workshop/ontology-interfaces/#create-an-interface-based-object-set)。创建的对象集可搜索所有实现该接口的对象类型。由于每次查询都会涵盖所有实现该接口的对象类型，因此可搜索接口最多支持 90 个实现该接口的对象类型。

**不可搜索接口**最多可由 5,000 个对象类型实现，但你无法一次性查询该接口下的所有对象。请先从包含一个或多个特定实现类型的对象集开始，然后 [将其转换为该接口](/docs/foundry/workshop/ontology-interfaces/#cast-as-an-interface-or-object-type)，通过接口的属性和链接来使用该对象集。如果你希望众多对象类型具有一致的结构，但不需要将它们放在一起搜索，请使用不可搜索接口。

实现数量上限的计算方式如下：无论是直接实现该接口，还是通过实现扩展该接口的其他接口来实现该接口，所有相应对象类型均计入其中。

你可以在 [本体管理器](/docs/foundry/ontology-manager/overview/)的接口元数据面板中，通过 **可搜索** 开关查看和更改接口是否可搜索。要按可搜索性查找接口，请在接口页面上使用 **支持对象集搜索** 过滤器。

:::callout{theme="warning" title="将接口更改为不可搜索"}
一次性查询接口中所有对象的工作流依赖于接口可搜索。例如，Workshop（低代码应用构建器）和本体 SDK 应用程序中基于接口的对象集。在将接口更改为不可搜索之前，请先更新这些工作流，使其改为从特定实现对象类型开始。
:::

## 接口权限

接口通过 [本体角色](/docs/foundry/object-permissioning/ontology-permissions-legacy/#ontology-roles)授予权限。

## 当前支持级别

随着接口本体类型支持的扩展，其在 Palantir 平台中的可用性会有所不同。

接口目前支持以下应用程序和服务：

* **[本体管理器](/docs/foundry/ontology-manager/overview/)：** 定义、编辑和实现接口。
* **[Marketplace](/docs/foundry/marketplace/overview/)：** 打包和安装接口。
* **[Functions](/docs/foundry/functions/overview/)：** TypeScript v2 函数。

接口在以下应用程序和服务中仅获得部分支持：

* **[Actions](/docs/foundry/action-types/overview/)：** 定义用于创建、修改、删除对象或链接实现接口的对象的操作。接口操作类型约束仍处于 beta 阶段，可用于定义实现该接口的各对象类型所应具备的操作能力。
* **[Object Set Service](/docs/foundry/object-backend/overview/#object-set-service-oss)：** 按接口搜索和排序对象。按接口聚合的支持仍在开发中。接口链接类型的支持仍在开发中。
* **[本体 SDK](/docs/foundry/ontology-sdk/overview/)：** 将接口用作与实现接口的对象类型交互的 API 层。各语言的支持程度不同；目前支持 TypeScript，Java 和 Python 的支持仍在开发中。
* **[Workshop（低代码应用构建器）](/docs/foundry/workshop/ontology-interfaces/)：** 创建基于接口的对象集，并在受支持的组件中使用接口属性。不同组件的支持程度不同，因此某些组件会将基于接口的对象集视为基于对象类型的对象集。

接口仍在积极开发中，但以下功能尚不支持接口：

* **[Functions](/docs/foundry/functions/overview/)：** TypeScript v1 和 Python 函数

## 接口入门

要为您的 Palantir 本体（Ontology）添加接口，您可以[创建](/docs/foundry/interfaces/create-interface/) 新接口或[扩展](/docs/foundry/interfaces/extend-interface/) 现有接口。拥有接口后，您可以使用形状适当的对象类型[实现](/docs/foundry/interfaces/implement-interface/)该接口，或[编辑](/docs/foundry/interfaces/edit-interface-definition/)该接口，使其更好地适应您的组织以及本体的演进。
