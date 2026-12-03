<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontologies/oss-limitations/
  原文标题: Documentation | Usage > Object Set Service limitations
  所属栏目: ontologies
  抓取时间: 2026-12-02
-->
# 对象集服务限制

对象集服务（OSS）负责从本体中查询和检索对象。OSS 采用分层执行策略来平衡性能与规模，并根据查询的大小和复杂度自动选择最佳方法。

本页介绍 OSS 如何处理不同规模的查询，以及使用对象集时应注意的限制。

## 查询执行策略

OSS 采用分层执行策略，自动选择处理查询的最佳方法：

1. **下推至存储层：** 对于简单查询，OSS 将操作直接下推至存储层，以利用索引数据结构。这是执行速度最快的路径，所需的计算开销也最小。

2. **内存执行：** 对于包含更复杂操作的查询，OSS 会将数据加载到内存中，以在一定容量范围内进行快速处理。这适用于中等规模的查询。

3. **基于 Spark 的执行：** 对于超出内存容量的大规模查询，OSS 会自动回退到基于 Spark 的分布式计算。这能够处理大得多的对象集，但会增加延迟和计算资源用量。

这些执行策略之间的切换是自动进行的，并基于多个因素：

* **对象集大小：** 较大的对象集会触发 Spark 执行
* **可用计算资源：** OSS 在性能与资源利用率之间进行权衡

对于单个复杂查询，OSS 可能在不同执行阶段使用多种执行策略。了解各方法的阈值和限制有助于设计高效查询并理解性能特征。

### Object Storage v2 的 OSS 执行流程

下图说明了 OSS 如何根据查询选择适当的执行策略。根据各阶段的复杂度，此决策过程可能会在单个查询中执行多次：


**关键阈值：**

* **100,000 个对象（默认阈值）：** Search Around 和派生属性从内存执行切换到基于 Spark 的执行的阈值。
* **内部分页阈值：** 如果任何数据加载步骤需要从 Object Storage v2 加载超过 25 页数据，OSS 将回退到 Spark。
* **10,000,000 个对象（默认阈值）：** Search Around 操作的最大结果集大小（叶节点限制）。
* **100,000 个对象（默认阈值）：** 使用 `.all()` 或 `.allAsync()` 将对象加载到内存时的上限（OSDK 限制；`getAllObjects` API 可以加载更多对象）。

### 执行策略比较

| 策略 | 使用时机 | 性能 | 计算成本 | 使用场景 |
|----------|-----------|-------------|--------------|-----------|
| **下推至存储层** | 简单过滤和聚合 | 最快 | 最低 | 可通过索引查找解析的基本查询 |
| **内存执行** | 对象集 ≤100k | 快 | 中等 | 大多数 Search Around 和中等规模查询 |
| **基于 Spark 的执行** | 对象集 >100k | 较慢（延迟更高） | 较高 | 大规模 Search Around 和复杂的多步骤查询 |

## 对象集大小限制

OSS 根据存储后端和操作类型实施不同的大小限制。这些限制可确保系统稳定性和可预测的性能。

### Object Storage v1 (Phonograph) \[计划弃用]

:::callout{theme="warning" title="计划弃用"}
Object Storage v1 (Phonograph) 正处于[计划弃用](/docs/foundry/platform-overview/development-life-cycle/)开发阶段，并将于 June 30, 2026 之后停用。请将您的对象类型和链接类型[迁移](/docs/foundry/object-backend/osv1-osv2-migration/)至 Object Storage v2。
:::

Object Storage v1 具有以下限制：

* **将对象加载到内存：** 使用 `.all()` 或 `.allAsync()` 方法时，最多可加载 **100,000 个对象**，请参阅 [Functions on Objects](/docs/foundry/functions/overview/)]。
* **Search Around 操作：** 当执行从对象集 A 到对象集 B 的 Search Around 时，结果集（对象集 B）不得超过 **100,000 个对象**。

这些限制适用于 Object Storage v1 中的所有操作。对于更大的查询，系统不会自动回退到基于 Spark 的执行方式。

### Object Storage v2

Object Storage v2 通过混合执行模型提供更高的灵活性和扩展性：

* **内存执行：** 默认情况下，OSS 会在内存中处理涉及不超过 **100,000 个对象**的对象集查询。
* **基于 Spark 的执行：** 当 Search Around 操作涉及超过 **100,000 个对象**时，OSS 会自动切换到基于 Spark 的分布式计算。
* **Search Around 结果限制：** 单次 Search Around 操作的结果集（从单个数据源加载的“叶”对象集）不得超过 **1,000 万个对象**。此外，查询执行期间加载的所有数据集中的对象总数不得超过 **3,000 万个对象**。
* **将对象加载到内存（OSDK 限制）：** 使用 Ontology SDK 中的 `.all()` 或 `.allAsync()` 方法加载对象时，最多可加载 **100,000 个对象**，以防止内存耗尽和函数超时。你可以使用 `getAllObjects` API 端点加载更多对象。

:::callout{theme="warning"}
在 Functions on Objects 中加载超过 10,000 个对象时，执行可能会因函数逻辑的复杂程度而超时。请考虑使用分页或过滤来减小对象集规模。
:::

## 分页和内存限制

OSS 对分页读取请求应用内存限制。因此，即使仍有更多对象，每一页也可能包含少于所请求页面大小的对象。请勿将较短的页面视为结果集的末尾。请继续使用返回的页面令牌请求后续页面，直至该令牌为空。

`loadObjects` 端点已弃用。请迁移到使用 `StaticObjectSetV2` 的分页端点。由于 `loadObjects` 必须返回所有请求的对象，因此无法返回部分结果。如果加载所请求的对象将超过内存限制，该端点会返回 `ObjectSet:ResultSizeLimitExceeded` 错误。

## 了解 Search Around 结果集

执行 Search Around 操作以遍历对象之间的链接关系时，OSS 会使用一种专用连接操作，高效地查找相关对象。

例如，当你从一组客户对象出发，通过链接关系查找所有相关的订单对象时：

* **起始集**是你的客户对象（即搜索的来源对象）
* **结果集**是与这些客户相链接的订单对象（即搜索的目标对象）

OSS 使用左半连接实现 Search Around 操作，该操作仅返回结果集中具有匹配链接的对象，而不会重复起始集中的数据。1,000 万个对象的限制适用于此结果集，即遍历链接关系后返回的不同对象集合总量。

## 在 OSS 限制下工作的最佳实践

为确保最佳性能并避免触及大小限制，请执行以下操作：

* **尽早过滤：** 在执行连接或将对象加载到内存之前，应用过滤器以减小对象集规模。OSS 利用索引数据结构提高过滤查询的效率。

* **避免无法利用索引的操作：** 对派生属性和计算型 SQL 列执行过滤、聚合、排序及其他操作时，需要评估所有行，无法使用内部索引。这些操作不会走快速下推路径，即使对象集较小，也可能触发内存执行或 Spark 执行。例如，如果要筛选 2026 年 5 月发生的所有订单，请避免使用 `(MONTH FROM order_date) = 'May' AND (YEAR FROM order_date) = '2026'`。而应使用范围过滤器：`order_date > '2026-05-01' && order_date < '2026-06-01'`。

* **使用分页：** 在 Functions on Objects 中处理大型对象集时，请使用分页模式分批处理对象，而不是一次加载所有对象。

* **监控对象集大小：** 在执行 Search Around 等开销较高的操作之前，使用聚合查询了解对象集的大小。Search Around 操作的计算成本很高，因此 OSS 会强制执行这些大小限制。

* **优化数据模型：** 如果经常达到大小限制，请考虑按照传统数据建模原则重新组织 Ontology。将相关数据合并到对象属性中对 Ontology 进行反规范化，可以减少对开销较高的 Search Around 操作的需求，并提高查询效率。您还可以创建更有针对性的对象类型或链接关系，以便自然地产生较小的结果集。

* **考虑计算成本：** 基于 Spark 的执行比内存执行需要更多计算资源。触发 Spark 回退的查询将额外消耗[计算秒数](/docs/foundry/ontologies/query-compute-usage/)。

:::callout{theme="warning"}
OSS 使用大小估算来判断是否执行查询。如果估算大小明显超过限制（超过 2 倍），查询可能会在达到精确阈值之前失败。这是一项性能优化，用于避免开销高昂的精确计数操作。
:::

## 相关资源

* [Ontology 架构](/docs/foundry/object-backend/overview/)：进一步了解 Object Set Service 以及 Ontology 后端的其他组件。
* [使用 Ontology 查询时的计算用量](/docs/foundry/ontologies/query-compute-usage/)：了解不同查询模式如何影响计算用量。
* [Functions on Objects](/docs/foundry/functions/overview/)：了解如何编写处理对象集的高效函数。
* [对象集 API 参考（TSv1）](/docs/foundry/functions/api-object-sets/)：有关处理对象集的详细 API 文档。
