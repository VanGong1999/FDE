<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/allow-editing/
  原文标题: Documentation | Object and link types > Allow users to edit objects and links
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 允许用户编辑对象和链接

## 从 Foundry 对象应用程序编辑数据

您可以在用户应用程序（如 Workshop（低代码应用构建器）和对象视图）中允许用户编辑属性值、添加和移除链接，以及创建和删除对象。您还可以根据用户所做的编辑配置副作用（如通知）。

配置此功能的标准方式是在本体管理器中创建并配置操作类型。[详细了解如何设置操作类型。](/docs/foundry/action-types/overview/)

如果您希望通过操作填充对象类型上的每个属性，可以[创建不依托数据源的对象类型](/docs/foundry/object-link-types/create-object-type/#create-an-object-type-without-a-backing-datasource)。如果希望通过操作填充某个属性，同时该对象类型仍由数据源提供支持，请创建[仅可编辑属性](/docs/foundry/object-link-types/edit-only-properties/)。

后续文档将介绍在用户能够执行操作之前，需要对对象类型和链接类型进行哪些配置。

## 从外部应用程序编辑数据

[Objects API](/docs/foundry/api/ontology-resources/actions/apply-action/)提供相应的端点，供外部客户端写入和更新对象、属性及链接，并全面执行权限控制。

## 设置先决条件

为了让用户能够执行操作类型配置中定义的操作，必须创建回写数据集。回写数据集在构建时会读取用户所做的编辑，并反映任意给定对象的最新状态。

:::callout{theme="neutral"}
编辑内容会写入回写数据集，而不是对象类型或链接类型所基于的数据集。这样可以确保用户在分析中同时访问原始数据和编辑后的数据。
:::

设置回写数据集的步骤如下：

1. 进入要启用编辑功能的对象类型或链接类型的**数据源**页面。
2. 在页面的**回写数据集**部分选择**生成**，以创建新的回写数据集。此时会打开一个对话框，要求您选择用于放置数据集的项目。请选择一个位置。
3. 确保希望能够编辑对象类型或链接类型的用户拥有回写数据集的编辑权限。
4. 确保希望能够查看对象类型或链接类型变更的用户拥有回写数据集的查看权限。
   * 查看对象和链接的能力由对象类型和链接类型所基于的数据源控制。
   * 查看对象和链接编辑内容的能力由回写数据集上的权限控制。
   * 如果用户只能访问前者，则只能看到未应用编辑内容的对象。如果用户可以访问后者，则可以同时看到编辑内容和对象当前的状态。
