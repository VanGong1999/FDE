<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/create-custom-aggregation/
  原文标题: Documentation | Functions on objects > Create a custom aggregation (TSv1)
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 创建自定义聚合

函数可用于基于本体中的数据计算自定义聚合，随后在 Workshop（低代码应用构建器）的图表组件中呈现。本指南将介绍如何编写自定义聚合逻辑：从本体加载聚合数据，对结果进行 manipulate 以生成对未来结果的预测，并返回修改后的结果。

本页介绍 TypeScript v1。对于 Python，请参阅[使用 Python 函数创建自定义聚合](/docs/foundry/functions/python-functions-create-custom-aggregation/)；对于 TypeScript v2，请参阅 OSDK 参考中的[聚合](/docs/foundry/ontology-sdk/typescript-osdk/#aggregations)。

完成本节内容时，以下参考资料可能会有所帮助：

* [对象集聚合](/docs/foundry/functions/api-object-sets/#computing-aggregations)]参考
* [聚合类型](/docs/foundry/functions/types-reference/#aggregation-types)]参考
* [使用 Python 函数创建自定义聚合](/docs/foundry/functions/python-functions-create-custom-aggregation/)]，即本指南的 Python 版本
* TypeScript OSDK 参考中的[聚合](/docs/foundry/ontology-sdk/typescript-osdk/#aggregations)，其中包含 TypeScript v2 聚合术语

## 加载聚合

TypeScript v1 会将聚合构建为 `.groupBy()`、`.segmentBy()` 与 `Objects.search()` 上的指标方法构成的调用链。TypeScript v1 聚合指标仅接受标记为可搜索的属性。字符串属性提供两种分桶策略，二者均设有最大桶数限制，超过该上限后采用近似计算：`.topValues()` 按前 1,000 个值进行分桶，能够快速返回结果；`.exactValues()` 最多考虑 10,000 个桶，因此速度也相应较慢。

有关 TypeScript v2 聚合术语，请参阅 TypeScript OSDK 参考中的[聚合](/docs/foundry/ontology-sdk/typescript-osdk/#aggregations)。迁移指南将每一种 TypeScript v1 [分桶方法](/docs/foundry/functions/typescript-v2-migration/#group-by-strategy-mapping)]和[聚合指标](/docs/foundry/functions/typescript-v2-migration/#aggregation-metric-mapping)]映射到对应的 TypeScript v2 方法，并列出[没有 TypeScript v2 等价项的功能](/docs/foundry/functions/typescript-v2-migration/#capabilities-with-no-typescript-v2-equivalent)。

在本例中，假设您有一个由费用对象组成的本体，其中每个 `expense` 对象都包含部门名称、费用 `date` 和费用 `amount` 等属性。如果希望估算未来六个月各部门的月度支出，可以先加载月度支出的聚合数据：

```typescript tab="TypeScript v1"
const result = await Objects.search()
    .expenses()
    .groupBy(expense => expense.departmentName.topValues())
    .segmentBy(expense => expense.date.byMonth())
    .sum(expense => expense.amount);
```

## 操作聚合结果

在 `.groupBy()` 之后调用 `.segmentBy()` 会生成 `ThreeDimensionalAggregation`，因此 `result.buckets` 已按部门嵌套，每个部门对应一个桶。每个内层桶的键都是一个 `IRange<Timestamp>`，其中同时包含该月份的两个端点：`min` 为包含式端点，`max` 为排除式端点。每个 `Timestamp` 值都支持通过 `.plusMonths()` 等方法执行日历运算。

接下来，可以外推各部门未来六个月的支出。在本例中，可以采用一种简单方法，即以最后一个月的数值作为未来六个月的估算值。

```typescript tab="TypeScript v1"
const modifiedBuckets = result.buckets.map(bucket => {
    // Find the bucket corresponding to the most recent month
    const lastBucket = bucket.value[bucket.value.length - 1];

    let nextSixMonths: IBaseBucket<IRange<Timestamp>, Double>[] = [];
    let currentMonth = lastBucket.key.max!;
    // Loop six times
    for (let i = 0; i < 6; i++) {
        // Find the end of this range (the following month)
        const nextMonth = currentMonth.plusMonths(1);
        // Add a new bucket which uses the next month as the date range
        // and the most recent month as the value
        nextSixMonths.push({
            key: {
                min: currentMonth,
                max: nextMonth,
            },
            value: lastBucket.value,
        });
        currentMonth = nextMonth;
    }

    // Return the modified results
    return { key: bucket.key, value: nextSixMonths };
});
```

在 TypeScript v2 中，`.aggregate()` 返回的是扁平的行数组，而不是嵌套分桶，因此，必须返回三维聚合的函数需要自行重新构建嵌套结构。请参阅迁移指南中的[分组](/docs/foundry/functions/typescript-v2-migration/#grouping)。

## 返回聚合结果

创建了未来六个月的估算值后，您现在可以返回这些估算值：

```typescript tab="TypeScript v1"
return { buckets: modifiedBuckets };
```

TypeScript v1 将分桶封装在一个对象的 `buckets` 键下，嵌套层级以 `value` 为键。在 TypeScript v1、TypeScript v2 和 Python 中，返回类型均为 `ThreeDimensionalAggregation`，但各版本在函数内部构建该值的方式有所不同。因此，迁移后，使用此函数的 Workshop（低代码应用构建器）图表仍可正常工作。请参阅[聚合类型](/docs/foundry/functions/types-reference/#aggregation-types)了解每个版本所期望的结构，并参阅[使用 Python 函数创建自定义聚合](/docs/foundry/functions/python-functions-create-custom-aggregation/)了解 Python 的 `NestedBucket` 类和 `SingleBucket` 类。

此函数的完整示例代码如下：

```typescript tab="TypeScript v1"
@Function()
public async estimatedDepartmentExpenses(): Promise<ThreeDimensionalAggregation<string, IRange<Timestamp>, Double>> {
    const result = await Objects.search()
        .expenses()
        .groupBy(expense => expense.departmentName.topValues())
        .segmentBy(expense => expense.date.byMonth())
        .sum(expense => expense.amount);

    const modifiedBuckets = result.buckets.map(bucket => {
        // Find the bucket corresponding to the most recent month
        const lastBucket = bucket.value[bucket.value.length - 1];

        let nextSixMonths: IBaseBucket<IRange<Timestamp>, Double>[] = [];
        let currentMonth = lastBucket.key.max!;
        // Loop six times
        for (let i = 0; i < 6; i++) {
            // Find the end of this range (the following month)
            const nextMonth = currentMonth.plusMonths(1);
            // Add a new bucket which uses the next month as the date range
            // and the most recent month as the value
            nextSixMonths.push({
                key: {
                    min: currentMonth,
                    max: nextMonth,
                },
                value: lastBucket.value,
            });
            currentMonth = nextMonth;
        }

        // Return the modified results
        return { key: bucket.key, value: nextSixMonths };
    });

    return { buckets: modifiedBuckets };
}
```

生成的聚合结果可用于 Workshop 图表，以显示未来六个月的月度支出估算值。
