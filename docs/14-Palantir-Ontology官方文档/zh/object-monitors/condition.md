<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-monitors/condition/
  原文标题: Documentation | Core concepts > Conditions
  所属栏目: object-monitors
  抓取时间: 2026-12-02
-->
# 条件

:::callout{theme="warning" title="停止使用"}
对象监控已被 [Automate](/docs/foundry/automate/overview/) 取代。Automate 是一款完全向后兼容的产品，为平台中的所有业务自动化提供统一入口。
:::

对象监控条件用于定义何时检测并记录新的受监控活动。**阈值**条件会持续产生 true 或 false 状态，而**事件**条件则生成离散事件。条件可以包含多个子条件，也可以引用多个[输入](/docs/foundry/object-monitors/input/)对象集。对象监控支持以下条件类型：

## 事件

事件条件是最常用的条件类型。事件条件包括对象添加到输入集或从输入集中移除，以及指标增加或减少条件。每个事件都发生在特定时间，属于离散事件。因此，它们在活动图中显示为圆点：


在以下示例中，事件条件使用单个输入探索，并检查何时在该探索中使用新对象。新对象的加入可能是因为对象刚刚创建，也可能是对象发生变更后符合了用于定义输入集的筛选条件。


某些事件条件可能需要阈值子条件。在这种情况下，只有主条件和子条件同时为 true，才会检测到事件。例如，可以使用阈值子条件检测输入对象数量何时增加，但前提是主条件得到满足，即输入集中已有至少 `N` 个对象。

## 阈值

阈值条件在输入集上运行，并随时间产生 `true` 或 `false` 状态。当阈值被向上或向下突破时，系统会记录活动。使用阈值的条件可以包含任意数量的嵌套子条件。

下面展示了对象监控应用中的一个阈值条件示例。在此示例中，该条件检查自定义 Sales Opportunity 对象群组中的 `amount` 总和何时大于 `10,000`。


:::callout{theme="neutral"}
阈值条件不支持[实时评估](/docs/foundry/object-monitors/evaluation/#realtime-evaluation)。
:::

## 基于函数

基于函数的条件用于定义更复杂的条件，包括事件或阈值规则选项不支持的任何情况。基于函数的条件通过定义并发布一个返回 `true` 或 `false` 布尔值的函数来工作。评估监控时，系统会调用该函数，响应必须指明本次执行的结果。如果状态发生变化，系统会记录一个事件。

函数应接受一个 `ObjectSet<>`，其类型为正在监控的对象类型，并返回一个布尔值，指示是否满足条件。详细了解如何[编写用于对象监控的函数](/docs/foundry/functions/use-functions/)。

以下示例使用函数计算输入集中 Sales Opportunity 对象的 `realized_amount` 总和何时小于 `expected_amount` 总和。


```
@Function()
/**
 * This function calculates if the realized amount for a set of sales opportunities is smaller than
 * the sum of all the opportunity amounts.
 */
public async calculateOpportunityUnderRealized(opportunities: ObjectSet<SalesOpportunity>): Promise<boolean> {
    let amount = await opportunities.sum(o => o.amount)
    let amountRealized = await opportunities.sum(o => o.amountRealized)
    if (amount !== null && amountRealized !== null && amountRealized < amount) {
        return true
    } else {
        return false
    }
}
```

:::callout{theme="neutral"}
由函数支持的条件不支持[实时评估](/docs/foundry/object-monitors/evaluation/#realtime-evaluation)]。此外，由函数支持的条件只能与阈值条件配合使用，并且只能输出单个布尔值。
:::
