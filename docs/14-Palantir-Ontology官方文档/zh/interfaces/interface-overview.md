<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/interfaces/interface-overview/
  原文标题: Documentation | Interfaces > Overview
  所属栏目: interfaces
  抓取时间: 2026-12-02
-->
# 接口

**接口**是一种本体类型，用于描述对象类型的结构及其能力。接口支持以一致的方式对具有共同结构的对象类型进行建模和交互。例如，`Facility` 接口可以包含 `Facility Name` 和 `Location` 属性。`Facility` 可以由 `Airport`、`Manufacturing Plant` 或 `Maintenance Hangar` 等对象类型实现，这些对象类型各自还可以包含额外的类型特定属性。


通过使用 `Facility` 接口，工作流既可以整体与 `Airport`、`Manufacturing Plant` 和 `Maintenance Hangar` 对象类型交互，也可以分别与它们交互，而无需了解这些对象类型的具体细节。此外，如果引入了实现 `Facility` 接口的新对象类型，工作流将立即与这些新对象类型兼容，无需额外重构。

查看[当前支持级别](/docs/foundry/interfaces/interface-overview/#current-levels-of-support)，了解可以在平台的哪些位置使用接口。

## 接口功能

接口由接口属性、[链接类型约束](/docs/foundry/interfaces/interface-link-types-overview/)、[操作类型约束](/docs/foundry/interfaces/interface-action-type-constraints/) 以及关于接口的[元数据](/docs/foundry/interfaces/interface-metadata/)组成。接口属性可以直接在接口上定义（推荐），也可以使用[共享属性](/docs/foundry/object-link-types/shared-property-overview/)定义。一个接口可以由多个对象类型实现。

与编程语言中的接口类似，您可以[扩展接口](/docs/foundry/interfaces/extend-interface/)，以创建继承原接口属性的子接口，然后向子接口添加新的、更具体的属性。随后，对象类型可以[实现该接口](/docs/foundry/interfaces/implement-interface/)，以表明其符合接口定义。对象类型可以实现多个接口，以用于不同的工作流。接口还可以扩展多个其他接口，包括本身扩展了其他接口的接口，从而形成通过多层接口继承的属性。

## 接口与对象类型之间的差异

在本体中，接口与对象类型在功能和风格上均存在差异。

对象类型是具体的；其模式由共享属性或本地属性定义，以包含属性值的数据集为后端，并且可以实例化为对象。

相比之下，接口是抽象的；其模式由接口属性定义，不由数据集提供后端支持，并且不能直接实例化，而必须作为特定对象类型进行实例化。

在风格上，平台通过在图标周围绘制虚线，将接口与对象类型区分开来。


## 接口的可搜索性

每个接口都会配置为可搜索或不可搜索。可搜索性决定能否一次性查询接口的所有对象，以及可实现该接口的对象类型数量。新接口默认设为可搜索。

| | 可搜索 | 不可搜索 |
|---|---|---|
| 在单个对象集中对接口的所有对象进行搜索、过滤和排序 | 支持 | 不支持 |
| 将某个实现该接口的对象类型的对象集强制转换为该接口后使用 | 支持 | 支持 |
| 实现该接口的对象类型数量上限 | 90 | 5,000 |

**可搜索接口**让你能够以接口本身为起点创建对象集，例如 [Workshop（低代码应用构建器）中的基于接口的对象集](/docs/foundry/workshop/ontology-interfaces/#create-an-interface-based-object-set)。生成的对象集会搜索实现该接口的每个对象类型。由于每次查询都会涵盖所有实现该接口的对象类型，可搜索接口最多只能由 90 个对象类型实现。

**不可搜索接口**最多可由 5,000 个对象类型实现，但你无法一次性查询该接口下的所有对象。相反，请从一个或多个特定的、实现了该接口的对象类型构成的对象集开始。然后 [将其转换为该接口](/docs/foundry/workshop/ontology-interfaces/#cast-as-an-interface-or-object-type)，通过接口的属性和链接来操作该对象集。如果你希望许多对象类型采用一致的结构，但不需要统一搜索这些对象类型，请使用不可搜索接口。

计算实现上限时，每个实现该接口的对象类型都会被计入，无论该对象类型是直接实现该接口，还是通过实现扩展该接口的接口来间接实现它。

你可以在 [本体管理器](/docs/foundry/ontology-manager/overview/)的接口元数据面板中，通过 **可搜索** 开关查看和更改接口是否可搜索。要按搜索能力查找接口，请在接口页面上使用 **支持对象集搜索** 筛选器。

:::callout{theme="warning" title="将接口更改为不可搜索"}
一次性查询接口中所有对象的工作流依赖于接口可搜索这一特性。例如 Workshop 和本体 SDK 应用中基于接口的对象集。在将接口设为不可搜索之前，请更新这些工作流，使其改为从实现该接口的特定对象类型开始。
:::

## 接口权限

接口权限通过 [本体角色](/docs/foundry/object-permissioning/ontology-permissions-legacy/#ontology-roles)进行管理。

## 当前支持级别

随着对接口这一本体类型的支持不断扩展，接口在 Palantir 平台各应用和服务中的可用性会有所不同。

接口目前支持以下应用和服务：

* **[本体管理器](/docs/foundry/ontology-manager/overview/)：** 定义、编辑和实现接口。
* **[Marketplace](/docs/foundry/marketplace/overview/)：** 打包和安装接口。
* **[函数](/docs/foundry/functions/overview/)：** TypeScript v2 函数。

接口在以下应用和服务中仅部分受支持：

* **[操作](/docs/foundry/action-types/overview/)：** 定义操作，以创建、修改、删除或链接实现该接口的对象。针对接口的操作类型约束目前处于测试阶段，可用于定义实现同一接口的各对象类型应具备的操作能力。
* **[Object Set Service](/docs/foundry/object-backend/overview/#object-set-service-oss)：** 按接口搜索和排序对象。按接口进行聚合的支持正在开发中。对接口链接类型的支持也正在开发中。
* **[本体 SDK](/docs/foundry/ontology-sdk/overview/)：** 将接口用作与实现接口的对象类型交互的 API 层。支持情况因语言而异；目前支持 TypeScript，对 Java 和 Python 的支持正在开发中。
* **[Workshop](/docs/foundry/workshop/ontology-interfaces/)：** 创建基于接口的对象集，并在受支持的组件中使用接口属性。组件的支持情况有所不同，因此某些组件会将基于接口的对象集视为基于对象类型的对象集。

接口正在积极开发中，但尚不支持以下功能：

* **[函数](/docs/foundry/functions/overview/)：** TypeScript v1 和 Python 函数

## 入门使用接口

要为您的本体添加接口，您可以[创建](/docs/foundry/interfaces/create-interface/)新接口或[扩展](/docs/foundry/interfaces/extend-interface/)现有接口。一旦拥有接口，您随后可以使用结构适当的对象类型[实现](/docs/foundry/interfaces/implement-interface/)该接口，或[编辑](/docs/foundry/interfaces/edit-interface-definition/)该接口，以随着您的本体不断演进，更好地适应您的组织需求。
