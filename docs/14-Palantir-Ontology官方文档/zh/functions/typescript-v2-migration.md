<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/typescript-v2-migration/
  原文标题: Documentation | TypeScript v2 > Migrate from TypeScript v1 to TypeScript v2
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 从 TypeScript v1 迁移到 TypeScript v2

本指南介绍将现有 TypeScript 函数从 v1 迁移到 v2 时可能遇到的语法和结构差异。有关 v2 的增强功能以及各版本支持的内容，请参阅[功能支持文档](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)。

## 声明函数

在 TypeScript v1 中，要将函数发布到平台，必须使用 `@foundry/functions-api` 包中的 `@Function()` 装饰器对其进行标注。此外，该函数必须是某个类的方法，而该类需从仓库根目录下的 `index.ts` 文件导出。

```typescript tab="TypeScript v1"
// src/index.ts

import { Function } from "@foundry/functions-api";

export class MyFunctions {

    @Function()
    public reverseStringArray(arr: string[]): string[] {
        return arr.reverse();
    }
}
```

在 TypeScript v2 中，要将函数发布到平台，必须将其编写在 `src/functions` 目录下的文件中，并使用 `export default` 将其导出。每个文件只能导出一个函数。

```typescript tab="TypeScript v2"
// src/functions/reverseStringArray.ts

export default function reverseStringArray(
    arr: string[]
): string[] {
    return arr.reverse();
}
```

为了让仓库井然有序，我们建议在 `src/functions` 目录下将相关函数归入子目录。例如，以下文件夹结构将函数组织到 `payroll` 和 `staffing` 子目录中，使职责划分更加清晰。


有关更多信息，请参阅我们的[TypeScript v2 函数入门](/docs/foundry/functions/typescript-v2-getting-started/)文档。

## 使用 `@osdk/functions` 包

在 TypeScript v1 中，必须从 `@foundry/functions-api` 包导入 `Integer` 和 `Double` 等基本类型，才能在函数签名中使用它们。然而，在 TypeScript v2 中，必须改用 `@osdk/functions` 包。

以下示例从 `@foundry/functions-api` 包导入 `Integer` 类型，并在 TypeScript v1 函数的签名中使用它，以计算两个整数的最大公约数：

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";

export class MyFunctions {

    @Function()
    public gcd(a: Integer, b: Integer): Integer {
        if (b === 0) {
            return a;
        }
        return gcd(b, a % b);
    }
}
```

在 TypeScript v2 中，TypeScript 核心逻辑保持不变，但必须使用 `@osdk/functions` 包中的 `Integer` 类型：

```typescript tab="TypeScript v2"
import { Integer } from "@osdk/functions";

export default function gcd(a: Integer, b: Integer): Integer {
    if (b === 0) {
        return a;
    }
    return gcd(b, a % b);
}
```

有关如何在 TypeScript v1 和 TypeScript v2 函数中导入和使用类型的示例，请参阅[类型参考](/docs/foundry/functions/types-reference/)。

## 日期和时间戳

TypeScript v1 使用 `@foundry/functions-api` 包中的 `LocalDate` 和 `Timestamp` 类型处理时间数据。TypeScript v2 使用 `@osdk/functions` 包中的 `DateISOString` 和 `TimestampISOString` 类型取代它们，并以 [ISO 8601 ↗](https://www.iso.org/iso-8601-date-and-time-format.html) 字符串表示日期和时间戳。

TypeScript v2 函数可以使用 NPM 生态系统中任意可用的日期和时间戳库，例如 [dayjs ↗](https://www.npmjs.com/package/dayjs)、[date-fns ↗](https://www.npmjs.com/package/date-fns) 和 [luxon ↗](https://www.npmjs.com/package/luxon)。

## 生成本体 SDK

TypeScript v2 函数原生支持通过 [本体 SDK](/docs/foundry/ontology-sdk/typescript-osdk/) 查询和编辑本体。与 TypeScript v1 一样，TypeScript v2 仓库允许你通过 [**资源导入**侧边栏](/docs/foundry/functions/resource-imports-sidebar/) 导入本体实体。添加对象类型和链接类型后，系统会提示你创建本体 SDK 的初始版本。


选择 **创建**，然后为本体 SDK 指定一个名称。首个版本生成后，此名称无法更改。选择 **创建新版本** 以生成本体 SDK。


本体 SDK 创建完成后，你会看到将其安装到工作区的选项。选择 **安装** 会把本体 SDK 作为依赖项添加到 `package.json` 文件中，并使其可在 TypeScript 代码中使用。


查看侧边栏中的 **文档** 选项卡，了解在 TypeScript 中使用本体的全面示例。

## 查询本体

在 TypeScript v1 中，要对本体执行搜索，必须从 `@foundry/ontology-api` 包导入 `Objects`：

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";
import { Objects } from "@foundry/ontology-api";

export class MyFunctions {

    @Function()
    public async countAircraft(): Promise<Integer> {
        const count = await Objects.search().aircraft().count() ?? 0;

        return count;
    }
}
```

在 TypeScript v2 中，必须将本体 SDK 客户端指定为函数签名中的第一个参数，以访问该客户端：

```typescript tab="TypeScript v2"
import { Aircraft } from "@ontology/sdk";
import { Client } from "@osdk/client";
import { Integer } from "@osdk/functions";

export default async function countAircraft(client: Client): Promise<Integer> {
    const aircraft = await client(Aircraft).aggregate({
        $select: {
            $count: "unordered"
        }
    });

    return aircraft.$count;
}
```

本节其余内容将 TypeScript v1 的查询术语映射到 TypeScript v2 中的对应术语。有关完整的 TypeScript v2 查询术语，请参阅 [TypeScript OSDK 参考文档](/docs/foundry/ontology-sdk/typescript-osdk/)。

在两个版本中，你用于过滤、排序或聚合的每个属性都必须在本体管理器中标记为 `Searchable`。`Searchable` 控制属性的索引方式，因此该要求属于本体，而不是任一 SDK。区别在于问题的暴露时机：在 TypeScript v1 中，代码生成器会省略未标记属性的过滤、排序和聚合方法，因此使用这些方法时无法编译；而本体 SDK 接受对象类型上的任意属性，并允许在 `.where()`、`$orderBy` 和 `.aggregate()` 中使用。

:::callout{theme="warning" title="迁移前确认可搜索性"}
迁移前，请在本体管理器中确认，你用于过滤、排序或聚合的每个属性均已标记为 `Searchable`。在 TypeScript v2 中，未标记的属性也可以通过编译，因此问题只会在函数运行时显现：例如 `$containsAnyTerm` 这样的全文谓词会返回空页面，而不是报错，因此过滤操作可能未匹配到任何内容，却仍报告成功。
:::

### 过滤运算符映射

在 TypeScript v1 中，`.filter()` 方法接受根据所过滤属性的类型选择的过滤定义。TypeScript v2 将这一系列方法替换为单次 `.where()` 调用，该调用接受一个子句对象。下表将每个 TypeScript v1 过滤方法映射到其 TypeScript v2 where 子句键及适用的属性类型。

TypeScript v2 的限制比 TypeScript v1 中对应的限制更严格：地理空间属性仅接受 `$within`、`$intersects` 和 `$isNull`，数组属性仅接受 `$contains` 和 `$isNull`。请参阅 TypeScript OSDK 参考文档中的 [过滤](/docs/foundry/ontology-sdk/typescript-osdk/#filtering)]，了解其中记录的每种过滤器的结构；该文档未涵盖 `$within`、`$intersects` 或 `$interval`。

| TypeScript v1 | TypeScript v2 where 子句键 | 适用于 |
|---|---|---|
| `.exactMatch(value)` | `$eq`，或使用裸值 | Boolean, Datetime, Number, String |
| `.exactMatch(...values)` | `$in: [...]` | Boolean, Datetime, Number, String |
| `Filters.not(exactMatch)` | `$ne` | Boolean, Datetime, Number, String |
| `.hasProperty()` | `$isNull: false` | Array, Boolean, Datetime, Geopoint, GeoShape, Number, String |
| `Filters.not(hasProperty())` | `$isNull: true` | Array, Boolean, Datetime, Geopoint, GeoShape, Number, String |
| `.range().lt(x)` | `$lt` | Datetime, Number |
| `.range().lte(x)` | `$lte` | Datetime, Number |
| `.range().gt(x)` | `$gt` | Datetime, Number |
| `.range().gte(x)` | `$gte` | Datetime, Number |
| `.isTrue()` / `.isFalse()` | `$eq: true` / `$eq: false` | Boolean |
| `.matchAnyToken(...)` | `$containsAnyTerm` | String |
| `.matchAllTokens(...)` | `$containsAllTerms` | String |
| `.phrase(...)` | `$containsAllTermsInOrder` | String |
| `.phrasePrefix()`, `.prefixOnLastToken()` | `$interval`，通过 `$match` 和 `$prefixOnLastTerm: true` 携带搜索字符串 | String |
| `.contains(...)` | `$contains`，恰好接受一个内部过滤器 | Array |
| `.withinDistanceOf()`, `.withinPolygon()`, `.withinBoundingBox()` | `$within` | Geopoint, GeoShape |
| `.intersectsPolygon()`, `.intersectsBoundingBox()` | `$intersects` | GeoShape |
| `.doesNotIntersectPolygon()`, `.doesNotIntersectBoundingBox()` | `$not`，其中包装 `$intersects` | GeoShape |
| `.isPresent()` | 不存在对应的 where 子句键 | Links |

三种行为差异会改变转换后过滤器的结构。有关 TSv2 子句结构规则本身，请参阅 [过滤](/docs/foundry/ontology-sdk/typescript-osdk/#filtering)]。

 * **有界范围会变为两个子句。** TypeScript v1 的 `.range().gte(a).lte(b)` 链式调用是单次调用，但 TypeScript v2 对每个属性仅接受一个运算符键，因此同一个过滤器会变为 `$and: [{ p: { $gte: a } }, { p: { $lte: b } }]`。
 * **多值 `.contains()` 会变为 `$or`。** TypeScript v1 的 `.contains()` 接受多个值并匹配其中任意一个，而 TypeScript v2 的 `$contains` 恰好接受一个内部过滤器。
 * **Datetime 比较采用 ISO 8601 字符串**，如 `{ $gt: "2010-10-01T00:00:00Z" }` 所示。

### 链接遍历映射

TypeScript v1 会在每个对象接口上为每种链接类型生成一个字段，并在对象集上为每种链接类型生成一个 `searchAround` 方法。TypeScript v2 将按链接区分的访问器嵌套在 `$link` 下，并将整个 `searchAround` 系列替换为单个 `pivotTo()` 方法。

| TypeScript v1 | TypeScript v2 |
|---|---|
| `SingleLink` 字段，可通过 `.get()` 或 `.getAsync()` 读取 | `$link.{linkApiName}.fetchOne()`；对于 `{ value }` / `{ error }` 包装器，使用 `fetchOneWithErrors()` 而不是抛出异常。请注意目标不存在时的行为变化：`.get()` 返回 `undefined`，而 `fetchOne()` 会抛出异常，`fetchOneWithErrors()` 会报告 `{ error }`，无法与任何其他失败区分 |
| `MultiLink` 字段，可通过 `.all()` 或 `.allAsync()` 读取 | `$link.{linkApiName}`，其本身已是一个 `ObjectSet`，可通过 `asyncIter()` 进行迭代 |
| 对象集上的 `searchAround<LinkApiName>()` | `pivotTo("<linkApiName>")` |

不要根据 `searchAround` 方法名推导链接 API 名称；方法名无法可靠地保留该名称。应改为查找链接 API 名称：在生成的 TypeScript v2 SDK 中，对象类型的 `$link` 容器所含键恰好就是链接 API 名称，而 `pivotTo()` 会原样采用该值。例如，API 名称为 `toOtherObjectType` 的链接可通过 `pivotTo("toOtherObjectType")` 进行遍历。

TypeScript v1 还会限制你可以如何使用从单个对象实例到达的链接：`MultiLink` 无法转换为对象集，因此必须先根据该对象重新构建对象集。在 TypeScript v2 中，可以直接进行链式调用，因为多重性为 many 的 `$link` 条目本身已经是 `ObjectSet`，而 `pivotTo()` 会返回该对象集。有关 TSv2 API 本身，请参阅 TypeScript OSDK 参考文档中的[链接](/docs/foundry/ontology-sdk/typescript-osdk/#links)。

### 分组策略映射

TypeScript v1 通过调用 `.groupBy()` 对聚合进行分桶，并根据属性类型选择分桶方法。TypeScript v2 则在单次 `.aggregate()` 调用中，以 `$groupBy` 对象中的值提供相同的信息。下表将每种 TypeScript v1 分桶方法映射到对应的 TypeScript v2 `$groupBy` 值。

`$ranges` 接受由二元组组成的数组，而 `$duration` 接受一个 `[value, unit]` 元组。范围包含起始值但不包含结束值，与 TypeScript v1 保持一致。只有 `"seconds"`、`"minutes"`、`"hours"` 和 `"days"` 接受任意值；粒度较粗的单位仅接受 `1`。有关分组策略本身，请参阅[分组类型](/docs/foundry/ontology-sdk/typescript-osdk/#types-of-group-bys)。

| TypeScript v1 | TypeScript v2 `$groupBy` 值 |
|---|---|
| `.exactValues()` | `"exact"` |
| `.exactValues({ maxBuckets: n })` | `{ $exactWithLimit: n }` |
| `.topValues()` | `"exact"` |
| `.byFixedWidth(50)` | `{ $fixedWidth: 50 }` |
| `.byRanges({ min: 0, max: 50 }, { min: 50, max: 100 })` | `{ $ranges: [[0, 50], [50, 100]] }` |
| `.byYear()` | `{ $duration: [1, "years"] }` |
| `.byQuarter()` | `{ $duration: [1, "quarters"] }` |
| `.byMonth()` | `{ $duration: [1, "months"] }` |
| `.byWeek()` | `{ $duration: [1, "weeks"] }` |
| `.byDays(n)` | `{ $duration: [n, "days"] }` |
| `.byHours(n)`、`.byMinutes(n)`、`.bySeconds(n)` | `{ $duration: [n, "hours"] }`、`{ $duration: [n, "minutes"] }`、`{ $duration: [n, "seconds"] }` |
| `.segmentBy(...)` | 同一个 `$groupBy` 对象中的第二个键 |

每个精确值分组请求都携带一个最大桶数，而且两个版本的默认值不同：TypeScript v1 中的 `.topValues()` 默认为 1,000，而 TypeScript v2 中的 `"exact"` 默认为 10,000。仅当属性的不同值数量不超过该上限时，结果才准确。超过该上限后，对象会从返回的分组中排除，聚合结果也将变为近似值。平台会在每个响应中报告结果是准确还是近似，但 TypeScript OSDK 未公开该字段，因此在 TypeScript v2 函数中，近似结果与精确结果在读取时表现相同。对于高基数属性，请使用 `{ $exactWithLimit: n }` 提高上限，或先使用 `.where()` 缩小对象集。布尔属性最多只有两个不同值，因此对单个布尔属性使用 `"exact"` 时，结果始终准确。

### 聚合指标映射

对对象集进行分组后，TypeScript v1 会调用 `.count()` 或 `.average()` 等聚合方法来计算指标。TypeScript v2 则在单次 `.aggregate()` 调用中，通过 `$select` 对象选择指标。下表将每种 TypeScript v1 聚合方法映射到对应的 TypeScript v2 `$select` 键。

每个非计数键都是形式为 `"<propertyApiName>:<metric>"` 的字符串，每个值都是排序指令：`"unordered"`、`"asc"` 或 `"desc"`。数值属性支持所有后缀；日期时间和时间戳属性仅支持 `min`、`max`、`approximateDistinct` 和 `exactDistinct`，其他所有类型仅支持两个去重计数后缀。有关聚合概念，请参阅 TypeScript OSDK 参考文档中的 [聚合](/docs/foundry/ontology-sdk/typescript-osdk/#aggregations)。

| TypeScript v1 | TypeScript v2 `$select` 键 |
|---|---|
| `.count()` | `$count: "unordered"` |
| `.average(e => e.p)` | `"p:avg": "unordered"` |
| `.max(e => e.p)` | `"p:max": "unordered"` |
| `.min(e => e.p)` | `"p:min": "unordered"` |
| `.sum(e => e.p)` | `"p:sum": "unordered"` |
| `.cardinality(e => e.p)` | `"p:approximateDistinct": "unordered"` |
| 无 TypeScript v1 等价形式 | `"p:exactDistinct": "unordered"` |

转换后的调用结构存在一项差异：`.aggregate()` 接受一个仅含两个键的单一请求对象，即必需键 `$select` 和可选键 `$groupBy`。不存在 `where` 键，因此在调用 `.aggregate()` 之前，应通过链式调用 `.where()` 过滤对象集。

结果结构也会发生变化，因此转换后的函数必须以不同方式读取其输出。有关 `$select` 指令、排序限制以及如何读取分组结果，请参阅 [聚合](/docs/foundry/ontology-sdk/typescript-osdk/#aggregations)。

### 无 TypeScript v2 等价项的功能

某些 TypeScript v1 查询功能在 TypeScript v2 中没有对应项，因此在转换搜索或聚合之前，需要先为其制定替代方案。

#### 过滤

* **基于链接存在性的过滤没有 where 子句键。** 在 TypeScript v1 中，`.isPresent()` 可将对象集过滤为至少包含一个给定类型的链接对象的对象；取反时，则过滤为不包含任何此类链接对象的对象。TypeScript v2 中没有能够实现此功能的 `$` 键。最接近的替代方案是使用派生属性：定义一个用于统计链接对象数量的派生属性，然后根据该计数大于零进行过滤。在依赖此方案之前，请先使用自己的数据进行测试；这是一种变通方案，并非受支持的等价方案。
* **`Fuzziness` 编辑距离没有 TypeScript v2 形式。** TypeScript v2 词项运算符 `$containsAnyTerm` 和 `$containsAllTerms` 接受普通的 `fuzzySearch` 布尔值，不提供编辑距离控制，因此 `Fuzziness.LEVENSHTEIN_ONE` 和 `Fuzziness.LEVENSHTEIN_TWO` 没有直接的 TypeScript v2 形式。`$containsAllTermsInOrder` 完全不支持模糊选项。`$interval` 键提供 `$fuzzy` 和 `$fuzziness` 两个子键，用于指定编辑距离，因此请先使用自己的数据测试这种构造方式，再决定是否依赖它。

#### 分组

* **开放式范围桶已被移除。** TypeScript v1 允许省略 `min` 或 `max`，从而获得从负无穷到 `max`，或从 `min` 到正无穷的范围桶。TypeScript v2 的 `$ranges` 元组要求同时提供两个端点。
* **TypeScript v2 无法对 `Long` 属性进行分组。** TypeScript v1 将 `Long` 列为可用于分组的数值类型之一，但 TypeScript v2 的类型未为 `Long` 属性提供 `$groupBy` 值。
* **TypeScript v2 不支持按数组属性分组。** TypeScript v1 为数组属性提供与其元素类型相同的分桶方法。TypeScript v2 的类型允许在 `$groupBy` 中传入数组属性，因此这个错误仍能通过编译，但结果不保证正确；请改为按标量属性分组。
* **TypeScript v2 中不存在 `segmentBy`。** TypeScript v1 在 `.groupBy()` 之后调用 `.segmentBy()`，以计算按两个属性分桶的三维聚合。TypeScript v2 中的等价方式是在同一个 `$groupBy` 对象中使用第二个键，但返回结构不同：TypeScript v1 生成嵌套桶，而 TypeScript v2 返回扁平的行数组，每行都带有一个 `$group` 对象，其中保存每个分组键的值。因此，必须返回三维聚合的函数需要自行重建嵌套结构；有关各版本所预期的结构，请参阅[聚合类型](/docs/foundry/functions/types-reference/#aggregation-types)。

#### 聚合指标

* **仅 TypeScript v1 支持对日期或时间戳求平均值。** TypeScript v1 的 `.average()` 接受时间戳和日期属性。TypeScript v2 对日期或时间戳属性仅提供 `min`、`max`、`approximateDistinct` 和 `exactDistinct`，因此对于这类属性，`avg` 和 `sum` 均不可用。
* **TypeScript v2 不支持指标别名。** 结果键始终根据属性和指标生成，因此，任何 `$select` 键若不是 `$count` 或 `"property:metric"` 字符串，就会引发类型错误。

#### 排序和加载

* **TypeScript v2 中不存在 `.take()` 或 `.limit()`。** 在 `fetchPage()` 或 `asyncIter()` 的选项中，通过 `$orderBy` 传递排序方式。对于 `fetchPage()`，`$pageSize` 设置每页结果的最大数量，最高为 10,000。即使可用结果更多，单页中的结果数也可能更少。要收集 `n` 个有序对象，请连续获取后续页面，直到已收集 `n` 个对象或没有更多页面。`asyncIter()` 会自行管理分页请求，并持续执行，直到对象集合耗尽。

  例如：

  ```typescript tab="TypeScript v2"
  import { ExampleDataAircraft } from "@ontology/sdk";
  import { Client, Osdk } from "@osdk/client";
  import { Integer } from "@osdk/functions";

  export default async function loadFirstNAircraft(
      client: Client,
      n: Integer,
  ): Promise<Osdk.Instance<ExampleDataAircraft, never, "tailNumber">[]> {
      const aircraft: Osdk.Instance<ExampleDataAircraft, never, "tailNumber">[] = [];
      let nextPageToken: string | undefined;

      while (aircraft.length < n) {
          const page = await client(ExampleDataAircraft).fetchPage({
              $select: ["tailNumber"],
              $orderBy: { tailNumber: "asc" },
              $pageSize: Math.min(n - aircraft.length, 10_000),
              $nextPageToken: nextPageToken,
          });
          aircraft.push(...page.data);
          nextPageToken = page.nextPageToken;

          // If there is no next page, do not start over
          if (nextPageToken == null) {
              break;
          }
      }

      return aircraft;
  }
  ```

* **TypeScript v2 中不存在 `.all()`。** TypeScript v1 的 `.all()` 和 `.allAsync()` 会一次性将整个对象集合实体化。TypeScript v2 使用 `asyncIter()` 进行迭代，或使用 `fetchPage()` 读取单个页面，详见[将对象加载到内存](#load-objects-into-memory)。

* **最近邻搜索上限已扩大。** TypeScript v1 将 `k` 值限制为 `0 < K <= 100`，而 TypeScript v2 的 `nearestNeighbors()` 方法接受介于 1 到 500 之间的 `numNeighbors`。因此，迁移后，TypeScript v1 中处于范围上限的搜索最多可以请求五倍数量的近邻。

* **相关性排序仅适用于最近邻搜索。** 在 TypeScript v2 中，`$orderBy: "relevance"` 适用于 `nearestNeighbors()` 搜索，其中 `numNeighbors` 用于限制结果数量，每个返回的对象都携带一个 `$score`。它对词元匹配 `where` 子句不起作用，因此，TypeScript v1 中先使用 `.matchAnyToken()` 过滤，再按相关性排序，最后取前 N 条结果的模式，在 TypeScript v2 中没有对应的实现。

## 识别对象

TypeScript v1 通过对象的 `rid`、`primaryKey` 和 `typeId` 字段公开对象的标识信息。TypeScript v2 为每个内置标识符字段添加 `$` 前缀，以将其与对象自身的属性区分开来，并新增 `$objectSpecifier`，这是一个同时编码对象类型和主键的字符串。由于只有读取操作选择通过 `$includeRid: true` 启用后才会包含 `$rid`，因此在 TypeScript v2 中，应使用 `$objectSpecifier` 而非 `$rid` 作为标识逻辑的依据。

### 标识符参考

下表将每个 TypeScript v1 标识符和类型映射到其 TypeScript v2 等价项。

| TypeScript v1 | TypeScript v2 | 说明 |
|---------------|---------------|-------|
| `obj.rid` | `obj.$rid` | 仅当读取操作传入 `$includeRid: true` 时存在。 |
| `obj.primaryKey` | `obj.$primaryKey` | 始终存在。 |
| `obj.typeId` | `obj.$apiName` 或 `obj.$objectType` | 始终存在。两者都包含对象类型的 API 名称；只有 `$apiName` 是字面量类型。 |
| 不可用 | `obj.$objectSpecifier` | 始终存在。即字符串 `"<apiName>:<primaryKey>"`。 |
| `Employee` | `Osdk.Instance<Employee>` | 已加载对象实例的类型。 |
| `OntologyObject` | 无等价项 | 最接近的类型是来自 `@osdk/api` 的 `OsdkBase`。 |
| `IsOntologyObject` | 无等价项 | 已移除，没有直接替代项。 |
| 带对象键的 `FunctionsMap<T, V>` | `Record<ObjectSpecifier<T>, V>` | 带标量键的 `FunctionsMap` 会变为普通的 `Record<K, V>`。请参阅[对象映射](/docs/foundry/functions/object-identifiers/#object-mappings)。 |

迁移后，比较两个对象是否相等会变得更简单。在 TypeScript v1 中，必须同时比较 `typeId` 和 `primaryKey`，因为主键仅在单个对象类型内唯一。TypeScript v2 将这两个值都编码在 `$objectSpecifier` 中，因此等效检查只需比较单个字符串；即使两个对象属于不同对象类型，该检查也仍然正确：

```typescript tab="TypeScript v2"
function isEqual(o1: { $objectSpecifier: string }, o2: { $objectSpecifier: string }): boolean {
    return o1.$objectSpecifier === o2.$objectSpecifier;
}
```

有关两个版本中以对象为键的 Map 示例，请参阅类型参考中的 [Map](/docs/foundry/functions/types-reference/#map)。有关两个示例的 TypeScript v1 形式，以及为何需要谨慎处理对象相等性的概念背景，请参阅[对象标识符](/docs/foundry/functions/object-identifiers/)。

## 编辑本体

若要在 TypeScript v1 中编写本体编辑函数，必须使用 `@foundry/functions-api` 包中的 `@OntologyEditFunction()` 装饰器对其进行标注，并为其指定 `void` 返回类型。你还必须应用 [`@Edits decorator`](/docs/foundry/functions/api-ontology-edits/#the-edits-decorator)，预先声明所有被编辑的对象类型，以便在调用由函数支持的操作之前，对这些对象类型的权限实施强制检查。

```typescript tab="TypeScript v1"
import { Edits, OntologyEditFunction } from "@foundry/functions-api";
import { Aircraft, Employee } from "@foundry/ontology-api";

export class MyOntologyEditFunctions {

    @Edits(Aircraft, Employee)
    @OntologyEditFunction()
    public myFunction(aircraft: Aircraft, employee: Employee): void {
        aircraft.businessCapacity = 3;
        employee.department = "HR";
    }
}
```

在 TypeScript v2 中，您必须从 `@osdk/functions` 包导入 `createEditBatch` 函数，以构建一个在执行期间使用的编辑存储。您必须使用 `Edits` 类型声明函数允许编辑哪些实体。这会在编译时强制执行类型安全；如果您尝试编辑类型不在 `Edits` 类型覆盖范围内的对象或链接，TypeScript 编译器将返回错误。

```typescript tab="TypeScript v2"
import { createEditBatch, Edits } from "@osdk/functions";
import { Aircraft, Employee } from "@ontology/sdk";
import { Client, Osdk } from "@osdk/client";

type OntologyEdit = Edits.Object<Aircraft> | Edits.Object<Employee>;

export default function myFunction(
    client: Client,
    aircraft: Osdk.Instance<Aircraft>,
    employee: Osdk.Instance<Employee>
): OntologyEdit[] {

    const batch = createEditBatch<OntologyEdit>(client);

    batch.update(aircraft, { businessCapacity: 3 });
    batch.update(employee, { department: "HR" });

    return batch.getEdits();
}
```

在 TypeScript v2 中，使用 `Edits.Interface<MyInterface>` 通过 [Palantir 本体（Ontology）接口](/docs/foundry/interfaces/interface-overview/)] 属性创建、更新和删除对象。有关详细信息，请参阅[本体编辑](/docs/foundry/functions/typescript-v2-ontology-edits/)]。

在 TypeScript v1 中，函数执行期间，编辑操作*不会*应用到本体。如[编辑和对象搜索文档](/docs/foundry/functions/edits-overview/#edits-and-object-search)]所述，对对象和链接的更改仅在函数执行完成后才会传播，而且仅当函数在由函数驱动的操作中被调用时才会传播。

TypeScript v2 将这一行为表达得更加明确。函数不再隐式累积编辑，而是必须使用编辑批处理来跟踪编辑，并在执行结束时返回这些编辑。

有关支持的操作完整列表，请参阅 TypeScript v2 文档中的[本体编辑](/docs/foundry/functions/typescript-v2-ontology-edits/)]部分。

TypeScript v2 还支持[暂存写入](/docs/foundry/functions/typescript-v2-staged-writes/)]，这是一种具有写后读保证的替代执行模型。暂存写入函数使用 `WriteableClient` 而不是 `createEditBatch`，无需显式返回编辑。

## 为对象生成唯一 ID

若要在 TypeScript v1 中为新创建的对象生成唯一 ID，请使用 `@foundry/functions-utils` 包中的 `Uuid` 实用工具。

```typescript tab="TypeScript v1"
import { Edits, OntologyEditFunction } from "@foundry/functions-api";
import { Uuid } from "@foundry/functions-utils";
import { FlightScenario, Objects } from "@foundry/ontology-api";

export class ExampleEditFunctions {

    @Edits(FlightScenario)
    @OntologyEditFunction()
    public createFlightScenario(): void {
        const scenario = Objects.create().flightScenarios(Uuid.random());
        scenario.scenarioName = "New scenario";
    }
}
```

TypeScript v2 在完整的 Node.js 环境中运行，因此您可以改用 `node:crypto` 核心模块：

```typescript tab="TypeScript v2"
import { FlightScenario } from "@ontology/sdk";
import { Client } from "@osdk/client";
import { createEditBatch, Edits } from "@osdk/functions";
import { randomUUID } from "node:crypto";

type OntologyEdit = Edits.Object<FlightScenario>;

export default function createFlightScenario(client: Client): OntologyEdit[] {

    const batch = createEditBatch<OntologyEdit>(client);

    batch.create(FlightScenario, {
        id: randomUUID(),
        scenarioName: "New scenario",
    });

    return batch.getEdits();
}
```

:::callout{theme="warning"}
请勿在函数体之外的模块顶层调用 `randomUUID` 或其他随机值生成器。TypeScript v2 函数采用热调用机制：所有模块级代码会在初始化期间求值一次，随后在后续调用中复用。这意味着，在模块层级调用 `randomUUID` 只会求值一次，并为每次热调用生成相同的值。请始终在函数体内生成随机值，以确保唯一性。
:::

## 将对象加载到内存

TypeScript v1 函数提供 `.all()` 和 `.allAsync()` API，可将特定类型的所有对象加载到内存中进行处理。然而，随着本体中的对象数量增长，这种方式可能导致较高的内存用量和较慢的性能。

```typescript tab="TypeScript v1"
import { Edits, OntologyEditFunction } from "@foundry/functions-api";
import { Aircraft, Objects } from "@foundry/ontology-api";

export class MyFunctions {

    @Edits(Aircraft)
    @OntologyEditFunction()
    public editAircraft(): void {

        const aircraft = Objects.search().aircraft().all();

        aircraft.forEach(a => {
            a.arrived = true;
        });
    }
}
```

TypeScript v2 函数支持通过本体 SDK 流式处理对象，无需一次性在内存中保留全部对象。在可行的情况下，我们建议采用这种方式。

```typescript tab="TypeScript v2"
import { Aircraft } from "@ontology/sdk";
import { Client } from "@osdk/client";
import { createEditBatch, Edits } from "@osdk/functions";

type OntologyEdit = Edits.Object<Aircraft>;

export default async function editAircraft(client: Client): Promise<OntologyEdit[]> {

    const batch = createEditBatch<OntologyEdit>(client);

    for await (const a of client(Aircraft).asyncIter()) {
        batch.update(a, { arrived: true });
    }

    return batch.getEdits();
}
```

如果数据规模不是问题，以下替代方案会加载特定类型的所有对象：

```typescript tab="TypeScript v2"
import { Aircraft } from "@ontology/sdk";
import { Client } from "@osdk/client";
import { createEditBatch, Edits } from "@osdk/functions";

type OntologyEdit = Edits.Object<Aircraft>;

export default async function editAircraft(client: Client): Promise<OntologyEdit[]> {

    const batch = createEditBatch<OntologyEdit>(client);

    const aircraft = await Array.fromAsync(client(Aircraft).asyncIter());

    aircraft.forEach(a => {
        batch.update(a, { arrived: true });
    });

    return batch.getEdits();
}
```
