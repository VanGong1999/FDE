<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-edits/overview/
  原文标题: Documentation | Object edits and materializations > Overview
  所属栏目: object-edits
  抓取时间: 2026-12-02
-->
# 对象编辑与物化

Palantir 本体（Ontology）通过将来自各种数据源的数据与用户对对象进行编辑所产生的数据相结合，为业务运营工作流提供支持、帮助生成洞察，并持续维护您所关注信息的最新视图。在本体中，用户可以通过应用 [操作](/docs/foundry/action-types/overview/)来编辑属性值、添加和移除链接，以及创建和删除对象。

Foundry 中的操作是基于用户定义的逻辑、用于更改一个或多个对象属性的单次事务。操作让您能够围绕整体目标来使用和管理数据，而不必逐一追踪特定的属性编辑。操作可以从 Foundry 应用程序（例如 [Workshop（低代码应用构建器）](/docs/foundry/workshop/actions-use/) 和 [对象视图](/docs/foundry/object-views/overview/)）触发，也可以通过 [Foundry API](/docs/foundry/action-types/use-actions/)从外部应用程序触发。有关如何配置和应用操作的更多信息，请参阅 [操作文档](/docs/foundry/action-types/overview/)。

本节中的其他页面将介绍为支持操作而对对象类型和链接类型进行的必要配置，以及支持用户在本体中进行编辑的底层机制。

:::callout{theme="warning"}
目前尚不支持在[使用 Foundry 流式数据源的对象类型](/docs/foundry/object-permissioning/managing-object-security/#object-input-data-sources)上执行操作
:::
