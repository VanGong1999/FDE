<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/derived-properties/
  原文标题: Documentation | Ontology building > Derived properties
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# 派生属性

派生属性是指[属性](/docs/foundry/object-link-types/properties-overview/)，其值在查询时根据其他属性或[链接对象](/docs/foundry/object-link-types/link-types-overview/)计算得出。派生属性不存储值，而是描述如何计算一个值：遍历链接并从链接对象中选择某个属性、对许多链接对象进行聚合，或对值进行算术组合。

由于派生属性是计算得出而非存储的，因此底层数据发生变化时，派生属性始终保持正确。例如，一个统计链接 `Employee` 对象数量的派生属性会自动反映新入职和离职情况，无需重新运行数据管道，也无需维护更新逻辑。

派生属性可以通过以下三种方式之一计算其值：

* **跨链接对象聚合：** `Department` 对象类型可以公开其链接 `Employee` 对象的平均薪资。
* **从链接对象中选择：** `Employee` 对象类型可以公开其经理的姓名，该姓名选自单个链接的 `Employee` 对象。
* **计算表达式：** `Employee` 对象类型可以公开总薪酬，计算方式是将 `salary` 与 `bonus` 相加。

派生属性是**只读的**。它们无法由操作或函数编辑，也不会存储在对象存储中。

## 本体定义的派生属性与运行时定义的派生属性

派生属性既可以在本体中定义，也可以在运行时定义。你所采用的形式决定配置位置、可见范围以及可用的能力。


|   | 本体定义 | 运行时定义 |
|---|---|---|
| 配置位置 | 本体管理器 | Workshop 模块、Insight 工作簿或本体 SDK 请求 |
| 存储位置 | 本体定义 | 对象集定义 |
| 可见性 | 对象类型的所有使用者 | 声明该属性的请求或模块，以及有权访问包含该属性的已保存对象集的用户 |
| 最大链接遍历次数 | 3 | Workshop、Insight：1；本体 SDK：无固定上限 |
| 表达式 | 不支持 | 支持 |
| 开发状态 | 测试版 | 正式发布 |

:::callout{theme="neutral" title="测试版"}
本体定义的派生属性仍处于[测试版](/docs/foundry/platform-overview/development-life-cycle/)开发阶段，你的租户（Palantir 实例）可能尚不支持此功能。在积极开发期间，功能可能会发生变化。运行时定义的派生属性已正式发布。
:::

当计算逻辑属于组织对对象类型的建模方式，且所有使用者都应看到该计算结果时，请使用**本体定义的**派生属性。当计算逻辑仅适用于单个应用或分析，或者你需要使用算术表达式和日期表达式时，请使用**运行时定义的**派生属性。

有关可用聚合和表达式的完整目录，请参阅[派生属性参考](/docs/foundry/ontology/derived-properties-reference/)。

## 表达式与基于链接的派生属性

基于链接的派生属性从链接对象中选择或聚合值。本体定义的派生属性和运行时定义的派生属性都支持基于链接的计算。

表达式使用原生属性、链接的派生属性和聚合的派生属性执行算术计算或日期计算。表达式仅适用于运行时定义的派生属性。计算得出的属性无法引用同一 `withProperties` 操作中声明的另一个计算属性；请改为在后续操作中声明该依赖属性。

## 可用性


| 应用 | 支持 |
|---|---|
| [本体管理器](/docs/foundry/object-link-types/derived-properties/) | 为对象类型配置由本体定义的派生属性。 |
| [Workshop（低代码应用构建器）](/docs/foundry/workshop/derived-properties/) | 使用由本体定义的派生属性，或在模块级别为一部分小组件定义在运行时创建的派生属性。 |
| [本体 SDK](/docs/foundry/ontology-sdk/overview/) | 使用由本体定义的派生属性，或使用 `withProperties` 操作定义在运行时创建的派生属性，并在结果、筛选、排序和聚合中使用这些属性。 |
| [Insight](/docs/foundry/insight/table-insight/) | 使用由本体定义的派生属性，或向表分析中添加在运行时创建的派生属性。 |

对于 TypeScript 本体 SDK（OSDK 2.x），`@osdk/client` 包的最低受支持版本为 `2.2.0-beta.x`。从链接对象中选择属性并使用算术表达式或日期表达式，需要 `2.4.0` 或更高版本。有关详细信息，请参阅 [Developer Console](/docs/foundry/developer-console/overview/) 中的 API 文档。

## 派生属性安全性

派生属性会继承计算它所涉及的所有对象的安全权限。在组合这些对象的值之前，系统会对计算过程中的每个对象（包括多跳遍历中的中间对象）执行访问检查。

因此，两个用户**可能会在同一个对象上看到同一个派生属性的不同值**。每位用户计算得到的值仅反映其有权查看的源对象和中间对象。


将值汇总到列表或集合中的聚合会保留每个所收集值的安全标记，因此列表中的单个值会携带其各自的标记。有关更多详细信息，请参阅[属性安全标记](/docs/foundry/security/property-security-markings/)。

## 性能与规模

派生属性的值在查询时求值，而不是被存储或建立索引。不过，平台可以通过将筛选条件下推到底层对象索引来优化许多查询，从而减少计算派生值之前必须处理的数据量。

性能取决于应用筛选条件后剩余的对象数量、链接对象的数量及其中间结果大小、聚合类型以及链接遍历次数。按派生值进行筛选或排序通常需要为剩余的候选对象计算该值。某些连接和聚合也可以根据查询情况向下推送。

有关执行阈值、回退行为和查询设计指南，请参阅[本体查询限制](/docs/foundry/ontologies/oss-limitations/)。有关派生属性查询的计算成本，请参阅[查询计算用量](/docs/foundry/ontologies/query-compute-usage/)。有关如何在派生属性与数据管道中预先计算的值之间进行选择的指南，请参阅[本体结构指南](/docs/foundry/ontology/ontology-structural-guidance/)。

## 集合限制

**Collect list** 和 **Collect set** 聚合支持限制返回值的数量。该限制仅控制返回给你的内容，但不会约束平台所求值的内容。

针对所收集属性的筛选、排序和聚合将针对值的**完整**集合执行，而不是针对截断后的列表执行。因此，对某个未出现在你收到的列表中的值进行筛选时，对象仍可能匹配该筛选条件。

:::callout{theme="warning"}
针对集合属性的过滤条件会检查所有底层值，而不只是集合上限内的值。这意味着，即使满足过滤条件的值未出现在返回列表中，仍可能匹配；返回列表会按上限截断，但过滤条件不会。归约器的行为与此相同：归约器相当于将集合上限设置为 `1`，但它仍会根据每个组成值进行过滤，而不只是根据其返回的归约值进行过滤。
:::


## 限制

派生属性正在积极开发中，由本体定义的派生属性仍处于测试阶段。以下限制反映了当前行为。

### 所有派生属性

* **Object Storage v1：** 包含派生属性的查询不能使用通过 [OSv1](/docs/foundry/object-backend/osv1-osv2-migration/) 建立索引的对象类型。
* **主键：** 主键属性不能是派生属性。
* **必需属性：** 派生属性不能标记为必需属性。
* **值类型：** 值类型不能直接应用于派生属性。不过，派生属性会继承其源属性的值类型。
* **显示格式：** 派生属性不能配置条件格式规则或值格式。
* **内联操作：** 派生属性不能配置内联操作。
* **Automate：** [Automate](/docs/foundry/automate/overview/) 条件仅在使用[计划监控](/docs/foundry/automate/evaluation-frequency/#scheduled-monitoring)时才能按派生属性进行过滤。[实时监控](/docs/foundry/automate/evaluation-frequency/#live-monitoring)不支持派生属性。

### 由本体定义的派生属性

* **链接遍历：** 每个派生属性最多支持三次链接遍历。
* **算术和日期表达式：** 不支持。由本体定义的派生属性仅支持链接遍历和聚合。如果需要算术运算或日期计算，请改用运行时定义的派生属性。
* **TypeScript v1 函数：** 在 TypeScript v1 函数中加载的对象不包含由本体定义的派生属性。请改用 TypeScript v2 或 Python 函数。
* **默认不返回：** 除非主动选择，否则 API 和 Ontology SDK 请求不会返回由本体定义的派生属性。有关详情，请参阅 [TypeScript OSDK](/docs/foundry/ontology-sdk/typescript-osdk/#select-properties) 和 [Python OSDK](/docs/foundry/ontology-sdk/python-osdk/#select-properties) 文档，并查看[为对象参数加载的属性](/docs/foundry/functions/types-reference/#properties-loaded-for-object-parameters)。

### 运行时定义的派生属性

* **链式表达式：** 算术表达式或日期表达式不能引用同一个 `withProperties` 操作中声明的其他表达式。请在后续的 `withProperties` 操作中声明依赖表达式。
