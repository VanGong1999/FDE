<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/
  原文标题: Documentation | Ontology building > Overview
  所属栏目: ontology
  抓取时间: 2026-12-02
-->

# 本体构建

Palantir **本体（Ontology）**是组织中的运营层。本体位于集成到 Palantir 平台中的数字资产（[数据集](/docs/foundry/data-integration/datasets/)、[虚拟表](/docs/foundry/data-integration/virtual-tables/)]和[模型](/docs/foundry/integrate-models/integrate-overview/)）之上，并将这些资产与现实世界中的对应实体连接起来；这些对应实体既包括工厂、设备和产品等实体资产，也包括客户订单或金融交易等概念。在许多场景中，本体充当组织的数字孪生体，既包含语义元素（对象、属性、链接），也包含实现各类用例所需的动态元素（操作、函数、动态安全机制）。

## 对象类型和链接类型

通过将现有数据源映射为本体中的**对象、属性和链接**，即可定义组织的语义。本体的功能远不止于数据编目或模式设计；它还允许您为最终用户的工作流构建稳健的基础，包括为所有字段提供丰富的元数据，并为所有变更提供细粒度的安全与治理机制。

了解如何创建本体的语义元素：[对象类型](/docs/foundry/object-link-types/object-types-overview/)和[链接类型](/docs/foundry/object-link-types/link-types-overview/)。

## 操作类型和函数

组织的动态机制——在遵守组织控制和治理要求的同时推动变更——通过本体中的**操作类型**和**函数**来定义。操作类型可用于捕获组织中操作人员提供的数据，或编排与现有系统相连接的决策流程；函数则提供了一种编写和演进任意复杂度业务逻辑的方式。

了解如何创建本体的动态元素：[操作类型](/docs/foundry/action-types/overview/)和[函数](/docs/foundry/functions/overview/)。

## 接口

**接口**是一种本体类型，用于描述对象类型的结构及其能力。接口为对象类型提供多态性，使您能够以一致的方式对具有共同结构的对象类型进行建模和交互。

详细了解[接口](/docs/foundry/interfaces/interface-overview/)。

## 为决策提供支持

投资于本体的目标，是推动组织在大规模运营中做出更好的决策。为此，本体与 Palantir 面向用户的分析和运营工具深度集成：用户可以创建可复用的对象视图、在对象浏览器中搜索感兴趣的对象、在 Quiver 中执行复杂分析、在 Workshop（低代码应用构建器）中构建高质量应用，等等。

[详细了解如何在面向用户的应用中发挥本体价值。](/docs/foundry/ontology/applications/)]既然您已经了解相关理论，现在就通过 [Palantir Learning 门户上的课程 ↗](https://learn.palantir.com/deep-dive-creating-your-first-ontology)开始构建您的第一个本体。
