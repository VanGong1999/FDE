<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/marketplace/
  原文标题: Documentation | Foundry Rules > Add Foundry Rules to a Marketplace product
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 将 Foundry 规则添加到 Marketplace 产品

使用 [Foundry DevOps](/docs/foundry/devops/overview/)，将你的 Foundry 规则工作流纳入 [Marketplace 产品](/docs/foundry/devops/core-concepts/#product)，并让其他用户能够安装和复用。[了解如何创建首个产品](/docs/foundry/foundry-devops/create-products/)。

## 支持的功能

支持 Foundry 规则的所有功能，但用户创作的规则本身除外。由于[无法将对象打包到 Marketplace](/docs/foundry/object-link-types/marketplace-ontology-types/#unsupported-features)]，因此产品中不会包含 `Rule` 和 `Proposal` 对象及其包含的规则逻辑。

## 将 Foundry 规则工作流添加到产品

要将 Foundry 规则工作流添加到产品，请先[创建产品](/docs/foundry/foundry-devops/create-products/)，然后选择 **Workshop Application** 内容类型，再选择你的 [Foundry 规则创作应用](/docs/foundry/foundry-rules/author-and-run-a-rule/)]，操作如下。


添加 Workshop 应用后，转到产品输入项中的 **Foundry 规则工作流** 部分，并纳入你的工作流。


工作流纳入后，额外的对象类型和操作类型将作为输入项添加到产品中。通常应将 `Rule` 和 `Proposal` 对象类型以及所有生成的操作类型都添加到产品中。


:::callout{theme="warning"}
将产品的安装模式设置为 `Production` 时，务必在本体管理器应用的 `Datasources` 选项卡中，为 `Rule` 和 `Proposal` 对象类型启用 `Only allow edits via actions`。如果不执行此步骤，用户在尝试创建提案时会遇到 `Actions:PermissionDenied` 错误。
:::
