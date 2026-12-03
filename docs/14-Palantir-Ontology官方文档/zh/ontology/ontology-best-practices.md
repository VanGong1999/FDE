<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/ontology-best-practices/
  原文标题: Documentation | Ontology building > Ontology design: Best practices
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# 本体（Ontology）设计：最佳实践

设计良好的本体能够为您的组织创建统一、直观的表示形式，从而实现无缝的数据集成、跨职能协作以及强大的分析能力。本节既提供了一套便于快速查阅的设计指南，也深入阐述了支撑这些指南的核心设计原则。

## 设计指南

以下指南是进行本体设计时的实用检查清单。在适用的情况下，每项指南都基于一项[核心设计原则](#core-design-principles)、[反模式](/docs/foundry/ontology/ontology-anti-patterns/)或[结构性建议](/docs/foundry/ontology/ontology-structural-guidance/)。

1. **对现实进行建模，而非对系统进行建模：** 对象类型应表示现实世界中的实体，而不是各个源系统或部门的表示形式。
   * **设计原则：** [领域驱动设计](#1-domain-driven-design)
2. **有意识地策划：** 每项属性都应具有明确的业务或技术价值。
   * **结构性建议：** [规范化和派生属性](/docs/foundry/ontology/ontology-structural-guidance/#normalization-and-derived-properties)
3. **跨团队协作：** 本体设计应让多个部门或团队的利益相关者参与其中。团队各自为政是造成重复建设的主要原因之一。
   * **设计原则：** [不要重复自己](#2-do-not-repeat-yourself-rule-of-three)
4. **保持对象类型专注：** 每个对象类型都应表示一种明确定义的实体。
   * **设计原则：** [领域驱动设计](#1-domain-driven-design)
5. **选择正确的工具：** 对人工或智能体决策使用操作类型，对自动化转换使用数据管道。
   * **反模式：** [金锤谬误](/docs/foundry/ontology/ontology-anti-patterns/#anti-pattern-the-golden-hammer)
6. **使用接口实现抽象：** 当多个实体具有共同特征时，应使用接口对这种抽象进行建模，而不是创建宽泛且稀疏的对象类型。
   * **设计原则：** [组合优于深层继承结构](#4-composition-over-deep-hierarchies)
7. **记录您的决策：** 在本体管理器中记录对象类型、属性和链接。
8. **根据真实的业务问题进行验证：** 开展基于任务的分析演练，确认人员和智能体能够浏览本体，并利用本体支持重要决策。
   * **验证指南：** [本体设计：验证](/docs/foundry/ontology/ontology-design-validation/)

## 核心设计原则

这四项原则源自政府、商业实施中丰富的现场经验，并按优先级顺序呈现。若各项原则之间发生冲突，应优先遵循优先级更高的原则。

| 优先级 | 原则 | 核心思想 |
|-------------|-------------|----------|
|1	|[领域驱动设计](#1-domain-driven-design)	|对现实世界进行建模，而非对源数据进行建模。|
|2	|[不要重复自己](#2-do-not-repeat-yourself-rule-of-three)	|如果您三次构建了相同内容，请对其进行重构。|
|3	|[开放扩展，封闭修改](#3-open-for-extension-closed-for-modification)	|保护核心模型，同时让构建者能够对其进行扩展。|
|4	|[组合优于深层继承结构](#4-composition-over-deep-hierarchies)	|通过接口支持多重继承，并保持各部分可插拔。|

在任何决策中，都应始终将实际考量纳入其中。有关更多信息，请参阅[实用主义和权衡](#pragmatism-and-tradeoffs)一节。

### 1. 领域驱动设计


**本体对现实世界进行建模，而非对源数据进行建模。**

对象应表示具有语义意义的现实世界概念（例如 `Patient`、`WorkOrder` 或 `Vessel`），而不是数据库表、API 响应或电子表格标签页。链接应表示真实关系（“这位患者到访过这家医疗机构”），而不是连接键或外键产生的技术产物。

当被要求“对数据集进行本体化”时，不要急于将列 1:1 映射为属性，也不要认为这样就完成了工作。[大杂烩](/docs/foundry/ontology/ontology-anti-patterns/#anti-pattern-the-kitchen-sink)反模式会生成一个仅反映源系统架构怪癖、而非实用语义的本体。设计良好的本体应让用户或 AI 智能体能够毫无阻碍地浏览和使用，因为其结构与他们思考自身领域的方式相一致。

#### 反模式

* 对象类型反映的是源系统表，而不是领域实体
* 未经过筛选和整理，便将属性从源列 1:1 映射而来
* 名称沿用源系统的命名约定（`dtLastInspMod`），而不是业务语言（`lastInspectionDate`）
* 对象模型的设计源于观察数据，而非理解领域
* 将包含多个实体的单条源数据行建模为单一对象类型

#### 示例

一个包含 `order_id`、`customer_name`、`customer_email`、`product_sku` 和 `quantity` 列的 CSV，至少描述了三个现实世界实体，而非一个：

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
OrderData                                  Order
  - order_id                                 - order_id
  - customer_name                            - quantity
  - customer_email                →          - Links to → Customer, Product
  - product_sku
  - quantity                               Customer
                                             - name
(One object type mirroring the CSV)          - email

                                           Product
                                             - sku

                                           (Three object types modeling the domain)
```

#### 反模式的影响

|问题	|影响|
|-|-|
|模型不直观	|由于结构与用户和 AI 智能体思考领域的方式不一致，他们无法自然地浏览本体。|
|与源系统脆弱耦合	|源系统中的架构变更会破坏本体的使用方，因为本体映射了源结构，而非对其进行抽象。|
|遗漏关系	|以列形式嵌入的实体（例如订单上的 `customer_name`）无法作为独立实体进行链接、搜索或推理。|
|复用性差	|由单一系统的架构塑造的对象类型，很难被其他团队或用例采用。|

#### 最佳实践

1. **在查看源架构之前，先识别现实世界实体：** 与领域利益相关方协作，确定哪些概念至关重要。单个数据集通常会描述多个实体。
2. **区分身份与观测：** 如果一行数据表示关于某个实体的测量或事件，那么该实体和这项观测很可能属于不同的对象类型。
3. **为人类理解而命名：** API 名称应直观且具备自我说明性。应优先使用 `person.children`，而非 `person.linkedChildPersonObjects`。应优先使用 `equipment.lastInspectionDate`，而非 `equipment.dtLastInspMod`。
4. **先对领域建模，再映射数据：** 先理解领域，再设计对象模型，最后将源数据映射到该模型中。不要直接观察数据并复制其形态。
5. **将非语义类型标记为隐藏：** 如果特定工作流需要非语义类型（即服务于技术目的，而非对现实世界领域实体进行建模的类型），应将其标记为隐藏，以保持本体默认视图的简洁。这些类型仍可供构建者在构建应用时使用。

### 2. 不要重复自身（三条规则）


**如果你把同一个东西构建了三遍，就该重构了。**

重复的对象类型、冗余的属性以及复制粘贴的工作流，不仅会增加维护负担，也会给需要围绕本体（Ontology）进行推理的人类和 AI 智能体带来上下文管理问题。目标是让每个概念都只有一种规范表示，让对该概念的每项操作都只有一条规范工作流。三次法则是落实这一原则的实用触发条件：一个实例可能是偶然，两个实例已经构成模式，出现三个实例就意味着该重构了。

#### 反模式

* 多个对象类型共享相同的属性集合和相似的链接
* 相同的派生属性逻辑或操作逻辑出现在多个类型中
* 不同团队出于略有不同的目的创建了近乎相同的对象类型
* 不同类型之间存在仅有细微差异的复制粘贴式工作流

#### 示例

三个团队各自创建了与客户相关的对象类型，其结构相互重叠：

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
Sales Customer                             Customer (single canonical type)
  - name                                     - name
  - email                                    - email
  - phone                                    - phone
                                             - salesStatus
Support Customer                   →         - supportTier
  - name                                     - billingAccountId
  - email
  - phone                                 — OR, if shapes are genuinely distinct —

Billing Customer                           Interface: CustomerBase
  - name                                     - name
  - email                                    - email
  - phone                                    - phone

(Three types, three sets of actions,       Implemented by: SalesLead, SupportContact,
 three maintenance burdens)                BillingAccount
```

#### 反模式的影响

|问题	|影响|
|-|-|
|维护负担	|任何变更都必须在每个重复项中同步落实。遗漏更新会导致各副本之间出现漂移。|
|上下文不明确	|用户和 AI 智能体无法判断几个近乎相同的类型中哪一个才是规范类型。|
|行为不一致	|重复的操作逻辑或派生属性逻辑会随着时间推移而分化，产生相互冲突的结果。|
|开发投入浪费	|各团队以略有不同的形式重复构建相同内容，而不是围绕一个共享模型开展协作。|

#### 最佳实践

1. **审查重复项：** 如果多个对象类型具有共同的结构（相同的属性、相似的链接、相似的操作），应评估是将它们合并为一个类型并通过某个区分性属性加以区分，还是让它们实现一个共享接口。
2. **整合共享逻辑：** 如果相同的派生属性逻辑或操作逻辑出现在多个类型中，应将其提取到接口或共享函数中。
3. **统一各团队自行创建的副本：** 当不同团队创建了近乎相同的对象类型时，应将其统一为单一规范表示，并应用适当的安全或过滤机制。
4. **应用三次法则：** 出现一个重复项或许可以接受，出现两个就是警告信号，出现三个就意味着该重构了。

### 3. 对扩展开放，对修改封闭


**保护核心模型，让构建者能够对其进行扩展。**

一旦某个对象类型、接口或工作流经过实战检验并投入生产，其核心结构就应当保持稳定。组织内的其他开发者和团队应能够在此基础上继续构建，例如添加实现某个接口的新对象类型，或添加使用现有对象的新工作流，而无需修改核心模型。

#### 反模式

* 对已有对象类型频繁进行破坏性变更，并波及依赖这些类型的应用
* 新用例需要修改现有核心类型，而不是对其进行扩展
* 团队需要编辑共享接口或操作，以满足特定团队的需求
* 针对某个团队扩展的安全变更会无意中影响其他使用方

#### 示例

一个核心 `Equipment` 对象类型和一个 `Inspectable` 接口已在生产环境中使用。新团队需要跟踪某些设备的认证数据：

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
Modify the core Equipment type:            Extend without modifying core:

Equipment                                  Equipment (unchanged)
  - serialNumber                             - serialNumber
  - manufacturer                             - manufacturer
  - certificationAuthority   (new)   →       - Links to → Equipment Certification
  - certificationExpiry      (new)
  - certificationStatus      (new)         Equipment Certification (new linked type)
  - lastCertAudit            (new)           - certificationAuthority
                                             - certificationExpiry
(Four new properties, null for all           - certificationStatus
 non-certified equipment, existing           - lastCertificationAudit
 consumers must handle the change)
                                           New interface: Certifiable
                                             - certificationStatus
                                             - certificationExpiry

                                           (Core type untouched, new capability
                                            added via linked type and interface)
```

#### 反模式的影响

|问题	|影响|
|-|-|
|破坏性变更	|修改核心类型可能会破坏整个组织中依赖这些类型的应用、操作和工作流。|
|范围蔓延	|核心类型会为每个新用例不断累积属性和逻辑，最终演变成[上帝对象](/docs/foundry/ontology/ontology-anti-patterns/#anti-pattern-the-god-object)。|
|所有权纠缠	|多个团队修改同一个核心类型，从而产生合并冲突和责任归属不明确的问题。|
|安全泄漏	|在没有清晰边界的情况下扩展核心类型，可能会无意中扩大数据访问范围。|

#### 最佳实践

1. **确定核心内容：** 判断哪些属性和链接确实是实体不可或缺的基础，并加以锁定。
2. **为扩展而设计：** 创建核心类型和接口时，应预见到其他人会在此基础上进行构建。为链接的扩展类型和新的接口实现预留空间。
3. **扩展而非修改：** 向现有模型添加内容时，应考虑新增内容应放在核心类型上，还是放在扩展上（新的链接对象类型、新的接口实现或新的属性命名空间）。
4. **强制执行安全边界：** 核心数据模型应具有定义明确的安全边界，以确保扩展本体时不会无意中扩大访问权限。

### 4. 组合优于深层层次结构


**优先通过接口实现多重继承。保持组件的可插拔性。**

Foundry 的本体通过接口支持多重继承，因此实体可以组合来自多个专注型抽象的行为，而不是采用单继承链。

#### 反模式

* 深层单继承链，其中子类型仅仅用于组合父类型的能力
* 诸如 `SchedulableBuilding` 或 `InspectableVehicle` 之类的“组合”类型，将两个不相关的概念合并到同一个类型中
* 工作流与特定对象类型紧密耦合，而实际上可以基于共享接口运行
* 为实体添加新能力时，需要重构继承链

#### 示例

一个 `Arena` 需要既是构建单元，也是可调度的资源：

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
Deep single-inheritance:                   Composed interfaces:

Asset                                      Interface: Building
  └── PhysicalAsset                          - address
        └── Building                         - squareFootage
              └── SchedulableBuilding
                    └── Arena              Interface: SchedulableResource
                                             - schedulingCalendar
(Every new combination of capabilities       - bookingPolicy
 requires a new intermediate type.
 A SchedulableWarehouse would need         Arena implements both:
 yet another branch.)                        Building + SchedulableResource
                                             - arenaName
                                             - seatingCapacity

                                           (Adding SchedulableWarehouse only
                                            requires implementing the same two
                                            interfaces — no new hierarchy needed.)
```

#### 反模式的影响

|问题	|影响|
|-|-|
|组合爆炸	|能力的每一种新组合，都需要在层级中新增一个中间类型。|
|脆弱的层级结构	|对父类型的更改会以不可预测的方式级联影响所有后代类型。|
|复用能力有限	|基于链条中某个特定类型构建的工作流，无法复用于具有相同能力的其他类型。|
|语义失真	|人为构造的父类型（如 `SchedulableBuilding`）无法反映现实世界中的概念，违反了[领域驱动设计原则](#1-domain-driven-design)。|

#### 最佳实践

1. **围绕能力或角色设计接口：** 使用聚焦于特定行为或属性集的接口，如 `Inspectable`、`Schedulable`、`Billable` 或 `Depreciable`。
2. **使用分类法接口进行聚合：** 分类法身份接口（例如由 `Aircraft`、`Vessel`、`GroundVehicle` 实现的 `MilitaryAsset`）尤其适合用于下钻调查或类似的聚合工作流。
3. **在工作流中面向接口：** 构建操作、函数和应用程序时，应尽可能面向接口。基于 `SchedulableResource` 接口构建的工作流无需修改即可适用于竞技场、会议室和车辆。
4. **采用组合而非继承：** 当实体需要具备多种能力时，应实现多个接口，而不是将其插入深层单继承链中。

## 务实取舍

**这些原则是指导原则，而非法律。**

现实世界中的约束，包括截止日期、遗留系统、平台支持不完整以及用户技能水平不一，意味着理想的本体设计并不总能在短期内实现。请遵循以下指导原则来权衡取舍：

|指导原则	|详细说明|
|-|-|
|在不成为阻碍的前提下引导采用良好设计	|如果某项功能需要在紧迫的截止日期前完成，应先构建合理的实现，同时明确后续改进路径。|
|明确说明取舍	|在建议采用捷径时，应说明牺牲了什么，以及在什么情况下这一点可能产生影响。例如，反规范化在当前规模下可能完全够用，但如果对象数量增长到 10k 以上，可能需要重新评估。|
|优先采用增量改进，而非大规模重构	|一个虽不完美但已投入使用并持续创造价值的本体，优于一个理论上完美但仍处于设计阶段的本体。|
|守护关键不变量	|命名质量、语义清晰度和安全设计日后很难补救。可以在实现细节上妥协，但绝不能在这些问题上妥协。|

Palantir 本体（Ontology）是为您的组织提供支持的软件。请以对待生产代码库同样的谨慎态度对待它，但应优先考虑业务价值，而非追求完美。
