<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/monitoring/
  原文标题: Documentation | Function management > Function monitoring
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 函数监控

Foundry 中可以对函数进行监控，以跟踪其性能和可靠性。本页介绍函数可用的监控功能。

您还可以在本体管理器中查看实时的[函数指标](/docs/foundry/functions/function-metrics/)，其中包括每种函数类型的成功和失败计数以及 P95 执行时长。

## 可用的监控规则

Foundry 中的函数监控支持以下规则类型：

1. **函数执行时长 p95：** 当执行时长的第 95 百分位超过阈值时发出警报。
2. **窗口内的函数失败次数：** 当某个时间范围内的总失败次数超过阈值时发出警报。此规则会跟踪所有失败类型。
3. **窗口内面向用户的函数失败次数：** 当某个时间范围内面向用户的失败次数超过阈值时发出警报。此规则仅跟踪函数代码抛出的面向用户的错误。
4. **窗口内非面向用户的函数失败次数：** 当某个时间范围内非面向用户的失败次数超过阈值时发出警报。此规则不计入面向用户的错误，适用于监控基础设施故障和系统级故障。

有关每种规则类型的详细配置选项和参数，请参阅[监控规则参考文档](/docs/foundry/monitoring-views/rules-reference/#function-rules)。

## 设置函数监控

要为您的函数设置监控，请遵循创建监控视图和规则的标准流程：

1. 按照[监控视图概述文档](/docs/foundry/monitoring-views/overview/#create-a-new-monitoring-view)中的说明创建监控视图。
2. 按照[添加监控规则](/docs/foundry/monitoring-views/overview/#add-a-monitoring-rule)部分的说明为函数添加监控规则。
3. 配置适当的阈值和严重性级别。
4. 按照[警报订阅指南](/docs/foundry/monitoring-views/overview/#subscribe-to-alerts)设置警报通知。


### 动态作用域

函数监控器支持将 **Workflow Lineage**、**Workshop** 和 **OSDK application** 作为动态作用域。选择其中一种作用域后，监控器会自动跟踪该范围内资源使用的所有函数，并随函数的添加或移除自动调整，无需进一步干预。


## 相关文档

* [监控规则参考](/docs/foundry/monitoring-views/rules-reference/#function-rules)
* [监控视图概述](/docs/foundry/monitoring-views/overview/)
* 用于警报的[外部系统集成](/docs/foundry/monitoring-views/external-systems/)
