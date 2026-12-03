<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/
  原文标题: Documentation | Functions > Overview
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 函数

**函数**使代码开发者能够编写逻辑，以便在运营场景（如旨在支持决策流程的仪表板和应用程序）中快速执行。此逻辑在服务器端的隔离环境中执行。

尤其值得注意的是，函数对基于 Palantir 本体（Ontology）编写逻辑提供了一流支持。具体支持读取各种对象类型的属性、遍历链接，以及灵活地对本体进行编辑。

函数的常见用例包括：

* 返回对象集或变量值，以在 [Workshop（低代码应用构建器）](/docs/foundry/workshop/functions-use/) 中使用。
* 使用 [Workshop 中由函数支持的列](/docs/foundry/workshop-widgets/object-table/#function-backed-columns)，在派生表列中显示转换后的值。
* 聚合对象类型的值，以显示为 [Workshop 图表](/docs/foundry/workshop-widgets/xy-chart/#function-aggregations-function-backed-layers)。
* 通过 [由函数支持的操作](/docs/foundry/action-types/function-actions-overview/)，对本体执行复杂编辑，从而更新许多对象。
* 在后端运行逻辑，以返回供前端 [Slate](/docs/foundry/slate/overview/) 显示的信息。
* 计算自定义指标或聚合结果，以在 [Quiver](/docs/foundry/quiver/overview/) 中显示。
* 通过 [外部函数](/docs/foundry/functions/webhooks/) 查询外部系统，以丰富本体中的对象。
* 以增量方式流式传输结果，以支持实时体验，尤其是在使用 [语言模型](/docs/foundry/functions/streaming-functions/) 时。
* 在 [Pipeline Builder](/docs/foundry/functions/python-functions-builder/) 中将 Python 函数用作边车容器。

函数支持的编程语言是 [TypeScript ↗](https://www.typescriptlang.org/docs/handbook/basic-types.html) 和 [Python ↗](https://www.python.org/)。

有关各语言的功能支持情况以及如何选择语言或语言版本，请参阅 [语言功能支持规范](/docs/foundry/functions/language-feature-support/)。

若要在 Foundry 中开始使用函数，我们建议参考以下教程：

* [TypeScript v1 函数入门](/docs/foundry/functions/typescript-v1-getting-started/)
* [TypeScript v2 函数入门](/docs/foundry/functions/typescript-v2-getting-started/)
* [Python 函数入门](/docs/foundry/functions/python-getting-started/)
* Palantir Learning 门户上的 [“速通：你的第一个本体函数”课程 ↗](https://learn.palantir.com/speedrun-your-first-ontology-function)
