<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-inline-metrics/
  原文标题: Documentation | Dynamic Scheduling > Inline metrics
  所属栏目: dynamic-scheduling
  抓取时间: 2026-12-02
-->
# 内联指标

内联指标为应用构建者提供了一种精简的方式，用于在图表中直接显示关键数据。

* 标头指标与小组件的时间线（x 轴）对齐，提供整个日程安排的高层级聚合数据。
* 行指标与每一行对齐，提供有关单个资源对象调度和分配情况的洞察。


本页的代码示例同时提供 [TypeScript v1](/docs/foundry/functions/typescript-v1-getting-started/) 和 [TypeScript v2](/docs/foundry/functions/typescript-v2-getting-started/) 函数版本。请选择与你的函数版本对应的选项卡。TypeScript v1 将每个函数定义为导出类上的一个方法，使用来自 `@foundry/functions-api` 的 `@Function()` 装饰器进行标注，并通过 `Objects.search()` 查询本体。TypeScript v2 使用 `export default` 定义函数，从 `@osdk/functions` 导入类型，并通过[本体 SDK](/docs/foundry/ontology-sdk/typescript-osdk/)]客户端或作为参数传入的 `ObjectSet` 查询本体。要进行完整比较，请参阅 [TypeScript v1 与 TypeScript v2 对比](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)]。

## 函数签名

内联指标要求函数返回一个与以下结构匹配的[自定义类型](/docs/foundry/functions/types-reference/)]列表：

```typescript tab="TypeScript v1"
interface InlineMetricsBucket {
    range: IRange<Timestamp>;
    value: Double
}
```

```typescript tab="TypeScript v2"
import { Double, Range, TimestampISOString } from "@osdk/functions";

interface InlineMetricsBucket {
    range: Range<TimestampISOString>;
    value: Double;
}
```

内联指标也可以支持其他返回类型。

```typescript tab="TypeScript v1"
// NOTE: The name of the interface is not important - only the names of the keys
interface InlineMetricsBucketInteger {
    range: IRange<Timestamp>;
    value: Integer
}

interface InlineMetricsBucketString {
    range: IRange<LocalDate>;
    value: string
}
```

```typescript tab="TypeScript v2"
import { DateISOString, Integer, Range, TimestampISOString } from "@osdk/functions";

// NOTE: The name of the interface is not important - only the names of the keys
interface InlineMetricsBucketInteger {
    range: Range<TimestampISOString>;
    value: Integer;
}

interface InlineMetricsBucketString {
    range: Range<DateISOString>;
    value: string;
}
```

`range` 键可支持基于 `Timestamp`、`LocalDate` 或 `Integer` 的范围类型（数值以纪元毫秒表示）。TypeScript v1 使用来自 `@foundry/functions-api` 的 `IRange` 类型，而 TypeScript v2 使用来自 `@osdk/functions` 的对应 `Range` 类型，其内部类型可以是 `TimestampISOString`、`DateISOString` 或 `Integer`。这两种类型对端点的命名方式不同：`IRange<T>` 包含 `min` 和 `max`，而 `Range<T>` 包含 `startValue` 和 `endValue`。

`value` 键可支持 `string`、`Integer` 或 `Double` 值。

## 标头指标函数示例

```typescript tab="TypeScript v1"
import { Double, Function, IRange, Timestamp } from "@foundry/functions-api";
import { Objects } from "@foundry/ontology-api";

interface InlineMetricBucketV1Double {
    range: IRange<Timestamp>;
    value: Double;
}

export class MyFunctions {
    // Counts the number of tasks within the given range bucketed by a step in days
    @Function()
    public getInlineMetricsV1WithObjectCounts(startTime: Timestamp, endTime: Timestamp, step: Double): Array<InlineMetricBucketV1Double> {
        const tasks = Objects.search().schedulingMaintenanceTask().filter(x =>
            x.startTime.range().gte(startTime).lte(endTime)
        ).all();
        const buckets: InlineMetricBucketV1Double[] = [];

        let current = startTime;
        let count = 0
        while (current < endTime) {
            const currentEnd: Timestamp = current.plusDays(step);
            const tasksInRange = tasks.filter(x => x.startTime! >= current && x.startTime! <= currentEnd);
            buckets.push({
                range: {
                    min: current,
                    max: currentEnd
                },
                value: tasksInRange.length
            })
            current = currentEnd;
            count++;
        }
        return buckets
    }
}
```

```typescript tab="TypeScript v2"
import { Client } from "@osdk/client";
import { Double, Range, TimestampISOString } from "@osdk/functions";
import { SchedulingMaintenanceTask } from "@ontology/sdk";

interface InlineMetricBucketDouble {
    range: Range<TimestampISOString>;
    value: Double;
}

// Counts the number of tasks within the given range bucketed by a step in days
export default async function getInlineMetricsWithObjectCounts(
    client: Client,
    startTime: TimestampISOString,
    endTime: TimestampISOString,
    step: Double
): Promise<Array<InlineMetricBucketDouble>> {
    const tasks = await Array.fromAsync(
        client(SchedulingMaintenanceTask)
            .where({ startTime: { $gte: startTime, $lte: endTime } })
            .asyncIter()
    );
    const buckets: InlineMetricBucketDouble[] = [];

    let current = new Date(startTime);
    const end = new Date(endTime);
    while (current < end) {
        const currentEnd = new Date(current);
        currentEnd.setUTCDate(currentEnd.getUTCDate() + step);
        const tasksInRange = tasks.filter(t =>
            t.startTime != null &&
            new Date(t.startTime) >= current &&
            new Date(t.startTime) <= currentEnd
        );
        buckets.push({
            range: {
                startValue: current.toISOString(),
                endValue: currentEnd.toISOString(),
            },
            value: tasksInRange.length,
        });
        current = currentEnd;
    }
    return buckets;
}
```

由于表头指标会作为标题显示在 x 轴旁，因此这些函数不一定以特定对象作为输入。

## 示例行指标函数

```typescript tab="TypeScript v1"
import { Double, Function, IRange, Timestamp } from "@foundry/functions-api";
import { ObjectSet, SchedulingTechnician_1 } from "@foundry/ontology-api";

interface InlineMetricBucketV1String {
    range: IRange<Timestamp>;
    value: string;
}

export class MyFunctions {
    // Returns the name of the row alongside the number bucket to which it belongs
    @Function()
    public getInlineMetricsV1StringWithObject(techs: ObjectSet<SchedulingTechnician_1>, startTime: Timestamp, endTime: Timestamp, step: Double): Array<InlineMetricBucketV1String> {
        const techName = techs.all()[0].fullName;
        const buckets: Array<InlineMetricBucketV1String> = [];

        let current = startTime;
        let count = 0;
        while (current < endTime) {
            const currentEnd: Timestamp = current.plusDays(step);
            buckets.push({
                range: {
                    min: current,
                    max: currentEnd
                },
                value: `${techName}-${count}`,
            })
            current = currentEnd;
            count++;
        }
        return buckets
    }
}
```

```typescript tab="TypeScript v2"
import { ObjectSet } from "@osdk/client";
import { Double, Range, TimestampISOString } from "@osdk/functions";
import { SchedulingTechnician } from "@ontology/sdk";

interface InlineMetricBucketString {
    range: Range<TimestampISOString>;
    value: string;
}

// Returns the name of the row alongside the number bucket to which it belongs
export default async function getInlineMetricsStringWithObject(
    techs: ObjectSet<SchedulingTechnician>,
    startTime: TimestampISOString,
    endTime: TimestampISOString,
    step: Double
): Promise<Array<InlineMetricBucketString>> {
    const firstPage = await techs.fetchPage({ $pageSize: 1 });
    const techName = firstPage.data[0].fullName;
    const buckets: Array<InlineMetricBucketString> = [];

    let current = new Date(startTime);
    const end = new Date(endTime);
    let count = 0;
    while (current < end) {
        const currentEnd = new Date(current);
        currentEnd.setUTCDate(currentEnd.getUTCDate() + step);
        buckets.push({
            range: {
                startValue: current.toISOString(),
                endValue: currentEnd.toISOString(),
            },
            value: `${techName}-${count}`,
        });
        current = currentEnd;
        count++;
    }
    return buckets;
}
```

行指标接受相应的行对象作为运行时输入。在配置函数时，可以将对象参数指定为运行时输入，组件会自动将对应的行传递给函数。


## 组件配置

排程甘特图组件的配置包含一个 **指标** 区域，其中提供标题级和行级指标的选项。


在指标配置中，可以提供显示标题、选择图标和/或设置条件着色。
