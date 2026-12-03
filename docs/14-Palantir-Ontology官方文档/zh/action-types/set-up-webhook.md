<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/set-up-webhook/
  原文标题: Documentation | Side effects > Set up a webhook
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 设置 Webhook

## 前置条件

1. 完成[入门](/docs/foundry/action-types/getting-started/)教程]，了解如何设置基本操作。
2. 设置 [Webhook](/docs/foundry/data-connection/webhooks-setup/)]，以创建与外部系统的连接。创建 Webhook 前，你可能需要与拥有源系统连接权限的系统管理员协作。

## 步骤

在下面的示例中，假设我们有一个名为 **Modify ticket priority** 的 Webhook，它接受 `priority` 字符串值并将其发送到外部系统。

进入你的操作，选择 **逻辑** 选项卡，选择 **添加新规则**，然后选择 **Webhook**。


默认情况下，新添加的 Webhook 配置为**副作用**；这会使该 Webhook 在 Foundry 中对象编辑完成*之后*运行。或者，选择 **回写**，让该 Webhook 在对象编辑*之前*运行。


在下方的菜单中，选择要执行的 Webhook。在本示例中，我们选择 **Modify ticket priority** Webhook。如果需要，你还可以选择该 Webhook 的其他版本。


接下来，根据操作参数配置 Webhook 输入参数。默认情况下，除非已存在同名操作参数，否则会为每个 Webhook 输入生成一个新的操作参数；如果已存在同名操作参数，则会自动配置该现有参数。在本示例中，我们将名为 `priority` 的 Webhook 输入映射到名为 `Ticket Priority` 的现有操作参数。


选择 **添加 Webhook**，即可完成向操作中添加 Webhook 规则。添加 Webhook 后，规则部分会显示回写将在对象被修改之前执行。


你可以删除添加 Webhook 时自动生成、但目前未使用的所有参数。


选择右上角的 **保存**，以保存对操作的更改。现在，每当应用该操作时，都会先向外部系统发出请求，然后才能将更改应用到 Foundry 中的对象。

## 后续步骤

本教程演示了如何为操作添加 Webhook。要了解更多内容，请查看以下资源：

* 查看 [Webhook](/docs/foundry/action-types/webhooks/)部分]，了解操作中 Webhook 的所有可用选项。
* 了解如何使用 [函数](/docs/foundry/action-types/webhooks/#input-parameters) 配置 Webhook 输入参数。
* 了解更多有关数据连接中 [Webhook 概念](/docs/foundry/data-connection/webhooks-overview/) 的信息。
