<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-suggestion-functions/
  原文标题: Documentation | Dynamic Scheduling > Suggestion Functions
  所属栏目: dynamic-scheduling
  抓取时间: 2026-12-02
-->
# 建议函数

在调度和资源分配工作流中，一个关键挑战是确定特定事件可以在何时何地发生，或者可以移动到何处。大多数调度都存在限制，并非所有调度选项都同样适用；通过将这些限制条件和判定标准内置到逻辑中，工具可以帮助用户快速评估各种选择。建议函数（Suggestion Functions）功能可根据贵组织定义的逻辑，以可视化方式指示调度对象圆块的潜在放置位置是否合适，从而引导用户行为。

每个建议函数都由一个 TypeScript 函数提供支持。规则逻辑的输出可用于高亮显示可以执行分配的区域，或者反之，高亮显示无法执行分配的区域。应用构建者可以选择通过 Workshop 小组件配置中的设置来强制应用这些建议。启用后，该功能会将圆块强制放置到距离最近的高亮区域。

:::callout{theme="warning"}
调度甘特图中的建议函数结果属于静态结果。函数会在应用初次加载时运行，之后执行的所有操作均**不会**被纳入计算。这会影响该功能是否适合您的工作流。
:::

下面是两个如何有效使用建议函数的示例。

在下图中，建议函数用于指示被分配人员（本例中为“Susan”）的首选位置。绿色区域表示 Garden City 是 Susan 的首选位置，而以灰色标示的 Sandbar 则不是首选位置。


在下面的示例中，应用用于将航班分配给飞行员。绿色纵向时间切片向调度人员表明，不应调整航班的开始/结束时间，只能调整飞行员人选。


## 函数接口

以下类型说明了编写搜索函数所需的信息。该搜索函数可由行或圆块触发，其中包含搜索组的详细信息。

```
/*
   Suggestion functions take in a list of puck primary keys as well as
   the Gantt's start/end time and returns a mapping of puck primary keys
   to a mapping of row primary keys to an array of time slots.
*/


type ISuggestion = (
    scheduleObjectPrimaryKeys: string[],
    domainStart: Timestamp,
    domainEnd: Timestamp,
) => FunctionsMap<string, FunctionsMap<string, Array<ISuggestionSlot>>>

/* Suggestion types */

export interface IDomain {
    start: Long;
    end: Long;
}

/* rating is used to determine the highlight color in widget UI. Based on
   scale of -1 to 1. Closer to 1 and the highlight will be darker shade of
   green. Closer to -1 and the highlight will be red.
*/

export interface ISuggestionSlot {
    domain: IDomain;
    rating: Float;
}

export type IValidSlots = Array<ISuggestionSlot>;
export type ISlotMappings = FunctionsMap<string, IValidSlots>;
export type ISuggestionResult = FunctionsMap<string, ISlotMappings>;


/*
  In workflows where schedule objects have a set start/end time and may only change
  assigned resources (vertical slice highlighted), the ALL_ROWS_ID can be used
  as a shortcut.
*/

export const ALL_ROWS_ID = "__ALL_ROWS";


```
