<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-monitors/activity/
  原文标题: Documentation | Core concepts > Activity
  所属栏目: object-monitors
  抓取时间: 2026-12-02
-->
# 活动

:::callout{theme="warning" title="停用"}
对象监控已被 [Automate](/docs/foundry/automate/overview/) 取代。Automate 是一款完全向后兼容的产品，为平台中的所有业务自动化提供统一入口。
:::

当某些元数据属性发生更改或更新时，系统会根据相关条件记录对象监控活动。

用户订阅的所有监控器的活动时间线会显示在对象监控应用程序的**概览**页面。


单个监控器的活动时间线会显示在该监控器概览面板的**历史记录**选项卡下。


## 活动事件类型

### `Monitor triggered`

当阈值条件的状态从 `false` 变为 `true`，以及为事件条件检测到事件时，会记录 `Monitor triggered`。

### `Monitor recovered`

当阈值条件的状态从 `true` 变为 `false` 时，会记录 `Monitor recovered`。事件条件不会产生 `monitor recovered` 活动。

### `Condition edited`

当任何用户更新监控条件时，会记录 `Condition edited`。

### `Subscribed`

当您订阅监控器时，会记录 `Subscribed`。未订阅期间的活动中不会记录或显示。

### `Unsubscribed`

当您取消订阅监控器时，会记录 `Unsubscribed`。未订阅期间的活动中不会记录或显示。

### `Evaluation failed`

当监控器因任何原因评估失败时，会记录 `Evaluation failed`。可在该监控器的活动**历史记录**视图中查看失败详情。在监控条件评估成功但通知或操作失败的情况下，也可能显示 `Evaluation failed`。

### `Muted`

当任何用户将监控器设为静音时，会记录 `Muted`。静音适用于所有订阅者。静音的监控器仍会进行评估，但不会触发任何副作用（例如通知或操作）。

### `Unmuted`

当监控器取消静音时，会记录 `Unmuted`。静音适用于所有订阅者，监控器会在静音时段到期后自动取消静音。

### `Disabled`

当任何用户禁用监控器，或监控器因活动过多而被自动禁用时，会记录 `Disabled`。禁用适用于所有订阅者。被禁用的监控器不会进行评估。

### `Enabled`

当监控器取消禁用时，会记录 `Enabled`。启用适用于所有订阅者，监控器会在禁用时段到期后重新启用。
