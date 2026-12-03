<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/python-functions-create-custom-aggregation/
  原文标题: Documentation | Python > Create a custom aggregation
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 创建自定义聚合

函数可用于基于本体中的数据计算自定义聚合，并将其呈现在 Workshop（低代码应用构建器）的图表控件中。本指南将介绍如何编写自定义聚合逻辑：从本体加载聚合数据、处理结果以生成对未来结果的预测，并返回修改后的结果。

以下参考资料可能有助于您完成本节内容：

* 有关 [Python 聚合类型](/docs/foundry/functions/types-reference/#aggregation-types) 的参考文档

:::callout{theme="warning"}
`.from_osdk()` 中的 `TwoDimensionalAggregation` 和 `ThreeDimensionalAggregation` 仅在使用 Python OSDK v2 时受支持。
:::

## 加载聚合

在本例中，假设您拥有一个包含费用数据的本体，其中每个 `expense` 对象都具有部门名称、费用 `date` 和费用 `amount` 属性。如果您想估算未来六个月各部门的月度支出，可以先加载月度支出的聚合数据：

```python
client = FoundryClient()
result: AggregateObjectsResponse = (
    client.ontology.objects.Expense
    .group_by(Expense.object_type.department_name.exact())
    .group_by(Expense.object_type.date.exact())
    .sum(Expense.object_type.amount)
    .compute()
)
```

## 处理聚合结果

接下来，您可以外推未来六个月各部门的支出。对于本例，可以采用一种简单方法，将最后一个月的数值作为未来六个月的估算值。

```python
current_buckets = ThreeDimensionalAggregation.from_osdk(result, "departmentName", "date")
modified_buckets: list[NestedBucket[str, Range[Date], Double]] = []
date_format = "%Y-%m-%d"
for bucket in current_buckets.buckets:
    # Find the bucket corresponding to the most recent month
    last_bucket: SingleBucket[Date, Double] = bucket.buckets[-1]

    next_six_months: list[SingleBucket[Range[Date], Double]] = []
    # The `date` field has been converted to a string formatted YYYY-MM-DD.
    # Convert to type `Date` from the string. Convert back to a string when
    # creating a SingleBucket object for each month
    current_month: Date = datetime.strptime(last_bucket.key, date_format).date()

    # Loop six times
    for _ in range(6):
        # Construct the next month from the current month
        next_month = current_month + relativedelta(months=1)
        # Add a new bucket which uses the next month as the date range
        # and the most recent months amount as the value
        next_six_months.append(SingleBucket(Range(min=current_month, max=next_month), last_bucket.value))
        current_month = next_month

    # Append the modified results as a NestedBucket
    modified_buckets.append(NestedBucket(bucket.key, next_six_months))
```

## 返回聚合

现在，您已经为未来六个月创建了估算值，可以将这些估算值作为 `ThreeDimensionalAggregation` 返回：

```python
return ThreeDimensionalAggregation(modified_buckets)
```

此函数的完整示例代码如下：

```python
from dateutil.relativedelta import relativedelta
from datetime import datetime

from functions.api import (
    Date,
    Double,
    NestedBucket,
    SingleBucket,
    Range,
    ThreeDimensionalAggregation,
    function,
)
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Expense


@function
def estimated_department_expenses() -> ThreeDimensionalAggregation[str, Range[Date], Double]:
    client = FoundryClient()
    result = (
        client.ontology.objects.Expense
        .group_by(Expense.object_type.department_name.exact())
        .group_by(Expense.object_type.date.exact())
        .sum(Expense.object_type.amount)
        .compute()
    )

    current_buckets = ThreeDimensionalAggregation.from_osdk(result, "departmentName", "date")
    modified_buckets: list[NestedBucket[str, Range[Date], Double]] = []
    date_format = "%Y-%m-%d"
    for bucket in current_buckets.buckets:
        # Find the bucket corresponding to the most recent month
        last_bucket: SingleBucket[Date, Double] = bucket.buckets[-1]

        next_six_months: list[SingleBucket[Range[Date], Double]] = []
        # The `date` field has been converted to a string formatted YYYY-MM-DD.
        # Convert to type `Date` from the string.
        current_month: Date = datetime.strptime(last_bucket.key, date_format).date()

        # Loop six times
        for _ in range(6):
            # Construct the next month from the current month
            next_month = current_month + relativedelta(months=1)
            # Add a new bucket which uses the next month as the date range
            # and the most recent months amount as the value
            next_six_months.append(SingleBucket(Range(min=current_month, max=next_month), last_bucket.value))
            current_month = next_month

        # Append the modified results as a NestedBucket
        modified_buckets.append(NestedBucket(bucket.key, next_six_months))

    return ThreeDimensionalAggregation(modified_buckets)
```

生成的聚合结果可用于 Workshop（低代码应用构建器）图表，以显示未来六个月的每月支出估算。
