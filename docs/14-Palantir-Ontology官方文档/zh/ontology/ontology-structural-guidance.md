<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/ontology-structural-guidance/
  原文标题: Documentation | Ontology building > Ontology design: Structural guidance
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# 本体设计：结构化指导

以下各节将指导如何在本体中组织属性、关系和访问控制。

## 规范化与派生属性

**每个事实只存储一次。使用派生属性提升便利性。**

反规范化数据（将链接对象的值复制到父对象上）可能存在风险。当数据源发生变化时，每一份副本都必须更新。规范化可以保持数据一致，而派生属性则让你享受反规范化访问的便利，同时无需承担维护成本。

并非所有计算值都完全相同。合适的方法取决于某个值能否基于稳定的输入安全地预先计算，还是需要与本体的动态变化保持同步。

### 预计算值与动态派生值

|类型	|特征	|推荐工具	|示例|
|-|-|-|-|
|预计算	|根据同一对象上的属性计算得出；输入很少变化，或仅因数据管道摄取而发生变化。	|数据管道转换	|`fullName` = `firstName` + " " + `lastName` <br><br> 输入保持稳定，并在同一数据管道中更新，因此预先计算是安全的，且不会增加任何运行时开销。|
|动态派生	|依赖链接的对象，或依赖通过操作、自动化或其他本体层级操作而改变的值。	|派生属性	|`directReportCount` <br><br> 员工通过操作进行重新分配、入职和离职。统计链接 `Employee` 对象数量的派生属性会自动保持正确。|

:::callout{theme="warning"}
当某个值依赖通过操作所做的更改时，每一个可能影响该值的操作也必须同步更新该值。如果有任何操作未做到这一点，该值就会一直保持错误，直至发现并解决差异。
:::

### 反模式

* 同一个值被作为属性存储在多个对象类型上
* 属性因复制了其他地方维护的值而过期失效
* 更新单个现实事实需要写入多个对象
* 整数或计数字段由人工维护，而非根据链接计算得出

### 示例

一个 `Manager` 对象类型需要显示直属下属的数量：

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
Manager                                    Manager
  - directReportCount: 5                     - directReportCount (derived):
  (manually maintained integer;                counts linked Employee objects
   must be updated every time          →       at query time
   an employee joins or leaves)
                                           Employee
Employee                                     - manager (link to Manager)
  - managerName: "Alice"
  (copied from the linked Manager;
   breaks if the manager's name
   changes)
```

### 性能注意事项

派生属性在运行时进行求值。其性能特征会随规模而变化：

|规模	|建议|
|-|-|
|低至中等（每次查询 <~10k 个对象）	|可自由使用派生属性。对于大多数工作流而言，运行时求值的性能已经足够出色。|
|高（每次查询 >~10k 个对象）	|由于查询路径开销更高，派生属性可能会引入延迟。反规范化或许是合适的权衡，但应当是一项有意识且有文档记录的决定，而不应成为默认做法。|

### 最佳实践

1. **将每项事实集中存放在一处**，即存放在其语义归属的对象上。
2. 使用[派生属性](/docs/foundry/ontology/derived-properties/)**在查询时计算或聚合链接对象的值。请参阅[派生属性参考](/docs/foundry/ontology/derived-properties-reference/#scale-and-performance-by-aggregation)，了解每种聚合方式的相对性能。
3. 随着规模扩大，**监控性能**。如果派生属性在较大规模下引入了不可接受的延迟，请考虑选择性反规范化。
4. **记录所有反规范化处理**，包括实施依据、事实来源，以及用于保持副本同步的更新策略。

## 结构体

**将语义相关的字段归组为结构体。**

当某个属性天然包含多个字段时（例如，包含街道、城市、州和邮政编码的地址），应使用结构体，而不要将其拆分为多个独立属性。结构体能够保留语义分组，并支持捕获更丰富的元数据。

### 何时使用结构体

|场景	|示例|
|-|-|
|多字段值	|地址（街道、城市、州、邮政编码）、坐标（地理点、海拔）|
|带元数据的值	|AI 生成的输出，包含置信度分数、来源引用和推理过程|
|带选择逻辑的多值属性	|多个电话号码，可通过归约器提取主要号码|

### 示例

在 `Facility` 对象类型上建模地址：

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
Facility                                   Facility
  - addressStreet                            - address (struct array)
  - addressCity                                  - street (Main field)
  - addressState                     →           - city (Main field)
  - addressPostalCode                            - state (Main field)
  - addressCountry                               - postalCode (Main field)
  - addressGeopoint                              - country (Main field)
  - addressLastOccupied                          - geopoint
  - addressDatasource                            - lastOccupied (used for reducer sorting)
  - addressLlmConfidence                         - datasource
  - addressLlmReasoning                          - llmConfidence
                                                 - llmReasoning

(Ten unrelated properties with a
 naming convention as the only link         (One semantic concept with main
 between them)                               fields and structured sub-fields)
```

### 主要优势

|优势	|详细信息|
|-|-|
|语义分组	|地址是一个完整概念，而不是十个互不相关的属性。本体能够体现这种关系。|
|元数据捕获	|结构体可在主要值之外携带来源、置信度和时间戳信息。|
|支持归约器	|在多值场景中，归约器可以提取最相关的值（例如，最近更新过 `lastOccupied` 字段的地址）。|
|主字段行为	|结构体可以指定一个或多个主字段，使其在接口和查询中表现为简单属性，或表现为仅包含部分字段的结构体。|

在 AI 优先的工作流中，结构体尤其有价值，因为大语言模型（LLM）的输出通常既包含主要结果，也包含关联元数据（推理过程、来源引用、置信度分数）。应将这些信息一并捕获，而不是分散到互不相关的属性中。

### 最佳实践

1. **识别多字段属性**，即字段在语义上相关且始终一起使用的属性。
2. **定义结构体**，使用清晰的字段名称和类型。
3. **指定主字段**，使结构体在大多数上下文中表现为简单属性。
4. **使用归约器**，从多值结构体属性中提取最相关的值。
5. **捕获元数据**（来源、置信度、时间戳），将其与主要值一同存储在结构体中，尤其适用于 AI 生成的输出。

## 接口

**使用接口构建可复用且面向未来的抽象。**

接口是实现[“不要重复自己”设计原则](/docs/foundry/ontology/ontology-best-practices/#2-do-not-repeat-yourself-rule-of-three)和[开闭式扩展性](/docs/foundry/ontology/ontology-best-practices/#3-open-for-extension-closed-for-modification)的主要工具。接口定义了一个共享结构（属性、链接、操作），可由多个对象类型实现，使工作流能够面向接口而非单个类型。

### 何时使用接口

|场景|示例|
|-|-|
|不同类型之间的通用属性|包含 `lastInspectionDate` 和 `inspectionStatus` 的 `Inspectable` 接口，由 `Vehicle`、`Equipment`、`Facility` 实现|
|共享工作流|面向 `SchedulableResource` 的调度工作流无需修改即可适用于竞技场、会议室和车辆|
|分类分组|由 `Aircraft`、`Vessel`、`GroundVehicle` 实现的 `MilitaryAsset` 接口，可用于下钻聚合工作流|
|多层级抽象|`SchedulableResource` 扩展 `Trackable`，在更广泛的跟踪抽象中添加调度专用属性|

### 示例

多个对象类型需要进行巡检跟踪：

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
Vehicle                                    Interface: Inspectable
  - lastInspectionDate                       - lastInspectionDate
  - inspectionStatus                         - inspectionStatus
  - (duplicate action: Schedule              - (shared action: Schedule Inspection)
     Vehicle Inspection)
                                     →     Vehicle implements Inspectable
Equipment                                    - make, model, mileage, ...
  - lastInspectionDate
  - inspectionStatus                       Equipment implements Inspectable
  - (duplicate action: Schedule              - serialNumber, warrantyExpiry, ...
     Equipment Inspection)
                                           Facility implements Inspectable
Facility                                     - address, capacity, ...
  - lastInspectionDate
  - inspectionStatus                       (One interface, one shared action,
  - (duplicate action: Schedule             three implementing types)
     Facility Inspection)

(Three copies of the same properties
 and logic, maintained independently)
```

### 平台注意事项

即使当前平台工具尚不能完全支持基于接口的工作流，采用接口进行设计仍能建立一个基础，随着平台支持能力的扩展，该基础将带来持续价值。

|情况|指导建议|
|-|-|
|工作流已完全支持该接口|直接面向接口构建。一个工作流即可覆盖所有实现该接口的类型。|
|特定上下文尚不支持该接口|现在定义接口，并暂时按类型复制工作流。这种方法的效率并不低于不使用接口，同时为支持能力到位后的整合确立了明确路径。|

请查看我们的[接口文档](/docs/foundry/interfaces/interface-overview/)，了解当前支持详情。

### 最佳实践

1. **识别常见形态：** 如果多个对象类型共享属性、链接或操作，请定义一个接口来捕获其共同形态。
2. **围绕能力或分类体系设计接口：** 能力接口可以包含 `Inspectable`、`Schedulable` 或 `Billable`。分类体系接口可以包含 `MilitaryAsset` 或 `MedicalDevice`。
3. **在工作流中面向接口构建：** 尽可能基于接口来构建操作、函数和应用。
4. **扩展接口以实现多层级抽象：** 接口可以扩展其他接口，以构建分层抽象。
5. **先搭建脚手架，后续再整合：** 即使受当前平台支持能力所限，部分工作流暂时需要按类型重复，也应定义接口。

## 链接和对象承载型链接类型

**链接应表示具有明确语义的关系。**

每种链接类型都应能回答清晰的领域问题，例如：

* 这位患者就诊了哪家机构？
* 这名员工属于哪个团队？
* 这份工单使用了哪些设备？

### 何时使用链接类型

|链接类型	|使用场景	|示例|
|-|-|-|
|直接链接	|关系本身具有明确意义，但不包含任何自有元数据。	|`Employee` → `Department`|
|对象承载型链接	|关系包含自己的元数据（日期、角色、状态、分配情况）。	|`Employee` → `VentureStaffing` → `Venture`（包含 `role`、`startDate`、`allocation`）|

并非每个链接对象都需要在每种上下文中都可见。有些工作流关注连接元数据，另一些则只需要直接连接。对象承载型链接允许你根据工作流呈现其中任一视图。

### 示例

对员工与风险项目之间的关系进行建模，其中每项分派都包含角色和开始日期：

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
Employee → Venture (direct link)           Employee → Venture Staffing → Venture
  (no way to capture role,
   start date, or allocation         →     Venture Staffing
   per assignment)                           - role
                                             - startDate
— OR —                                       - allocationPercentage
                                             - status
Employee
  - ventureRole                            Workflows can expose either:
  - ventureStartDate                         - Direct: Employee → Venture
  (ambiguous if employee has                 - Detailed: Employee → Staffing → Venture
   multiple venture assignments)
```

### 链接设计不当的影响

|问题	|影响|
|-|-|
|元数据丢失	|直接链接无法记录关系存在的时间、原因或关系性质。|
|多重链接存在歧义	|当一个实体参与多种关系时，源对象上的 `ventureRole` 等属性会产生歧义。|
|无意义的链接	|仅因两个数据集共享外键而存在的链接，会给 Palantir 本体（Ontology）带来噪声并造成导航混乱。|

### 最佳实践

1. **验证语义含义：** 避免仅因两个数据集共享外键而创建链接。请判断该关系在领域中是否具有明确意义。
2. **评估关系是否包含元数据：** 如果包含（日期、角色、状态），请使用对象承载型链接类型来捕获这些元数据。
3. **呈现合适的细节层级：** 根据具体上下文，设计工作流以使用直接关系，或通过链接对象使用详细关系。
4. **为链接命名以确保清晰：** 链接名称应从两个方向分别描述该关系。有关更多信息，请参阅[命名约定](#naming-conventions)]部分。

## 命名约定

**以提升人类可读性和智能体可导航性为目标。**

一致且具有描述性的命名，是提升本体质量最有效的投入之一。清晰的名称能让人类和 AI 智能体更容易浏览本体；而一旦本体投入使用，再要修正这些名称就困难得多。

### 命名规则

|元素	|约定	|良好示例	|不良示例|
|-|-|-|-|
|对象类型	|使用领域专家能够识别的单数、具体名词	|`Patient`, `WorkOrder`, `FlightSegment`	|`Data`, `Item`, `Record`|
|属性	|简洁且不言自明；不编码类型信息或实现细节	|`age`, `status`, `lastInspectionDate`	|`dtLastInspMod`, `nVAL01`, `fieldX`|
|链接	|从每个方向读取时都自然通顺	|`department` (Employee → Dept), `employees` (Dept → Employee)	|`relatedItems`, `link1`|
|日期	|在整个本体中始终遵循同一种约定	|`createdDate`, `updatedDate`, `effectiveDate`	|混用 `createdDate` 和 `dateOfCreation`|
|含义不明确的术语	|限定其具体含义	|`monetaryValue`, `quantityOnHand`, `riskScore`	|`value`, `quantity`, `score`|

### 示例

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
Object type: Item                    →     Object type: Product

Property: dtLastInspMod              →     Property: lastInspectionDate

Property: value                      →     Property: monetaryValue
                                           Property: quantityOnHand

Link: Item → Related Item            →     Link: Product → Supplier
                                           Link: Employee → Supervisor
```

### 最佳实践

1. **在构建前确立命名约定：** 提前就日期、状态、标识符和链接的模式达成一致。
2. **遵循本体已确立的约定：** 如果本体已经使用 `createdDate`，则不要引入 `dateOfCreation`。
3. **限定含义不明确的属性：** 使用 `monetaryValue`、`quantityOnHand` 和 `riskScore`。不要使用 `value`、`quantity` 和 `score`。
4. **按关系命名链接：** 从 `Employee` 到 `Department` 的链接应命名为 `department`（从员工视角看）和 `employees`（从部门视角看）。
5. **与最终用户一起审查名称：** 构建者认为清晰的名称，对使用者而言可能仍存在歧义。使用[分析性下钻](/docs/foundry/ontology/ontology-design-validation/#exercise-formats) 观察用户搜索的术语以及他们期望查找的关系。

## 安全设计

**以语义化方式设计安全，遵循最小权限原则。**

本体中的安全性应以领域内合理理解的术语来表达，而不应以数据基础设施术语来表达。用户应能够查看安全配置，并理解受保护的内容及其原因。

### 安全模型

结合行级安全和列级安全，实现精细到单元格级别的访问控制：

|安全层级	|控制内容	|示例 |
|-|-|-|
|行级	|用户可以查看的对象	|VIP 患者仅限高级职员查看|
|列级	|用户可以查看的可见对象上的属性	|临床记录仅限护理团队查看|
|单元格级（组合）	|行级限制与列级限制的交集	|VIP 患者的临床记录仅对高级护理团队可见|

### 示例

控制对敏感患者数据的访问：

```
✗ Avoid                                    ✓ Prefer
────────────────────────────────────────   ────────────────────────────────────────
PublicPatient (object type)                Patient (single object type)
  - name                                     - name
  - dob                                      - dob
  - diagnosis                                - diagnosis (column-restricted:
                                                 care team only)
RestrictedPatient (object type)      →       - clinicalNotes (column-restricted:
  - name                                         care team only)
  - dob                                      - mentalHealthRecords (column-
  - diagnosis                                    restricted: psychiatry team only)
  - clinicalNotes
  - mentalHealthRecords                    Row-level security:
                                             - VIP patients: senior staff only
(Duplicated schemas; security
 achieved by splitting types.              Column-level security:
 Properties added to one type are            - clinicalNotes: care team only
 easily forgotten on the other.)             - mentalHealthRecords: psychiatry only

                                           (One type; security achieved by policy.
                                            Domain boundaries drive access rules.)
```

### 错误安全设计的影响

|问题	|影响|
|-|-|
|为安全而重复类型	|模式会逐渐失去同步；添加到某个类型的属性很容易在另一个类型中被遗漏。这违反了[“不要重复自己”设计原则](/docs/foundry/ontology/ontology-best-practices/#2-do-not-repeat-yourself-rule-of-three)。|
|默认权限过于宽松	|从广泛访问开始、之后再逐步收紧，如果在收紧完成前就暴露出敏感数据，就会带来风险。|
|使用临时过滤而非策略	|如果安全逻辑散落在应用程序代码中，而不是在本体层强制执行，就会变得脆弱且难以审计。|
|边界不匹配	|不遵循领域边界的安全边界更难推理，也更容易出现缺口。|

### 最佳实践

1. **从严格限制开始，有意识地逐步开放：** 默认采用最小权限，并根据需要扩大访问范围，而不是先开放访问再进行限制。
2. **结合使用行级和列级安全**，以实现精细的单元格级访问控制。
3. **使安全边界与领域边界保持一致：** 如果你的领域存在自然的访问边界（例如，区域经理只能查看其所在区域的数据；护理团队只能查看其负责的患者），应使用本体关系和安全策略来建模这些边界，而不是采用临时性的数据过滤。
4. **避免为安全而重复对象类型：** 一个配有完善安全策略的类型，优于多个具有重复模式的类型。
5. **审查新的本体路径，确保访问控制的一致性：** 确保新增的链接、类型或属性保留对受限数据的预期保护。

使用本页指南确保安全边界与领域边界保持一致，然后参阅我们的[安全与治理文档](/docs/foundry/security/overview/)了解配置详情。访问控制用于确定谁可以使用数据，而隐私与公民自由规划还需要回答工作流为什么需要这些数据，以及更少的数据是否也能满足需求。在进行这些设计决策时，请参阅[实践中的隐私与公民自由](/docs/foundry/privacy-civil-liberties/pcl-in-practice/)。
