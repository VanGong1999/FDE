<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/side-effects-overview/
  原文标题: Documentation | Side effects > Overview
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 副作用

操作类型旨在支持组织内决策流程的各个环节。当本体充当某项决策流程的记录系统时，使用[规则](/docs/foundry/action-types/rules/)定义对象修改，可让你以极高的灵活性表达业务流程。为了支持组织流程的各个环节，操作类型还提供以下附加功能：

* 对于实时流程，你可能需要*通知*用户系统中正在发生的变化，以便其采取相应操作。
* 如果组织使用 Foundry 以外的系统作为权威数据源，你可能需要与其他系统*集成*以支持现有业务流程。这种模式有时称为“决策编排”。

操作类型中的**副作用** enables 你将数据发送到 Foundry 之外，以与现有的组织流程集成。副作用主要分为两种类型：

* [通知](/docs/foundry/action-types/notifications/)]让你能够灵活配置操作应用时如何通知用户，包括向平台上的用户发送电子邮件。
* [Webhook](/docs/foundry/action-types/webhooks/)]让你能够以高度灵活的方式连接 Foundry 以外的系统，包括向 REST API 或 ERP 系统发送请求。这样既可以向组织中的其他源系统写入数据，也可以通过与消息系统集成，以更灵活的方式向用户发送通知。

你可以通过上述链接进一步了解通知和 Webhook，或参阅以下指南快速入门：

* [设置通知](/docs/foundry/action-types/set-up-notification/)]
* [设置 Webhook](/docs/foundry/action-types/set-up-webhook/)]
