<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-monitors/
  原文标题: Documentation | Object Monitors [Sunset] > Overview
  所属栏目: object-monitors
  抓取时间: 2026-12-02
-->
# 对象监控 \[淘汰]

:::callout{theme="warning" title="淘汰"}
对象监控已进入[淘汰](/docs/foundry/platform-overview/development-life-cycle/)阶段，未来将被弃用。目前仍提供完整支持。建议您将工作流迁移至 [Automate](/docs/foundry/automate/overview/)。Automate 是一款完全向后兼容的产品，为平台中的所有业务自动化提供统一入口。
:::

**对象监控**应用允许最终用户和应用构建人员查看 Foundry 本体中的数据何时发生变化。当发生变化时，对象监控可以在满足指定条件后自动发送通知或提交操作。对象监控在您的数据之上运行，旨在帮助用户跟踪单个搜索和对象。对象监控还为应用构建人员提供了一种工具，使他们在 Foundry 中构建的应用能够包含监控和告警功能。

对象监控用于监控数据的内容。如果您需要监控数据连接和管道构建的健康状况，请参阅[健康检查](/docs/foundry/health-checks/overview/)文档。

对象监控是 Foundry 对象层的一项功能，可用于多种工作流，包括：

* **关注搜索：** 用户可以配置对象监控，在已保存的对象探索产生新结果时发送通知，或在搜索的所有结果满足某个聚合条件时发送通知。
* **自动通知：** 工作流构建人员和自助式数据消费者可以配置对象监控，以便在数据发生变化时发送通知。通知可以通过以下方式发送：
  * Foundry 通知中心中的平台内弹出通知
  * 电子邮件
  * 短信（通过 [webhooks](/docs/foundry/data-connection/webhooks-overview/)发送至第三方服务，例如 [Twilio ↗](https://www.twilio.com/)）
  * 即时消息（通过 webhooks 发送至第三方服务，例如 [Slack ↗](https://slack.com/) 或 [Microsoft Teams ↗](https://www.microsoft.com/microsoft-teams/group-chat-software)）
  * 定制或专有消息系统
* **工作流自动化：** 对象监控可用于对满足特定条件的对象数据自动执行操作。可使用对象监控自动化的任务包括：
  * 检查数据异常，并将这些对象自动传入带有修复逻辑的操作。
  * 关注建议或潜在操作，并在预先配置的事件和时间条件得到满足时自动应用这些操作。此类操作可能包括通过 webhooks 调用外部系统的 API，直接在外部系统中应用更改。

## 访问对象监控

要访问对象监控应用，请点击浏览器左侧 Foundry 导航边栏中的名称或图标。**概览**页面将显示最近的对象监控活动列表，以及对象监控总数、已订阅或已静音的监控数量，以及存在错误或即将到期的监控数量。

**监控**页面会显示您可访问的全部监控列表。您可以按活动状态、通知和操作设置、创建者、到期日期、监控类型或条件状态筛选此列表。点击某个监控可打开监控概览面板，查看历史活动、订阅者和其他详细信息。

通过[创建新的对象监控](/docs/foundry/object-monitors/create_new_object_monitor/)进一步了解对象监控。
