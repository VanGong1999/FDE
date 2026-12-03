<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/api-object-sets/
  原文标题: Documentation | Functions on objects > Object sets (TSv1)
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# API：对象集

本页介绍 TypeScript v1 (TSv1)。TypeScript v2 (TSv2) 和 Python 通过本体 SDK 查询本体：请参阅 [TypeScript](/docs/foundry/ontology-sdk/typescript-osdk/) 和 [Python](/docs/foundry/ontology-sdk/python-osdk/) OSDK 参考文档。[迁移指南](/docs/foundry/functions/typescript-v2-migration/) 将每个 TSv1 运算符映射到对应的 TSv2 形式。

**对象集**表示单一类型对象的无序集合。您可以使用函数 API 过滤对象集、基于已定义的链接类型对其他对象类型执行 Search Around，以及计算聚合值或检索具体对象。除了将单个对象作为函数输入外，您还可以随时使用对象搜索 API 搜索对象集。

在 TypeScript v1 中，过滤、排序和聚合只能作用于启用了 `Searchable` [渲染提示](/docs/foundry/object-link-types/metadata-render-hints/) 的属性，因为这些属性已针对搜索建立索引。您可以在本体管理器中启用此渲染提示。

作为函数输入时，对象集比对象数组更高效，因为它们会延迟加载，直至需要时再加载。请参阅 [优化性能](/docs/foundry/functions/optimize-performance/)，了解高效使用对象集的最佳实践。

## 对象搜索

`Objects.search()` 接口允许您发起对项目中导入的任意对象类型的搜索。在此示例中，函数使用给定的 `airportCode` 查找所有从该机场起飞的航班。然后，它查找这些航班的所有不同目的地并将其返回。

对于 TSv2，请参阅 [过滤](/docs/foundry/ontology-sdk/typescript-osdk/#filtering)。

```typescript tab="TypeScript v1"
import { Function } from "@foundry/functions-api";
import { Objects } from "@foundry/ontology-api";

export class FlightFunctions {
    @Function()
    public currentFlightDestinations(airportCode: string): Set<string> {
        const flightsFromAirport = Objects.search()
            .flights()
            .filter(flight => flight.departureAirportCode.exactMatch(airportCode))
            .all();

        const destinations = flightsFromAirport.map(flight => flight.arrivalAirportCode!);

        return new Set(destinations);
    }
}
```

您也可以将对象列表、对象资源标识符列表或对象集资源标识符作为参数传给待搜索的对象类型，以创建对象集。例如：`Objects.search().flights([flight])`。

获得指定类型的对象集后，您可以在该集合上执行如下所述的各种操作。

## 过滤

在 TypeScript v1 中，对象集上的 `.filter()` 方法允许您根据对象的可搜索属性过滤对象集。filter 方法接受一个过滤定义，该定义基于所过滤属性的类型。有关 TypeScript v2 中的等效方法，请参阅迁移指南中的[过滤运算符映射](/docs/foundry/functions/typescript-v2-migration/#filter-operator-mapping)表。TypeScript v1 的过滤方法如下：

* 所有属性类型均支持 `.exactMatch()` 过滤，该过滤会将结果限定为属性值精确匹配的对象。这适用于按字符串精确匹配进行过滤（如上例所示），或按对象的主键进行过滤（例如，`.filter(object => object.primaryKey.exactMatch(PrimaryKey))`）。
  * 若要检查属性是 `null` 还是 `undefined`，请使用 `hasProperty()` 方法。
  * 若要传入多个值，请使用展开运算符 `.exactMatch(...listVariable)`。如果传入空数组，则该过滤将被忽略。
* 字符串属性支持多种关键字过滤。有关各方法的完整详细信息，请参阅 Code Assist 中的文档。
  * `.phrase()` 会将搜索查询拆分为词元，这些词元通常是单个单词。它会保留按顺序包含每个词元且其间不夹杂其他词元的值。下划线和句点不会将属性值拆分为单独的词元。例如，搜索 `banana` 不会返回 `banana_pudding` 或 `banana.pudding`。
  * `.phrasePrefix()` 与 `phrase()` 几乎完全相同，但最后一个词元还会匹配以该词元开头的词元。例如，`.phrasePrefix()` 搜索 `fresh banana` 会匹配属性值 `fresh banana_pudding`，但不会匹配属性值 `banana_pudding fresh`。`.phrasePrefix()` 搜索 `pudding` 则不会匹配属性值 `banana_pudding`。
  * `.prefixOnLastToken()` 会将搜索查询拆分为词元，然后根据值是否包含所有给定词元进行过滤，其中最后一个词元还会匹配以该词元开头的词元。例如，`big app` 会匹配 `big apples` 以及 `apples from the big tree`，但不会匹配 `apples from the biggest tree`。
  * `.matchAnyToken()`、`.fuzzyMatchAnyToken()` 会将搜索查询拆分为词元，然后根据值是否包含任一给定词元进行过滤。`fuzzy` 版本允许匹配近似值。
  * `.matchAllTokens()`、`.fuzzyMatchAllTokens()` 会将搜索查询拆分为词元，然后根据值是否包含所有给定词元进行过滤。`fuzzy` 版本允许匹配近似值。
    * 模糊过滤可接受一个可选的 `Fuzziness` 参数，该参数从 `@foundry/functions-api` 导入。
    * 有关可用 `Fuzziness` 选项的说明，请参阅 [ElasticSearch 文档 ↗](https://www.elastic.co/guide/en/elasticsearch/reference/current/common-options.html#fuzziness)。下文还提供了更多信息。
* 数字、日期和时间戳属性支持 `.range()` 过滤。
  * 范围过滤提供一组 `.lt()`、`.lte()`、`.gt()` 和 `gte()` 方法，分别用于执行小于 / 小于等于 / 大于 / 大于等于的比较。
* 布尔属性支持 `.isTrue()` 和 `.isFalse()` 过滤。
* Geopoint 属性支持 `.withinDistanceOf()`、`.withinPolygon()` 和 `.withinBoundingBox()` 过滤。
* GeoShape 属性支持 `.withinBoundingBox()`、`.intersectsBoundingBox()`、`.doesNotIntersectBoundingBox()`、`.withinPolygon()`、`.intersectsPolygon()` 和 `doesNotIntersectPolygon()` 过滤。
* 链接过滤可使用 `.isPresent()` 方法，根据对象是否具有指定类型的链接对象进行过滤。
* 数组属性支持 `.contains()` 过滤，该过滤会保留数组属性值包含*任一*给定值的对象。

### 组合过滤

在 TypeScript v1 中，可以使用从 `@foundry/functions-api` 导出的 `Filters` API 将过滤条件组合在一起。可用方法包括：

* `and()` 将对象集合过滤为通过所有给定过滤条件的对象
* `or()` 将对象集合过滤为通过任一给定过滤条件的对象
* `not()` 对给定的过滤条件取反

对于 TSv2，请参阅 [`Not`](/docs/foundry/ontology-sdk/typescript-osdk/#not-filter)、[`And`](/docs/foundry/ontology-sdk/typescript-osdk/#and-filter) 和 [`Or`](/docs/foundry/ontology-sdk/typescript-osdk/#or-filter) 过滤器。

在下面的示例中，我们可以使用 `and()` 按航班目的地筛选航班对象集：

```typescript tab="TypeScript v1"
import { Filters } from "@foundry/functions-api";

Objects.search()
    .flights()
    .filter(flight => Filters.or(
        Filters.and(flight.destination.exactMatch("SFO"), flight.passengerCount.gt(100)),
        Filters.and(flight.destination.exactMatch("LAX"), flight.passengerCount.gt(300)),
    ))
```

上面的代码会将结果过滤为：抵达 SFO 且乘客人数超过 100 人的航班，或抵达 LAX 且乘客人数超过 300 人的航班。

:::callout{theme="warning" title="使用 Filters 方法组合过滤器，而非使用逻辑运算符"}
在 TypeScript v1 中，对象集上的 `.filter()` 方法不使用 `&&` 或 `||` 运算符。要应用多个过滤器，您必须使用上面列出的 `Filters` 上的方法之一（或者多次调用 `.filter()` 来实现 `and` 条件）。
:::

### 使用模糊搜索过滤字符串属性

指定可选参数 `fuzziness` 可以更精细地控制模糊匹配行为。如果未指定 fuzziness（模糊度），系统会根据所搜索词元的长度自动确定允许的编辑距离。若要指定编辑距离，您需要从 `@foundry/functions-api` 导入 `Fuzziness`。

`Fuzziness` 是 TypeScript v1 的概念，在 TypeScript v2 中没有对应项；有关详细信息，请参阅迁移指南中的[没有 TypeScript v2 等效项的功能](/docs/foundry/functions/typescript-v2-migration/#capabilities-with-no-typescript-v2-equivalent)。

#### 模糊匹配任意词元

```typescript tab="TypeScript v1"
Objects.search().employee().filter(employee => employee.firstName.fuzzyMatchAnyToken("Michael", { fuzziness: Fuzziness.LEVENSHTEIN_TWO })).all();
```

上面的代码会返回名字与给定搜索词相差不超过两次编辑的员工（即 Levenshtein 距离为 2）。在本例中，结果将包括 `Michael`、`Micheal`、`Mikhael`、`Michel`、`Mikhail`、`Mihail`（但例如不包括 `Miguel`）。如果您对搜索词的准确性更有把握，可以使用更小的编辑距离（对应不同的 Levenshtein 距离）进行搜索，从而进一步优化搜索结果。

#### 模糊匹配所有词元

```typescript tab="TypeScript v1"
Objects.search().employee().filter(employee => employee.fullName.fuzzyMatchAllTokens("Michael Smith", { fuzziness: Fuzziness.LEVENSHTEIN_ONE })).all();
```

您也可以对包含多个词元的短语使用模糊过滤器。上面的代码会匹配全名同时包含 `Michael` 和 `Smith`、且每个词元最多相差一次编辑的员工——例如 `Mikhael Smitt`（即每个词元的 Levenshtein 距离均为 1）。`fuzzyMatchAllTokens` 或 `fuzzyMatchesAllTokens` 过滤器不会考虑词元的顺序。

#### 对字符串数组属性进行模糊匹配

基于数组的属性进行的所有过滤都可以使用其底层类型支持的方法。例如，可以使用字符串属性提供的任意方法过滤字符串数组属性，不过方法名称可能略有差异。要过滤数组属性，数组元素中只需存在一个匹配项，该对象就会被返回。

## 搜索周边对象

:::callout{theme="warning" title="TypeScript v1 中的 Search Around 限制"}
以下限制适用于 TypeScript v1 Objects API。通过 `.all()` 或 `.allAsync()` 加载到内存中的对象集，**最多可执行 3 次 Search Around**。如果使用超过 3 次 Search Around，将抛出错误。在 Object Storage v2 中从对象集 A 对对象集 B 执行 Search Around 时，所得对象集 B 不能包含超过 10 million 个对象实例，否则将抛出错误。对于 Object Storage v1，该限制为 100,000 个对象实例。
:::

根据对象集的对象类型，系统会生成 *Search Around* 方法，以便基于对象集的对象类型遍历 [链接](/docs/foundry/object-link-types/link-types-overview/)。在下面的示例中，我们根据出发代码筛选得到 Flights 对象集，然后对这些航班上的乘客执行 Search Around。这会得到 Passengers 对象集，可以进一步筛选，或对其继续执行 Search Around。

TypeScript v1 会为每种链接类型生成一个 Search Around 方法，并以链接名称命名。TSv2 则使用单个 `pivotTo()` 方法取代这些方法；请参阅 [链接](/docs/foundry/ontology-sdk/typescript-osdk/#links)。

```typescript tab="TypeScript v1"
const passengersDepartingFromAirport = Objects.search()
    .flights()
    .filter(flight => flight.departureAirportCode.exactMatch(airportCode))
    .searchAroundPassengers();
```

只会为导入到项目中的链接类型生成 Search Around 方法。有关如何导入链接类型的详细步骤，请参阅 [教程](/docs/foundry/functions/foo-getting-started/#import-ontology-types)。

出于性能考虑，在 TypeScript v1 中，目前单次搜索可执行的 Search Around 操作数量限制为 3。如果尝试运行 Search Around 深度超过 3 层的搜索，该搜索将在运行时失败。

## K 近邻（KNN）

:::callout{theme="warning" title="KNN 限制"}
KNN 仅支持已编入 [OSv2](/docs/foundry/object-backend/overview/) 索引的对象类型。在 TypeScript v1 中，k 值的范围限制为 0 < K <= 100。此外，搜索向量的大小必须与用于索引的向量相同，且维度上限为 2048。如果超过其中任一限制，将抛出错误。
:::

具有嵌入向量属性的对象类型将可用于 KNN 搜索。此类搜索将返回 k 个对象，其中每个对象的嵌入向量属性都与给定的嵌入向量参数最为接近。以下示例返回与给定电影剧本最相似的电影。嵌入向量可以在转换工具中生成，例如 [Pipeline Builder](/docs/foundry/pipeline-builder/pipeline-builder-aip/#text-to-embeddings)；也可以在函数查询时 [使用 Palantir 提供的嵌入模型](language-models.md#embeddings) 或 [在函数中使用自有模型](/docs/foundry/functions/functions-on-models/)。

请确保函数存储库的 `functions.json` 配置文件将 `enableVectorProperties` 条目设置为 `true`。

两个版本都会调用 `nearestNeighbors()`，但签名不同：TypeScript v1 会传入一个回调，其中指定向量属性和搜索向量的名称；TSv2 则将查询、邻居数量和属性作为位置参数，并支持最多 500 个邻居，而不是 100 个。请参阅 [最近邻](/docs/foundry/ontology-sdk/typescript-osdk/#nearest-neighbors)。

```typescript tab="TypeScript v1"
import { Objects } from "@foundry/ontology-api";

const kValue: number = 2;
// Vector can be generated from FML Live or come from an existing object
const vector: Double[] = [0.7, 0.1, 0.3];
const movies: Movies[] = Objects.search()
        .movies()
        .nearestNeighbors(obj => obj.vectorProperty.near(vector, { kValue }))
        .orderByRelevance()
        .take(kValue);
```

上面的示例还会在选取前 `kValue` 条结果之前按相关性排序。

有关完整语义搜索工作流的示例，请参阅[语义搜索工作流指南](/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/)。

## 集合运算

在 TypeScript v1 中，可以使用集合运算以各种方式组合同一对象类型的对象集：

* `.union()` 创建一个新的对象集，其中包含任一给定对象集内存在的对象。
* `.intersect()` 创建一个新的对象集，其中包含所有给定对象集内存在的对象。
* `.subtract()` 移除给定对象集内存在的任何对象。

TSv2 以相同的名称公开相同的三种方法；请参阅[集合运算](/docs/foundry/ontology-sdk/typescript-osdk/#set-operations)。

## 获取所有对象

在 TypeScript v1 中，`.all()` 和 `.allAsync()` 方法可检索对象集中的所有对象，但如果尝试一次加载过多对象，函数将无法执行。在 TypeScript v1 中，最多可以加载 100,000 个对象。不过，加载超过 10,000 个对象也可能导致函数执行超时。[详细了解函数中的时间和空间限制。](/docs/foundry/functions/manage-functions/#enforced-limits)

可以使用 `.allAsync()` 方法获取一个 Promise，其解析结果为对象集中的所有对象。`.allAsync()` 加载与 `.all()` 相同的数据，并且不会阻塞。它适用于并行加载多个彼此独立的对象集：启动每个 `.allAsync()` 调用，然后使用 `Promise.all()` 统一等待它们完成，而不是逐个加载对象集。

这两种方法都会将每个对象完整加载到内存中，因此仅应用于已知规模较小的对象集。在调用 `.all()` 或 `.allAsync()` 之前，请考虑是否需要：

* **计算计数、总和或分组：** 请改用[后端聚合](#computing-aggregations)，例如 `.count()` 或 `.groupBy()`，这样无需加载对象。
* **返回有界结果、样本或用于显示的列表：** 请改用 [`.orderBy(...).take(n)`](#ordering-and-limiting)。
* **处理已有边界的输入：** 当输入已知规模较小时，`.all()` 是合适的选择，例如 Workshop 传递给[函数支持的列](/docs/foundry/functions/optimize-performance/#optimize-derived-column-generation)的可见行。
* **覆盖每个匹配对象：** 保留 `.all()`。不要用 `.take(n)` 替代必须完整执行的遍历，因为后者会静默截断结果。

### 分页一致性与快照

`.all()` 和 `.allAsync()` 使用 [Object Set Service (OSS)](/docs/foundry/ontologies/oss-limitations/) 中用于检索对象集内所有对象的端点对结果进行分页。这些端点会从一致的快照中读取连续页面。流式数据源不保证快照一致性。无法为这些端点禁用分页一致性检查。如果服务检测到页面之间存在不一致，遍历可能会因 `PagingInconsistencyDetected` 而失败。长时间运行的遍历也可能因快照过期而失败。有界 `.take(n)` 读取不要求跨页一致性，但 `n` 最多只能为 10,000。如果函数运行本身具有快照，例如操作在[快照隔离](/docs/foundry/action-types/consistency-guarantees/#snapshot-isolation)模式下运行时，则该次运行中的每次读取都会绑定到该快照，包括 `.take(n)`。

如果完整遍历因快照错误而失败，请考虑以下选项：

* 改为使用后端聚合计算结果。
* 如果函数需求允许返回部分结果，可以使用有界的 `.take(n)` 读取，最多读取 10,000 个对象。
* 将数据过滤为稳定的子集。
* 保持输入规模较小，使遍历能够快速完成。
* 如果函数可以安全地重复执行，则从头重试，以启动新的遍历。
* 快照的有效期有限。如果长时间运行的函数因快照过期而失败，请重新评估工作流是否需要跨多次读取保持一致视图。如果不需要，则可以在[函数配置](/docs/foundry/functions/manage-functions/#consistent-snapshots)]中禁用快照。使用快照隔离的函数支持的操作必须保持快照启用。此设置无法完全防止分页一致性错误，因为无论函数配置如何，`.all()` 和 `.allAsync()` 方法都会强制维持分页一致性。

有关等效的 TSv2 用法，请参阅[将对象加载到内存](/docs/foundry/functions/typescript-v2-migration/#load-objects-into-memory)]。

## 排序与限制

无需检索所有对象，您可以通过对对象集应用排序子句，再指定要加载的对象数量，来加载有限数量的对象。在 TypeScript v1 中，可以使用以下方法：

* `.orderBy()` 指定用于排序的可搜索属性，并允许您指定排序方向。此方法仅支持选择类型可排序的属性，即数字、日期和字符串类型的属性。您可以多次调用 `.orderBy()`，按多个属性排序。
* `.orderByRelevance()` 指定对象应按照与所提供过滤条件的匹配程度返回，其中相关性最高的对象排在最前。查询词项与给定对象的属性值之间的相关性是一个复杂的判定过程，需要考虑该词项在属性值中的出现频率、该词项在所有对象中的出现频率等因素。仅执行 `.exactMatch()` 过滤或根据非字符串属性进行过滤时，相关性排序不太适用。单次搜索只能使用 `.orderBy()` 和 `.orderByRelevance()` 中的一个。
* `.take()` 和 `.takeAsync()` 允许您从对象集中检索指定数量的对象。这些方法仅在指定排序后才能使用。

`.orderBy(...).take(n)` 最多返回 `n` 个对象，并静默丢弃其余对象；它不能用于对对象集进行分页。仅当部分结果符合预期时，才应使用此方法。如果函数只需要汇总结果，请使用[后端聚合](#computing-aggregations)]。若要以批处理方式处理稳定的对象集，请根据支持范围过滤的唯一、非空属性进行升序排序。排序键必须唯一，这样当处理进度越过某个批次的最后一个值时，就不会跳过具有该值的其他对象。对于每个后续批次，使用 `.range().gt(lastValue)` 将结果过滤为值大于上一批次最后一个值的数据。此模式假设匹配的对象及其排序键值在多次查询之间保持不变。TypeScript v1 中的字符串属性不支持范围过滤，因此不能使用字符串主键来实现此模式。

有关 TSv2，请参阅[加载有序结果](/docs/foundry/ontology-sdk/typescript-osdk/#load-ordered-results)]；[排序与加载](/docs/foundry/functions/typescript-v2-migration/#ordering-and-loading)]列出了没有对应 TSv2 形式的 TSv1 功能。

例如，以下代码将检索入职日期最早的十名员工：

```typescript tab="TypeScript v1"
Objects.search()
    .employees()
    .orderBy(e => e.startDate.asc())
    .take(10)
```

再举一个例子，假设有一个对象类型 `claims`，其中包含某保险公司的事故理赔文本。假设您想查找涉及一辆红色汽车和一只鹿的特定理赔记录。如果没有 `.orderByRelevance()` 行，任何包含 `red`、`car`、`collision`、`with` 或 `deer` 中任一词语的结果都可能出现在前 10 条结果中。有了 `.orderByRelevance()` 行，前 10 条结果将是包含最多搜索词项的理赔记录，因此最相关的理赔记录会排在最前面。

以下示例筛选理赔记录，并按相关性排序：

```typescript tab="TypeScript v1"
const results = Objects.search()
    .claims()
    .filter(doc => doc.text.matchAnyToken("red car collision with deer"))
    .orderByRelevance()
    .take(10)
```

## 计算聚合

:::callout{theme="warning" title="TypeScript v1 中的聚合限制"}
TypeScript v1 Objects API 返回的聚合最多只能包含 **10,000 个桶**。如果超过此限制，将抛出错误。 <br><br>
使用 `.topValues()` 进行分桶时，如果数据包含超过 1,000 个不同的值，结果将是近似的。在这种情况下，排名靠前的值列表可能不准确。
:::

### 按属性对对象进行分组

在许多情况下，无需加载对象集中的所有对象。您只需加载值经过分桶后的聚合结果，即可进一步分析。

要开始计算聚合，请调用对象集上的 `.groupBy()` 方法。这样便可指定按对象集中某一对象类型的可搜索属性进行分桶。

对于 TSv2，请参阅[分组类型](/docs/foundry/ontology-sdk/typescript-osdk/#types-of-group-bys)。

例如，以下代码按入职日期对员工进行分组：

```typescript tab="TypeScript v1"
Objects.search()
    .employees()
    .groupBy(e => e.startDate.byDays())
```

指定按哪个属性进行分桶时，需要根据属性类型提供有关如何分桶的其他信息。对于 TSv2，请参阅[分组策略映射](/docs/foundry/functions/typescript-v2-migration/#group-by-strategy-mapping)。TypeScript v1 的分桶方法如下：

* 对于 `boolean` 属性，唯一可用的选项是 `.topValues()`。这会返回两个桶，一个对应 `true`，另一个对应 `false`。
* 对于字符串属性，有两种选项：
  * `.topValues()`：适用于需要快速响应的场景以及基数较小的属性。它按字符串属性中出现频率最高的前 1,000 个值进行分桶。设置此限制是为了确保返回的聚合结果不会过大。
  * `.exactValues()`：适用于需要更精确聚合的场景，并且可对高基数属性考虑最多 10,000 个桶。可通过 `.exactValues({"maxBuckets": numBuckets})` 指定要考虑的分桶数量，其中 `numBuckets` 必须为 0 到 10,000 之间的整数值。由于需要考虑更多结果，此方法的响应时间可能更长。
* 对于数值属性（例如 `Integer`、`Long`、`Float`、`Double`），有两种分桶选项：
  * `.byRanges()` 允许您指定应使用的精确范围。例如，您可以使用 `.byRanges({ min: 0, max: 50 }, { min: 50, max: 100 })`，将对象分入在此处指定的两个范围：\[0, 50] 和 \[50, 100]。范围中的 `min` 包含边界值，而 `max` 不包含边界值。您可以省略 `min` 或 `max`，以分别表示包含以下值的桶：从 -∞ 到 `max`，或从 `min` 到 ∞。
  * `.byFixedWidth()` 指定每个桶的宽度。例如，您可以使用 `.byFixedWidth(50)`，将对象分入宽度均为 50 的各个范围。
* 对于 `LocalDate` 属性，提供了多种便捷方法以实现轻松分桶：
  * `.byYear()`
  * `.byQuarter()`
  * `.byMonth()`
  * `.byWeek()`
  * `.byDays()` 按天对值进行分桶。您可以传入要作为桶宽的天数。
* 对于 `Timestamp` 属性，适用的分桶选项与 `LocalDate` 相同，此外还有以下选项：
  * `.byHours()` 按小时对值进行分桶。您可以传入要作为桶宽的小时数。
  * `.byMinutes()` 按分钟对值进行分桶。您可以传入要作为桶宽的分钟数。
  * `.bySeconds()` 按秒对值进行分桶。您可以传入要作为桶宽的秒数。
* 对于 `Array` 属性，分桶选项由数组中元素的类型决定。具体而言，对于 `Array<PropertyType>`，您可以采用与 `PropertyType` 相同的分桶方法（例如，`Array<boolean>` 采用与 `boolean` 相同的分桶方法）。
  * 例如，假设您有一个名为 `employeeSet` 的对象集，其中包含 Alice 和 Bob；他们的 `Array<string>` 属性 `pastCountries` 分别保存 `["US", "UK"]` 和 `["US"]`，那么 `employeeSet.groupBy(e => e.pastCountries.exactValues()).count()` 将返回 `{ "US": 2, "UK": 1 }`。

按一个属性分组后，您可以选择调用 `.segmentBy()` 方法来执行进一步分桶。这样，您就可以计算按两个可搜索属性分桶的三维聚合。在 TypeScript v2 中，通过同一个 `$groupBy` 对象中的第二个键按第二个属性进行分桶，这会返回不同的结果结构；请参阅迁移指南中的[没有 TypeScript v2 等效项的功能](/docs/foundry/functions/typescript-v2-migration/#capabilities-with-no-typescript-v2-equivalent)。

例如，您可以使用以下方式按员工的入职日期和角色进行分组：

```typescript tab="TypeScript v1"
Objects.search()
    .employees()
    .groupBy(e => e.startDate.byDays())
    .segmentBy(e => e.role.topValues())
```

### 选择聚合指标

对对象集进行分组后，可以调用各种聚合方法，计算每个桶的聚合指标。在 TypeScript v1 中，需要属性的方法仅接受标记为可搜索的属性。有关 TypeScript v2 中的对应方法，请参阅迁移指南中的[聚合指标映射](/docs/foundry/functions/typescript-v2-migration/#aggregation-metric-mapping)表。TypeScript v1 可用的聚合方法包括：

* `.count()` 直接返回每个桶中的对象数量
* `.average()` 返回指定数值、时间戳或日期属性的平均值
* `.max()` 返回指定数值、时间戳或日期属性的最大值
* `.min()` 返回指定数值、时间戳或日期属性的最小值
* `.sum()` 返回指定数值属性的值总和
* `.cardinality()` 返回指定属性不同值数量的近似值

在 TypeScript v1 中，调用其中一种方法会返回 `TwoDimensionalAggregation` 或 `ThreeDimensionalAggregation`。如果在调用任一最终聚合方法之前调用了 `.segmentBy()`，则会返回 `ThreeDimensionalAggregation`。

[进一步了解这些聚合类型的结构，包括**有效的分桶类型**。](/docs/foundry/functions/types-reference/#aggregation-types)

计算所得的聚合结果会封装在 `Promise` 中，因为计算聚合需要从远程服务加载数据。可以使用 [async/await ↗](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function) 语法解包 `Promise` 结果。

下面是加载聚合并将其作为结果返回的完整 TypeScript v1 示例：

```typescript tab="TypeScript v1"
import { Double, Function, ThreeDimensionalAggregation } from "@foundry/functions-api";
import { Objects } from "@foundry/ontology-api";

export class AggregationFunctions {
    @Function()
    public async employeesByRoleAndOffice(): Promise<ThreeDimensionalAggregation<string, string, Double>> {
        return Objects.search()
            .employee()
            .groupBy(e => e.title.topValues())
            .segmentBy(e => e.office.topValues())
            .count();
    }
}
```

在 TypeScript v1 中，分组聚合结果已经具有 `ThreeDimensionalAggregation` 的结构，因此如上所示，函数可以直接返回。在 TSv2 中，`.aggregate()` 返回扁平的行数组，因此函数必须自行组装聚合类型。请参阅[聚合类型](/docs/foundry/functions/types-reference/#aggregation-types)和[分组](/docs/foundry/functions/typescript-v2-migration/#grouping)。

下面是在不使用 `groupBy` 语句的情况下进行聚合的完整示例。TypeScript v1 使用 `?? 0` 防止计数未定义：

```typescript tab="TypeScript v1"
import { Double, Function } from "@foundry/functions-api";
import { Objects } from "@foundry/ontology-api";

export class AggregationFunctions {
    @Function()
    public async employeesStats(): Promise<Double> {
        // Count of all employees, default to zero if count() returns undefined
        return Objects.search().employee().count() ?? 0;
    }
}
```

你也可以不使用 `groupBy`，只需替换上述 TypeScript v1 代码示例中的相应行，即可执行其他聚合，例如：

* 所有员工的数量：`Objects.search().employee().count();`（如上方示例所示）
* 员工的平均任期：`Objects.search().employee().average(e => e.tenure);`
* 员工的最长任期：`Objects.search().employee().max(e => e.tenure);`
* 员工的最短任期：`Objects.search().employee().min(e => e.tenure);`
* 所有员工薪资的总和：`Objects.search().employee().sum(e => e.salary);`
* 办公室数量：`Objects.search().employee().cardinality(e => e.office);`

如需了解如何在内存中操控聚合结果，请参阅[创建自定义聚合](/docs/foundry/functions/create-custom-aggregation/)指南。
