<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-backend/overview/
  原文标题: Documentation | Overview and getting started > Overview
  所属栏目: object-backend
  抓取时间: 2026-12-02
-->
# 本体架构

Foundry 本体是组织的运营层。本体位于已集成到 Foundry 的数字资产（数据集和模型）之上，并将其与现实世界中的对应实体连接起来；这些实体既包括工厂、设备和产品等实体资产，也包括客户订单或金融交易等概念。本体充当组织的数字孪生，包含支持各种类型用例所需的语义元素（对象、属性、链接）和动态元素（操作、函数、动态安全）。有关 Foundry 本体及其如何支持更优决策的更多信息，请参阅[本体文档](/docs/foundry/ontology/overview/)。

Foundry 本体由多项协同工作的服务提供支持，这些服务负责对本体中的对象进行索引、存储、查询和操作。本页概述本体后端架构。

## 功能组件与架构

Foundry 平台采用微服务架构，由多项服务共同构成本体后端。本体后端负责三项主要功能：

* **数据源管理**：为本体提供数据，并管理本体中的模式定义。
* **查询、搜索和聚合本体中的对象**，同时支持特定的过滤和权限控制。
* **编排对本体的写入**，其中包括对数据源进行索引，以及根据 Foundry 中作出的决策或执行的操作对本体对象进行编辑。

这些功能由构成本体后端的服务协同处理，具体包括：

* [Ontology Metadata Service (OMS)](#ontology-metadata-service-oms)
* [对象数据库](#object-databases)]
* [Object Set Service (OSS)](#object-set-service-oss)]
* [操作](#actions)]
* [Object Data Funnel](#object-data-funnel)]
* [对象上的函数](#functions-on-objects)]

### Ontology Metadata Service (OMS)

Ontology Metadata Service (OMS) 是一项顶层服务，用于定义现有本体实体的集合。该定义包括对象类型的元数据、描述对象类型之间各种关系的链接类型，以及能够以结构化、可控的方式修改对象数据的操作类型等。

有关 Foundry 本体核心概念的更多信息，请参阅[本体元数据文档](/docs/foundry/ontology/core-concepts/)。

### 对象数据库

对象数据库负责存储本体中已建立索引的对象数据，旨在为用户应用提供快速的数据查询和查询计算。除存储已索引数据外，对象数据库还负责对用户编辑进行索引、查询和编排。

**Object Storage v1 (Phonograph)** 是 Foundry 的旧版本体后端组件。**Object Storage v2** 是用于支撑本体的下一代标准数据存储。有关这些服务的更多信息，请参阅[下文](#evolution-of-the-ontology-backend)。

### Object Set Service (OSS)

Object Set Service (OSS) 负责从本体提供读取服务；OSS 允许其他 Foundry 服务和应用查询本体中的对象数据，以支持对象的搜索、过滤、聚合和加载。

#### 对象集

对象集是以列表形式组织的现实世界实体集合，保存后可供今后引用，并可在支持对象的各类 Foundry 应用中使用。对象集以资源形式保存，便于与协作者共享。

可以从定义方式（静态或动态）和对象后端中的当前状态（临时或永久）两个维度来描述对象集：

* **静态对象集：**静态对象集以主键列表的形式保存，无论输入数据发生任何变化，其内容都保持不变。

* **动态对象集：**动态对象集以创建对象集时所应用过滤条件的一种表示形式保存。当新数据与这些过滤条件匹配时，对象集将随之更新。

* **临时对象集：**临时对象集主要用于在平台中将对象集从一个应用程序或服务传递给另一个，并且只能由创建它们的用户访问。临时对象集的 RID 示例将显示为 `ri.object-set.main.temporary-object-set.37d7e171-2d11-4fcd-b031-9a0863f6f744`，并在 24 hours 内过期。

* **永久对象集：**永久对象集存储在对象后端中，以供日后查阅和在整个平台中使用。

### 操作

操作服务负责将用户编辑应用到对象数据库。操作提供了一种结构化方式来修改对象的属性值，并支持对用户编辑实施复杂的权限和条件。此外，操作可用于创建历史操作日志，以分析用户决策。

### Object Data Funnel

Object Data Funnel ("Funnel") 是 Object Storage v2 架构中的一个微服务，负责编排写入 Palantir 本体（Ontology）的数据。Funnel 从 Foundry 数据源（例如数据集、受限视图和流式数据源）以及用户编辑（来自操作）中读取数据，并将这些数据编入索引后写入对象数据库。Funnel 还会确保已编入索引的数据随底层数据源的更新而保持最新。

### 对象上的函数

函数使开发人员能够编写逻辑，这类逻辑可在仪表板和旨在支持决策流程的应用程序等运营场景中快速执行。

请参阅 [函数](/docs/foundry/functions/overview/)文档以了解更多信息。

## 本体后端的演进

本节介绍 Object Storage v1 (Phonograph) 的旧版架构以及更新后的 Object Storage v2 架构。

### Object Storage v1 (Phonograph) 架构 \[计划弃用\]

:::callout{theme="warning" title="Planned deprecation"}
Object Storage v1 (Phonograph) 正处于[计划弃用](/docs/foundry/platform-overview/development-life-cycle/)开发阶段，并将在 June 30, 2026 之后不可用。[将您的对象类型和链接类型迁移](/docs/foundry/object-backend/osv1-osv2-migration/)到 Object Storage v2。有关更多信息，请参阅 [Upgrade Assistant](/docs/foundry/upgrade-assistant/overview/) 中的 `Migrate object types and many-to-many link types from Object Storage v1 to v2`干预措施。
如果您对工作流中从 OSv1 到 OSv2 的迁移有任何疑问，请联系 Palantir Support。
:::

Object Storage v1 (Phonograph) 是 Foundry 最初的对象数据库，旨在索引和管理来自多种潜在数据模型的信息，同时确保本体中的对象数据遵循 Foundry 的安全模型。除了索引和存储数据之外，Object Storage v1 (Phonograph) 还会跟踪用户生成编辑的应用过程，通过搜索和聚合响应复杂的用户查询，并编排数据回写。

下图展示了 Object Storage v1 (Phonograph) 的架构。


### Object Storage v2 架构

随着 Foundry 能力不断增强，并逐步满足 Palantir 客户日益复杂的运营需求和不断增长的规模，Object Storage v2 基于第一性原理全新打造，以支持下一代由本体驱动的用例和工作流。

具体而言，新架构分离了 Object Storage v1 (Phonograph) 中原本整合在一起的不同关注维度，并在系统设计中解耦各项职责；通过分离负责数据索引和查询的子系统，Object Storage v2 可以更轻松地进行水平扩展，以满足未来的需求。

Object Storage v2 还集成了 [操作](/docs/foundry/action-types/overview/) 等附加服务，例如通过 [Object Data Funnel](#object-data-funnel) 实现。

Object Storage v2 支持的新功能和能力包括：

* 通过面向所有对象类型的增量对象索引（默认启用），显著提升本体数据索引性能。
* 单一对象类型的索引吞吐量提升至数百亿个对象的量级。
* 为多数据源对象类型提供更细粒度的对象权限，包括列级/属性级权限。
* 提升用户编辑吞吐量，支持在单次操作中编辑最多 10,000 个对象。如果需要启用更高的上限，请联系 Palantir 支持团队，为您的注册配置创建变更请求。
* 降低用户编辑延迟，并更快地查看用户编辑情况。
* 在对象类型发生破坏性模式变更后，能够迁移现有用户编辑。
* 借助对流式数据源的支持，将数据以低延迟索引到本体中。
* 每个对象类型最多支持 2000 个属性。
* 通过基于 Spark 的查询执行层，支持更大规模的 Search Around 查询和更准确的聚合结果。
  * 默认情况下，Search Around 的上限为 100,000 个对象。如果您的使用场景需要规模更大、超过 100,000 个对象的 Search Around 查询，请联系 Palantir 支持团队，获取有关如何启用此功能的说明。

下图架构图展示了 Object Storage v2 如何支撑本体运行。
