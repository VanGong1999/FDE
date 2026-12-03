<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-drag-to-create/
  原文标题: Documentation | Schedule layer-level interactions > Drag to create
  所属栏目: dynamic-scheduling
  抓取时间: 2026-12-02
-->
# 拖动创建

使用拖动创建功能，让最终用户能够按需创建新的日程对象。借助拖动创建，您可以在特定行上初始化新的日程对象，并根据从拖动起点到拖动终点的开始和结束时间戳对其进行初始化。

本页介绍 [Scheduling Gantt Chart 组件](/docs/foundry/dynamic-scheduling/scheduling-gantt-chart-widget/)] 的拖动创建功能。有关为 Calendar 组件设置拖动创建功能，请参阅 [拖动创建](/docs/foundry/dynamic-scheduling/scheduling-calendar-widget/#drag-to-create)]。

要配置拖动创建，您必须提供一个 `Create Action Type`。拖放 puck 时，组件将调用此操作。

在以下示例中，我们将把日程图层称为 `Object type A`。

## 配置拖动创建行为

1. 在本体管理器中，转到 `Object type A` 并创建一个 `Create Action Type`。此操作类型应具有以下参数：
   * 新对象的主键
   * `Start Timestamp` 属性
   * `End Timestamp` 属性
   * `foreign key` 属性
   * 根据需要，添加您希望在创建对象时填写的属性。
   * 最终，操作类型应配置为：输入 `Start Timestamp`、`End Timestamp` 和 `foreign key` 后，将创建一个 `object type A` 类型的对象，并使用这些值填充该对象。
2. 现在，在 Workshop 中，转到 **输入数据（Pucks） > \[您的日程图层] > 交互 > 拖动光标以创建操作**。
3. 在 **拖动创建操作** 下，选择您配置的操作类型。
4. 在刚刚输入的操作类型下，选择 **选择要配置的参数**，然后选择 start timestamp、end timestamp 和 foreign key 参数。现在，您应该会在配置中看到列出的这三个参数。接下来，我们将选择 Scheduling Gantt 变量来预填这些参数值。
   * 对于 **Start Timestamp** 参数，在 **本地默认值** 下，从弹出窗口中选择 **SELECTED START TIMESTAMP**，以确保执行拖动创建时，组件会自动传入拖动起点的时间戳。
   * 对于 **End Timestamp** 参数，在 **本地默认值** 下，从弹出窗口中选择 **SELECTED END TIMESTAMP**，以确保执行拖动创建时，组件会自动传入拖动终点的时间戳。
   * 对于 **foreign key** 参数，在 **本地默认值** 下，从弹出窗口中选择 **RESOURCE ID**，以确保执行拖动创建时，组件会自动传入您触发拖动创建操作所在行（资源）。

## 使用

设置完成后，在指定行上，从开始时间到结束时间 `Shift + Drag`。这将弹出您的拖动创建操作表单。提交后，将为指定行创建一个新的日程对象，并采用“拖动起点”和“拖动终点”操作中的开始和结束时间戳。
