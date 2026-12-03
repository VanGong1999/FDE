<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/marketplace-action-types/
  原文标题: Documentation | Action types > Add action types to a Marketplace product
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 将操作类型添加到 Marketplace 产品

使用 [Foundry DevOps](/docs/foundry/devops/overview/) 将您的操作类型纳入 [Marketplace 产品](/docs/foundry/devops/core-concepts/#product)]，供其他用户安装和复用。[了解如何创建您的第一个产品。](/docs/foundry/foundry-devops/create-products/)

## 支持的功能

大多数操作类型功能均受支持，但引用了[包含不受支持功能的对象类型](/docs/foundry/object-link-types/marketplace-ontology-types/#unsupported-features)]的操作除外。在为操作类型准备打包时，请确保操作类型的 [**安全与提交标准**](/docs/foundry/action-types/getting-started/#add-submission-criteria)] 不引用用户；请将所有用户引用改为引用组。

## 将操作类型添加到产品

要将操作类型添加到产品，请先[创建产品](/docs/foundry/foundry-devops/create-products/)]，然后按如下方式选择 **操作类型** 内容类型。


随后，系统会提示您选择一个操作类型。


虽然您可以直接选择操作类型，但我们建议先添加 [Workshop（低代码应用构建器）应用程序](/docs/foundry/workshop/marketplace-workshop/)] 等内容，然后通过依赖关系面板选择相关操作，如下所示。
