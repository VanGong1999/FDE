<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-backend/aggregation-considerations/
  原文标题: Documentation | Overview and getting started > Aggregation considerations
  所属栏目: object-backend
  抓取时间: 2026-12-02
-->
# 聚合注意事项

在 Foundry 中，取决于您所处理数据的复杂度和数据量，由于高基数聚合本身的特性，应用显示的结果可能无法达到完全准确（也称为“不精确聚合”）。

`object-set-service` API 包含以下与聚合准确性相关的字段，您可以在适用的情况下使用这些字段来提高准确性：

* API 调用方可以在请求中添加 `AggregationExecutionMode` 并将其设置为 `PREFER_ACCURACY`。设置后，API 响应速度会较慢，但可提供更准确的结果，不过不保证完全准确。
* 聚合响应包含 `AggregateResultAccuracy` 字段，用于指示结果是否准确。

Foundry 中各项产品的行为略有不同，可能会以不同方式表明聚合结果不精确。请参阅以下章节，了解不精确聚合在 Foundry 中的表现形式，以及用户为确保结果准确性时应考虑的事项。

如需更多指导，请联系 Palantir Support。

## 对象浏览器和 Workshop（低代码应用构建器）

请查看以下两张直方图截图，其中展示了一个包含 20 million 个对象的数据集。第一张截图是导入对象浏览器的数据集，第二张截图是 Workshop 内的 Filter List 小组件。



这些直方图通过两个聚合请求构建。第一个请求尝试按计数获取前 100 个桶，并收到近似响应。第二个请求再次获取相同 100 个桶的计数，但还会将数据过滤至仅包含这 100 个桶，以确保计数准确。

虽然显示的计数是准确的，但第二个直方图仍不准确，因为第一个聚合响应本身并不准确，所以显示的桶并不是按计数计算的实际前 100 个桶。

对象浏览器和 Workshop 向 OSS 发出的请求不会指定 `AggregationExecutionMode`，而 OSS 默认使用 `PREFER_SPEED`。

## Quiver 数据透视表和 Workshop 数据透视表

在 Quiver 和 Workshop 数据透视表中按计数对列进行降序排序时，排名靠前的桶不会按正确顺序显示。在这种情况下，不精确聚合可能表现为以下错误消息之一：

* "`column` 的值过多，无法全部显示"
* "由于计算限制，当前显示近似结果"
* "每个属性仅加载前 1,000 个值。请过滤数据以获得更准确的结果。"

在以下示例中，`Example Bucket` 列未按预期以降序排列。




这些并不是按计数计算后排名最靠前的桶，因为 Quiver 和 Workshop 在为数据透视表提供数据的聚合请求中未指定排序顺序。排序是在前端使用返回的桶完成的。

## 本体 SDK（OSDK）

OSDK 设置为 `PREFER_ACCURACY`，由于其聚合复杂度有限，每个查询响应都会是 `ACCURATE`。


## 函数

函数始终使用 `PREFER_ACCURACY`，因此给定桶的值将始终正确。目前，在调用函数期间，无法同时 `groupBy` 和 `orderBy`。以下代码片段展示了后端中 `groupBy` 的当前示例及其在内存中的顺序。

```
    @Function()
    public async aggregateOnMoreBucketsThanAuthorized(): Promise<TwoDimensionalAggregation<string, Double>> {
        // Aggregate and sum
        const aggregation = await Objects.search()._af20mInstancesObv2()
                 .groupBy(o => o.exampleBucket.topValues())
                 .count()

        aggregation.buckets.sort((b1, b2) => b2.value - b1.value);
        return aggregation;
    }
```

示例结果：

```
{
  "buckets": [
    {
      "key": {
        "string": "10105",
        "type": "string"
      },
      "value": {
        "double": 461,
        "type": "double"
      }
    },
    {
      "key": {
        "string": "10163",
        "type": "string"
      },
      "value": {
        "double": 454,
        "type": "double"
      }
    },
    {
      "key": {
        "string": "10848",
        "type": "string"
      },
      "value": {
        "double": 454,
        "type": "double"
      }
    },
    ...

```
