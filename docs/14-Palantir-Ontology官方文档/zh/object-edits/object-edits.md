<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-edits/
  原文标题: Documentation | Object edits and materializations > Overview
  所属栏目: object-edits
  抓取时间: 2026-12-02
-->
# 对象编辑与物化

Palantir Foundry 本体（Ontology）将各种数据源中的数据与用户对对象进行编辑所产生的数据相结合，从而为运营工作流提供支持、帮助生成洞察，并持续维护与您关注内容相关的最新视图。在 Foundry 本体中，用户可以应用[操作](/docs/foundry/action-types/overview/)来编辑属性值、添加和移除链接，以及创建和删除对象。

Foundry 中的操作是一种单次事务，它根据用户定义的逻辑更改一个或多个对象的属性。操作让您从整体目标出发来使用和管理数据，而不必专注于具体的属性编辑。操作可以从 Foundry 应用程序（如 [Workshop（低代码应用构建器）](/docs/foundry/workshop/actions-use/)和 [Object Views](/docs/foundry/object-views/overview/)）触发，也可以通过 [Foundry API](/docs/foundry/action-types/use-actions/)从外部应用程序触发。有关如何配置和应用操作的更多信息，请参阅[操作文档](/docs/foundry/action-types/overview/)。

本节中的其他页面将介绍为启用操作而对对象类型和链接类型进行的必要配置，以及支持用户在本体中进行编辑的底层机制。

:::callout{theme="warning"}
目前尚不支持对使用 Foundry 流式数据源的对象类型应用操作](/docs/foundry/object-permissioning/managing-object-security/#object-input-data-sources)
:::
