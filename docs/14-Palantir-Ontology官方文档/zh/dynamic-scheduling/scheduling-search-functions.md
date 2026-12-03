<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-search-functions/
  原文标题: Documentation | Dynamic Scheduling > Search Functions
  所属栏目: dynamic-scheduling
  抓取时间: 2026-12-02
-->
# 搜索函数

搜索函数让用户能够快速找到并评估解决其调度工作流中出现的具体且独特问题的可行方案。

每个搜索函数都由一个 TypeScript 函数提供支持。其灵活的接口允许构建者编写能够返回调度块、时间段或两者组合的函数。此外，搜索函数可以基于行，也可以基于调度块。

对于基于行的搜索函数，用户必须右键点击空白区域，并将行对象和时间作为函数输入传入。对于基于调度块的搜索函数，用户必须右键点击某个调度块，以传入对象和时间作为函数输入。

下图展示了返回调度块的搜索函数界面。


下图展示了返回时间段的搜索函数界面。


执行搜索函数后，调度甘特图中将创建一个新的搜索组，并以黄色突出显示结果。通过选择组标题右侧的插入符号（**^**），可以折叠和展开搜索组。此外，用户可以选择**结果概览**选项，打开一个面板查看搜索函数的输出，如下图所示。


## 函数接口

以下类型表示从行或调度块触发搜索函数时，编写该函数所需的信息，其中包括有关搜索组的详细信息。

```
type IPuckSearch = (puck: ObjectReference) => ISearchResult
type IRowSearch = (rowId: string, selectedTime: Timestamp) => ISearchResult


/*
   Search Functions can return time slots, pucks, or both. SLOT and PUCK
   are used as types in IHighlight.
*/

export enum HighlightType {
    SLOT = "SLOT",
    PUCK = "PUCK",
}


/*
   Used in IHighlight for functions that will return a set of timeslots.
*/

export interface IDomain {
    start: Long;
    end: Long;
}

/*
   Used to determine what is highlighted in the UI after search function is run
*/

export interface IHighlight {
    type: string;
    // needed for "SLOT"
    domain?: IDomain;
    containerId?: string;
    // needed for "PUCK"
    schedulableObjectPrimaryKey?: string;
    schedulableObjectTypeId?: string;
    // optional
    comment?: string;
}

/*
   Defines the title of newly created search group and the rows the
   function returns.
*/
export interface IRowGroup {
    title: string;
    containerIds: string[];
    highlights: IHighlight[];
}

/*
   Overall return type of function.
*/

export interface ISearchResult {
    rowGroup?: IRowGroup;
    sourcePuckIds?: string[];
    error?: string;
}
```
