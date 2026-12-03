<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/ontology-anti-patterns/
  原文标题: Documentation | Ontology building > Ontology design: Anti-patterns
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# 本体设计：反模式

即使是经验丰富的本体设计人员，也可能落入一些常见的设计陷阱。这些陷阱起初看似合理，却会随着本体的不断扩展而造成严重问题。本节将识别反复出现的反模式，解释其产生原因，并提供切实可行的指导，帮助您避免或解决这些问题。

避免这些反模式有助于构建一个能够准确表示业务领域的本体，降低维护成本，并支持强大的跨职能工作流。

| 反模式 | 说明 | 解决方案 |
|-------------|-------------|----------|
| [系统孤岛](#anti-pattern-system-silos) | 为每个源系统分别创建对象类型。 | 在数据管道中合并数据；创建统一的对象类型。 |
| [大杂烩](#anti-pattern-the-kitchen-sink) | 将不必要的技术性列作为属性纳入模型。 | 有意识地梳理属性；排除 ETL 元数据。 |
| [部门孤岛](#anti-pattern-department-silos) | 每个部门都创建自己的共享实体版本。 | 创建共享对象类型；使用属性和链接表示部门特定的数据。 |
| [上帝对象](#anti-pattern-the-god-object) | 使用一个对象类型表示多个不同的实体。 | 创建不同的对象类型；使用接口表示共有特征。 |
| [万能锤](#anti-pattern-the-golden-hammer) | 对所有问题都过度依赖单一工具（例如操作类型、数据管道或函数），而不是选择合适的能力。 | 根据任务选择合适的工具：使用批处理或流式数据管道处理数据，使用操作支持人工决策，使用自动化进行事件驱动的响应，使用函数实现复杂的实时逻辑。 |
| [操作泛滥](#anti-pattern-action-sprawl) | 创建许多仅包含单个属性的操作，而不是设计内聚的业务操作。 | 围绕业务操作进行设计，将相关更改整合为有意义的工作流。 |
| [时光机](#anti-pattern-the-time-machine) | 将历史版本建模为独立的对象或对象类型。 | 每个实体使用单个对象，并关联历史或修订对象以及时间序列属性。 |
| [不当命名](#anti-pattern-the-misnomer) | 为本体元素使用含糊、泛化或误导性的名称。	| 使用具体、描述性的名称；对含义不明确的属性加以限定；按照关系为链接命名。 |

## 反模式：系统孤岛

如果根据数据来源的源系统，为同一现实实体分别创建对象类型，而不是对实体本身进行建模，就会产生系统孤岛。

### 常见原因

* 不同团队负责不同的源系统，并且各自独立构建
* 不确定如何合并来自多个来源的数据
* 希望保留系统特定字段，却未决定哪些字段至关重要

### 示例

您的组织在三个系统中拥有员工数据：一个人力资源系统、一个徽章门禁系统和一个项目管理工具。您没有创建一个统一的 `Employee` 对象类型，而是创建了：

* `HR System Employee`
* `Badge System Employee`
* `Project Management Employee`

### 问题

| 问题 | 影响 |
|---------|--------|
| 现实视图碎片化 | 最终用户无法查看员工的统一视图；必须浏览多个对象类型才能了解完整情况。 |
| 重复投入 | 对于概念上相同的实体，必须多次构建操作类型、链接类型和应用。 |
| 数据不一致 | 同一名员工在不同对象类型中可能存在相互冲突的信息，且没有明确的权威数据源。 |
| 维护复杂 | 对业务逻辑的更改必须在所有系统特定的对象类型中重复实施。 |

### 解决方案

创建一个表示现实实体的统一对象类型，并使用数据管道将来自多个源系统的信息合并为一个统一的底层数据集。

```
✗ Avoid                          ✓ Prefer
─────────────────────────────    ─────────────────────────────
HR System Employee               Employee
Badge System Employee         →  (backed by merged dataset
Project Management Employee      from all three systems)
```

要实现这一点：

1. 确定跨系统唯一标识实体的主键（例如，员工 ID）。
2. 构建一个转换，将所有源系统的数据连接起来。
3. 为冲突值定义明确的优先级规则（例如，HR 系统是职位名称的权威来源）。
4. 创建一个以合并后数据集为支撑的单一对象类型。

***

## 反模式：什么都往里装

这种反模式（也称为“除了厨房水槽，什么都往里装”）是指对象类型包含外部系统中与本体场景无关的多余列，从而用技术性构件使数据模型变得杂乱。

### 常见原因

* “以防万一”的心态（保留日后可能派上用场的字段）
* 未能明确哪些字段具有实际意义
* 未经过梳理，直接映射源系统
* 因排除某些列而担心丢失数据

### 示例

从 CRM 系统集成创建 `Customer` 对象类型时，所有可用列都被纳入其中：

* customer\_id ✓
* customer\_name ✓
* email ✓
* \_crm\_extracted\_at ✗
* \_crm\_received\_at ✗
* \_crm\_batched\_at ✗
* \_crm\_sequence ✗
* \_crm\_table\_version ✗
* \_crm\_internal\_record\_id ✗
* last\_etl\_update\_timestamp ✗

### 问题

| 问题 | 影响 |
|----------|--------|
| 混淆 | 最终用户会在业务数据旁看到无关的技术字段。 |
| 性能下降 | 多余的属性会增加数据规模、计算量和索引大小，并拖慢搜索速度。 |
| 洞察受阻 | 重要的业务属性被系统元数据淹没。 |

### 解决方案

有针对性地梳理属性。仅包含具有明确业务意义且对工作流有用的列。

决定包含哪些属性时，请遵循以下准则：

| 包含 | 排除 |
|----------|----------|
| 业务标识符（客户 ID、订单编号） | 数据管道元数据 |
| 便于阅读的属性（名称、描述） | 不具有业务意义的内部系统 ID |
| 与业务流程相关的日期 | 仅与数据工程相关的时间戳 |
| 过滤或操作所需的状态字段 | 用于排查数据管道问题的审计列

要实现这一点：

1. 逐一审查每个列并询问：“是否有人需要查看、搜索或按此字段过滤？”
2. 将技术元数据保留在底层数据集中以供排查问题使用，但不要将其公开为属性。
3. 使用属性可见性设置，隐藏那些必须存在但很少需要使用的边界属性。
4. 记录每个属性存在的原因以及使用它的人员。

***

## 反模式：部门孤岛

当不同部门各自创建同一对象类型的不同版本时，就会出现部门孤岛现象，导致本体支离破碎，反映的是组织结构，而非真实的业务情况。

### 常见原因

* 各部门孤立地开展工作，缺乏跨职能协调
* 每个团队都认为自己对客户的视角是独有的
* 缺乏治理机制或集中的本体设计权责
* 团队希望对“自己的”数据拥有自主权和控制权

### 示例

多个部门需要使用客户数据，并且各自创建了自己的对象类型：

* 销售团队创建 `Sales Customer`
* 支持团队创建 `Support Customer`
* 财务团队创建 `Billing Customer`
* 营销团队创建 `Marketing Contact`

这四个对象类型都表示同一个现实世界实体：客户。

### 问题

| 问题 | 影响 |
|---------|--------|
| 缺少单一事实来源 | 不同部门掌握的客户信息相互冲突。 |
| 无法实现跨职能工作流 | 很难快速回答“显示此客户在销售、支持和计费方面的所有互动”等问题。 |
| 重复开发 | 每个部门都会构建重复的操作、链接和应用程序。 |
| 治理噩梦 | 数据质量问题不断增多；在一个对象类型中实施的修复不会同步到其他对象类型。 |

### 解决方案

创建可服务于多个部门的共享对象类型，并在需要时使用属性和链接来捕获特定部门的信息。

```
✗ Avoid                          ✓ Prefer
─────────────────────────────    ─────────────────────────────
Sales Customer                   Customer
Support Customer           →       ├── salesStatus (property)
Billing Customer                   ├── supportTier (property)
Marketing Contact                  ├── billingAccountId (property)
                                   └── Links to:
                                       ├── Sales Opportunities
                                       ├── Support Tickets
                                       └── Invoices
```

要实施此方案：

1. 识别跨越部门边界的实体。
2. 成立跨职能工作组，以定义共享对象类型。
3. 使用属性在共享对象上捕获特定部门的特征。
4. 使用链接类型将共享对象连接到特定部门的对象（例如 `Customer` → `Support Ticket`）。
5. 如果各部门需要对同一底层实体采用不同的“视图”，可以使用对象视图，或者精心构建 Workshop 和 OSDK 应用程序。
6. 如果特定属性只能由特定团队访问，则使用受限视图。

***

## 反模式：上帝对象

“上帝对象”反模式是指用一个对象类型承载多个截然不同的现实世界实体，导致该对象类型臃肿、混乱且难以维护。

### 常见原因

* 因表面相似性而过度抽象（“它们都是资产”）
* 希望尽量减少对象类型的数量
* 构建之前缺少清晰的实体定义
* 随着更多用例被添加到现有对象类型中，范围不断蔓延

### 识别信号

* 某个对象类型包含大量经常为 null 的属性
* 属性的含义会随另一个属性的值而变化（例如类型或类别）
* 查看对象时，你会问自己“这究竟是什么 `[Object]`？”
* 业务规则和校验需要依据对象“类型”编写大量条件逻辑

### 示例

你创建了一个 `Asset` 对象类型，本意是表示“有价值的一切”，最终却将以下内容全部纳入其中：

* 实体设备（卡车、机械设备）
* 软件许可证
* 房地产
* 金融工具
* 员工（作为“人力资产”）

该对象类型有 150 多个属性，对于任何给定对象而言，其中大多数均为 null；而价值、位置和状态等属性的含义，完全取决于该对象代表的是哪种“资产”。

### 问题

| 问题 | 影响 |
|---------|--------|
| 语义混乱 | 最终用户无法理解 `Asset` 究竟代表什么。 |
| 数据稀疏 | 大多数对象的大多数属性均为 null，导致数据难以解读。 |
| 无法进行有效校验 | 由于不同实体类型的规则各不相同，因此无法强制执行业务规则。 |
| 搜索体验不佳 | 搜索 `Assets` 时会返回各种互不相关的内容。 |
| 操作类型复杂度高 | 操作必须使用复杂的条件逻辑处理差异极大的实体类型。 |

### 解决方案

为不同的现实世界实体分别创建不同的对象类型。当实体确实具有共同的属性或行为时，使用接口对这些共享特征进行建模。

```
✗ Avoid                          ✓ Prefer
─────────────────────────────    ─────────────────────────────
Asset                            Equipment
  - assetType                    Vehicle
  - assetSubtype                 Software License
  - value                  →     Property (Real Estate)
  - location                     Financial Instrument
  - status
  - 145 more properties...       Interface: Depreciable Asset
                                   - purchaseDate
                                   - purchaseValue
                                   - depreciationSchedule
```

要实现这一点：

1. 列出该对象类型当前所代表的各个不同现实实体。
2. 为每个不同的实体创建独立的对象类型。
3. 识别真正共有的属性和行为。
4. 使用接口来建模跨对象类型的共有特征。
5. 将现有对象迁移到适当的新对象类型。

***

## 反模式：金锤

“金锤”反模式是指过度依赖单一工具来解决所有问题，即使其他方式更适合特定任务。该名称源自一句谚语：[“如果你手里只有一把锤子，那么所有东西看起来都像钉子” ↗](https://en.wikipedia.org/wiki/Law_of_the_instrument)。

这种反模式通常表现为：在更适合使用数据管道的工作中过度使用操作类型，为本应由事件驱动自动化处理的逻辑构建数据管道，或者为更适合在转换中预先计算的计算编写函数。

### 常见原因

* 由于团队熟悉且经常使用某个工具，因而过度依赖该工具
* 希望让最终用户能够“控制”计算何时执行
* 对整个平台（包括数据管道、自动化、函数和定时构建）不够熟悉
* 只从某一个层面进行思考（本体优先、数据管道优先或代码优先），而没有考虑完整的工具集

### 示例

**过度依赖操作类型：**

你需要为显示各地区总销售额的仪表板计算汇总指标。你没有使用数据管道预先计算这些指标，而是创建了一个名为 `Calculate Regional Sales Totals` 的操作类型，要求最终用户手动触发。结果通过该操作回写到对象。

**过度依赖数据管道：**

当传感器读数超过阈值时，由数据管道创建告警对象。你希望自动将该告警分配给值班工程师并发送通知。你没有使用对新对象作出反应的自动化，而是构建了额外的数据管道逻辑，尝试确定负责人并将分配结果写入底层数据集，从而将运营工作流逻辑混入数据集成中。

**过度依赖函数：**

你将 `fullName` = `firstName` + `lastName` 这样的简单属性派生实现为由函数支持的列。这会增加运行时开销，还需要维护一个代码仓库；而实际上，一个简单的数据管道 `concat` 表达式就足够了。

### 问题

| 问题 | 影响 |
|---------|--------|
| 可扩展性限制 | 每种工具都有不同的执行限制；使用错误的工具会很快触及上限。 |
| 不必要的复杂性 | 在错误的层面维护逻辑会增加需要管理的组成部分。 |
| 用户负担 | 最终用户必须执行平台本可自动处理的步骤。 |
| 性能问题 | 通过操作或函数进行的实时计算比预先计算的数据管道结果更慢。反之，定时数据管道对于事件驱动的响应又过于缓慢。 |
| 调试困难 | 当逻辑位于错误的层面时，故障更难诊断和解决。 |

### 解决方案

根据具体用例选择适合的工具：

| 工具 | 最适合 | 不适合 |
|------|----------|---------------|
| 操作类型 | 人工决策、由用户发起的一个或多个对象的编辑，以及应立即生效的输入驱动型更改。 | 批处理计算、计划更新，以及无需人工参与的事件驱动型响应。 |
| 数据管道（批处理） | 批处理数据、聚合、数据清洗、数据丰富，以及按计划或数据到达时间预计算派生值。 | 对单个对象更改的实时响应，以及需要人工输入的逻辑。 |
| 数据管道（流式） | 持续、低延迟的数据处理；随着源数据到达，结果必须保持最新（实时仪表板、实时状态跟踪、持续数据丰富）。 | 批处理已足够应对的低频更新、需要人工输入的逻辑，以及对本体级事件的响应（请使用自动化）。 |
| 自动化 | 对本体更改的事件驱动型响应（对象创建、属性更新、计划触发），无需用户参与即可编排操作或通知。 | 繁重的数据处理、复杂的多数据集连接，以及需要人工判断的逻辑。 |
| 函数 | 跨多个对象的复杂实时计算、验证逻辑，以及依赖实时本体状态且无法预计算的派生值。 | 可在数据管道中计算的简单派生，以及大型数据集的批处理。 |
| 调度 | 重复执行的数据管道构建，以及基于时间或事件的数据刷新编排。 | 实时响应单个对象级别的更改。 |

应用此指导的示例：

```
✗ Avoid                                          ✓ Prefer
──────────────────────────────────────────────   ──────────────────────────────────────────────
Action: "Calculate Regional Sales"          →    Pipeline that aggregates sales data daily
                                                 into a "Regional Sales Summary" object type.

Action: "Standardize Address Format"        →    Pipeline that cleanses addresses on ingestion.

Action: "Update Inventory Status"           →    Pipeline that sets status based on quantity
(based on quantity thresholds)                   thresholds during each sync.

Action: "Assign Risk Score"                 →    Pipeline or model that calculates risk scores
(using a formula)                                and writes to the backing dataset.

Pipeline that assigns alerts to on-call     →    Automation that triggers an "Assign Alert"
engineers by writing to the backing dataset      action when a new "Alert" object is created.

Pipeline that sends a notification when     →    Automation that monitors for the condition
an object meets a condition                      and sends a notification or triggers an action.

Batch pipeline polling every minute for     →    Streaming pipeline that continuously processes
new IoT sensor readings                          sensor data as it arrives.

Function-backed column for                  →    Pipeline that computes fullName = firstName
fullName = firstName + " " + lastName         + " " + lastName in the backing dataset.

Scheduled pipeline running every minute     →    Automation that reacts to the specific object
to check for objects needing follow-up           change and triggers the follow-up immediately.
```

要实现此操作：

1. **在创建操作类型之前**，先问：“这是否需要人工判断或用户输入？”如果不需要，它很可能应该放在数据管道或自动化中。
2. **在向数据管道添加逻辑之前**，先问：“这是一项数据转换，还是一项运营工作流？”数据清洗、聚合和充实属于数据管道。分配工作、发送通知以及对单项更改作出响应则属于自动化。
3. **在编写函数之前**，先问：“这是否可以在底层数据管道中预先计算？”如果结果只取决于源数据列，且不需要实时遍历本体，则应在上游完成计算。
4. **在构建轮询数据管道之前**（即每隔 N 分钟运行一次以检测更改），先问：“自动化能否直接响应此事件？”自动化可以近实时地响应本体更改，而无需承担定时构建的开销。如果需求是从源系统持续处理数据，请考虑改用流式数据管道。
5. **在默认选择批处理数据管道之前**，先问：“这些数据是否需要保持持续最新？”如果使用方依赖低延迟的数据新鲜度，流式数据管道可以避免批处理调度带来的妥协。
6. **使用自动化**来弥合“某项内容发生变化”与“某项操作应当执行”之间的差距，无需用户点击按钮或轮询数据管道。

***

## 反模式：操作泛滥

当创建了许多范围狭窄、每个都只修改单个属性的操作类型，而不是设计能够代表有意义业务操作的 cohesive 操作时，就会出现操作泛滥。

### 常见原因

* 将操作视为数据库列更新，而非业务操作
* 逐步构建操作，却未考虑整体用户体验
* 未理解操作可以将多项属性更改打包在一起
* 模仿传统应用开发中的 CRUD 操作

### 征兆

* 单一对象类型对应的操作类型超过 10 个
* 多个操作始终按顺序执行
* 操作名称读起来像 `Set [Property]` 或 `Update [Property]`
* 终端用户抱怨完成一项任务需要过多步骤

### 示例

对于某个 `Employee` 对象类型，你没有创建有意义的业务操作，而是创建了：

* `Update Employee First Name`
* `Update Employee Last Name`
* `Update Employee Email`
* `Update Employee Phone`
* `Update Employee Department`
* `Update Employee Manager`
* ……以及另外 20 个仅修改单一属性的操作

### 问题

| 问题 | 影响 |
|---------|--------|
| 体验不堪重负 | 终端用户面对冗长且杂乱的操作列表，难以找到正确的操作。 |
| 工作流割裂 | 简单的更新需要提交多个操作才能完成一项业务任务。 |
| 缺乏统一的业务表达 | 操作无法映射到现实世界中的流程，导致本体不直观。 |
| 审计轨迹零散 | 更改历史分散在许多小型操作中，让人难以理解发生了什么以及为什么发生。 |

### 解决方案

围绕业务操作而非数据库更新来设计操作类型。创建能够将相关更改打包为有意义工作流的操作。

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
Update Employee First Name                 Update Employee Contact Information
Update Employee Last Name            →       - firstName
Update Employee Email                        - lastName
Update Employee Phone                        - email
                                             - phone

Update Employee Department                 Transfer Employee to New Department
Update Employee Manager              →       - newDepartment
Update Employee Location                     - newManager
                                             - newLocation
                                             - effectiveDate

Create Employee Record                     Onboard New Employee
Set Employee Start Date              →       - All required fields for a new hire
Assign Employee Badge                        - Triggers downstream workflows
Assign Employee Equipment                    (badge assignment, equipment request)
```

要实现这一点：

1. 梳理涉及更改对象数据的实际业务流程。
2. 将相关的属性变更归组为单个操作，以表示这些流程。
3. 使用操作参数，在一个内聚的操作中支持可选字段。
4. 根据业务操作命名操作：`Transfer Employee`、`Approve Purchase Order`、`Escalate Support Ticket`。
5. 使用操作规则和验证逻辑，在操作内强制执行业务约束。

***

## 反模式：时间机器

“时间机器”反模式是指将实体的历史版本建模为独立的对象或对象类型，而不是使用时间序列数据、快照或适当的版本管理策略。

### 常见原因

* 希望保留每次变更的完整历史记录
* 对如何在 Ontology 中建模时态数据存在误解
* 将文件版本管理的思维模式（v1、v2、v3）套用于对象设计
* 未意识到时间序列属性或关联历史记录模式

### 识别指标

* 对象类型中包含多个对象，它们表示同一现实实体在不同时间点的状态
* 存在类似 `version`、`revision` 或 `isCurrent` 的属性，用于区分副本
* 对象数量随变更次数而非实体数量成比例增长
* 最终用户无法确定应引用或链接到哪个对象

### 示例

要跟踪 `Contract` 的变更，你创建：

* 将 `Contract v1`、`Contract v2`、`Contract v3` 作为同一对象类型中的独立对象
* 更糟的是：将 `Contract 2023`、`Contract 2024`、`Contract 2025` 分别创建为每一年的独立对象类型

每个“版本”都是合同的完整副本，只是属性值略有不同，而指向其他对象的链接（例如 `Vendor` 或 `Department`）也会在所有版本中重复出现。

### 问题

| 问题 | 影响 |
|---------|--------|
| 对象数量爆炸 | 每次变更都会创建一个新对象，使 Ontology 迅速膨胀并产生冗余数据。 |
| 当前状态不明确 | 难以确定哪个版本是“当前”版本或权威版本。 |
| 链接不明确 | 指向合同的链接变得不清晰；`Vendor` 或 `Department` 应链接到哪个版本？ |
| 报表复杂 | 跨时间段的报表需要依赖过滤和去重逻辑，容易出错。 |

### 解决方案

每个实体使用单个对象，并通过属性表示当前状态。将历史变更存储在单独关联的对象类型中，启用编辑历史记录，或利用时间序列属性。

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
Contract v1 (object)                       Contract (single object per contract)
Contract v2 (object)                 →       - currentValue
Contract v3 (object)                         - currentStatus
                                             - effectiveDate
— OR —                                       - Links to:
                                               └── Contract Amendments
Contract 2023 (object type)                        - amendmentDate
Contract 2024 (object type)                        - previousValue
Contract 2025 (object type)                        - newValue
                                                   - changeReason
```

要实现这一点：

1. 对每个现实世界实体使用单个对象，并使用反映当前状态的属性。
2. 创建单独的链接对象类型（例如 `Contract Amendment` 或 `Contract History`），以记录历史变更。
3. 对于变化频繁且需要按时间跟踪的值，使用时间序列属性。
4. 如有需要，使用后端数据集或编辑历史记录来维护完整的历史记录，以供审计追踪使用。

***

## 反模式：误称

“误称”反模式是指为对象类型、属性和链接类型使用含糊、笼统或误导性的名称，无法清晰传达其含义，从而导致整个本体中出现混淆和误解。

### 常见原因

* 使用只有自己看得懂、其他人却无法理解的缩写名称
* 直接沿用源系统中的列名，未作任何转换
* 追求简短，而非清晰明了
* 缺乏命名约定或治理标准
* 假设上下文会让含义不言自明

### 识别迹象

* 最终用户经常询问“这个属性是什么意思？”或“这是哪种 `[Object]`？”
* 同一个名称可能合理地指向多个不同概念
* 属性名称只是诸如 `value`、`type`、`status`、`date` 或 `name` 之类的笼统单词，没有任何限定说明
* 链接类型使用“related to”之类的通用标签，却未说明关系的具体性质

### 示例

你创建了以下名称含义模糊的本体元素：

* 对象类型：`Item`（是什么类型的条目？产品？订单明细行？库存项目？）
* 属性：`value`（货币金额？数量？分数？评级？）
* 属性：`type`（什么的类型？有哪些有效值？）
* 属性：`date`（创建日期？修改日期？截止日期？生效日期？）
* 链接类型：`Item` → `Related Item`（两者之间有什么关系？父子关系？替代品？配件？）

最终用户遇到这些名称时，只能猜测其含义，或者查阅文档以了解数据实际代表的内容。

### 问题

| 问题 | 影响 |
|---------|--------|
| 误解 | 最终用户无法在没有额外上下文的情况下理解本体，从而导致分析或决策出错。 |
| 陡峭的学习曲线 | 新团队成员必须花费大量时间，才能理解这些含糊名称的实际含义。 |
| 依赖文档 | 文档由补充性资料变成必需资料，而且很快就会过时。 |
| 跨团队混淆 | 不同团队会对同一组含糊名称产生不同理解，导致使用方式不一致。 |

### 解决方案

为所有本体元素使用具体且具有描述性的名称。名称应当能够自我说明，让任何人在无需额外上下文的情况下都能理解其含义。

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
Object type: Item                    →     Object type: Product
                                           Object type: Sales Order Line Item
                                           Object type: Warehouse Inventory Record

Property: value                      →     Property: monetaryValue
                                           Property: quantityOnHand
                                           Property: riskScore

Property: type                       →     Property: productCategory
                                           Property: serviceTier

Property: date                       →     Property: orderPlacedDate
                                           Property: contractEffectiveDate

Link: Item → Related Item            →     Link: Product → Purchasing Customer
                                           Link: Employee → Supervisor
                                           Link: Equipment → Manufacturing Facility
```

要实现这一点：

1. 在构建前制定命名约定，并通过治理审查强制执行这些约定。
2. 使用具体且具有描述性的名称：`Product`、`Sales Order Line Item`、`Warehouse Inventory Record`。
3. 限定含义不明确的属性：`monetaryValue`、`quantityOnHand`、`riskScore`。
4. 通过链接名称说明关系：`Purchasing Customers`、`Manufacturing Facility`、`Supervisor`。
5. 为所有 Palantir 本体（Ontology）元素添加描述，说明其含义和有效值。
6. 与最终用户共同审查名称，确保这些名称直观且无歧义。

## 构建成功的本体

本指南中描述的反模式十分常见，但完全可以避免。专注于以下根本最佳实践——对现实而非系统进行建模、有意识地策划属性、跨团队协作，以及为每项任务选择合适的工具——你就能构建出可随组织需求扩展的本体。

请记住，有效的本体设计是一个迭代过程。首先定义清晰的实体，尽早让利益相关方参与进来，并根据实践结果持续完善模型。遇到挑战时，请回顾本指南中的原则，判断是否出现了反模式，并在其发展至难以更改之前及时纠正。使用[真实的业务问题作为验收测试](/docs/foundry/ontology/ontology-design-validation/#sourcing-real-business-questions)，确认整改措施能让人们和智能体更容易使用本体。
