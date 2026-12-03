<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/monitoring/
  原文标题: Documentation | Action types > Monitoring
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 操作监控

可以对 Foundry 中的操作进行监控，以跟踪性能和可靠性。本页介绍操作可用的监控功能。

## 可用的监控规则

Foundry 中的操作监控支持两种主要规则类型：

1. **操作持续时间 p95：** 当执行时间的第 95 百分位超过阈值时发出警报。
2. **窗口内的操作失败次数：** 当指定时间范围内的失败次数超过阈值时发出警报。

有关详细的配置选项和参数，请参阅我们的[监控规则参考文档。](/docs/foundry/monitoring-views/rules-reference/#action-rules)。

## 设置操作监控

如需为您的操作设置监控，请遵循创建监控视图和规则的标准流程：

1. 按照[监控视图概述文档](/docs/foundry/monitoring-views/overview/#create-a-new-monitoring-view)中的说明创建监控视图。
2. 按照[添加监控规则](/docs/foundry/monitoring-views/overview/#add-a-monitoring-rule)部分的说明，为操作或操作类型添加监控规则。
3. 配置适当的阈值和严重性级别。
4. 按照[警报订阅指南](/docs/foundry/monitoring-views/overview/#subscribe-to-alerts)设置警报通知。


### 动态范围

操作监控器支持将 **Workflow Lineage**、**Workshop** 和 **OSDK 应用**用作动态范围。选择其中一个范围后，操作监控器会自动跟踪该范围内资源使用的所有操作，并随着操作的添加或移除自动调整，无需进一步干预。


## 相关文档

* [监控规则参考](/docs/foundry/monitoring-views/rules-reference/#action-rules)
* [监控视图概述](/docs/foundry/monitoring-views/overview/)
* [操作指标](/docs/foundry/action-types/action-metrics/)
* [操作日志](/docs/foundry/action-types/action-log/)
