<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-monitors/create_new_object_monitor/
  原文标题: Documentation | Object Monitors [Sunset] > Create a new object monitor
  所属栏目: object-monitors
  抓取时间: 2026-12-02
-->
# 创建新的对象监控

:::callout{theme="warning" title="停止支持"}
对象监控已被 [Automate](/docs/foundry/automate/overview/) 取代。Automate 是一款完全向后兼容的产品，为平台中的所有业务自动化提供统一入口。
:::

在创建对象监控之前，需要先将数据集成到 Foundry 本体（Ontology）中。如果尚未集成数据，请了解如何先[创建本体](/docs/foundry/ontology/overview/)。

## 从对象浏览器创建

保存探索后，可以在对象浏览器中点击屏幕右上角的 **Monitor** 来创建监控。可以通过在探索视图中点击 **Save**，然后选择 Project 或文件夹目标位置来保存探索。


### 创建对象监控

保存探索后，点击 **Monitor** 打开一个视图，其中显示所有将此探索用作输入的对象监控。在新创建的探索中，此列表为空。


点击 **Add new Monitor**，打开新监控的简化设置视图。


添加监控名称、可选描述和监控[条件](/docs/foundry/object-monitors/condition/)。


:::callout{theme="neutral"}
无法在此视图中配置包含嵌套子条件的高级条件。必须改为在对象监控应用中创建和修改这些条件。
:::

你还可以选择将默认保存位置从 **Private** 更改为公共 Project。如果计划添加更多订阅者，建议将保存的探索和监控存储在共享 Project 中。


输入所需信息并点击保存后，将返回该探索的监控列表。此时，列表中将包含新建的监控。


### 保存后

监控保存后，可以使用更多选项。

有关监控的元数据（包括保存位置、创建时间和最后更新时间）会显示在 **Details** 选项卡中。该选项卡还会显示[到期日期](/docs/foundry/object-monitors/monitor/#expiration)，并允许将有效期延长至未来三个月。


可以在 **Subscribers** 选项卡中添加或移除订阅者，也可以为每位订阅者启用或禁用通知。


可以在 **Actions** 选项卡中选择配置操作。

详细了解如何使用对象监控[配置操作](/docs/foundry/object-monitors/actions/)。


快捷操作下拉菜单提供禁用或静默监控的选项，以及通过将监控移至回收站来删除监控的选项。


## 从对象监控应用程序创建

对象监控应用程序会概览给定用户在所有项目中可用的全部监控器。请按照以下步骤，在应用程序界面中创建新的监控器。


1. 点击右上角的 **添加监控器**，创建新的监控器。


2. 为新监控器选择保存位置。对于有多个订阅者的监控器，我们建议将其存储在共享项目中。


3. 提供完整的条件配置。选择使用[事件](/docs/foundry/object-monitors/condition/#event)条件还是[阈值](/docs/foundry/object-monitors/condition/#threshold)条件，配置选项会有所不同。监控器的[输入](/docs/foundry/object-monitors/input/)必须使用在对象浏览器中创建的现有已保存探索。如果所需的输入探索不存在，请在对象浏览器中[创建](/docs/foundry/object-explorer/save-explorations/)，然后返回此步骤。



可以在 **订阅者** 选项卡中添加其他订阅者。


4. 点击 **保存**，存储并启用新的监控器。
