<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/overview/
  原文标题: Documentation | Functions > Overview
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 函数

**函数**使开发人员能够编写可在实际业务场景中快速执行的逻辑，例如旨在支持决策流程的仪表板和应用程序。此类逻辑在服务器端的隔离环境中执行。

值得注意的是，函数提供了一流支持，可基于 Palantir 本体（Ontology）编写逻辑。其中包括读取各种对象类型的属性、遍历链接，以及灵活地进行本体编辑。

函数的常见用例包括：

* 返回对象集或变量值，以供 [Workshop](/docs/foundry/workshop/functions-use/) 使用。
* 使用 [Workshop 中由函数支持的列](/docs/foundry/workshop-widgets/object-table/#function-backed-columns)，在派生表列中显示经过转换的值。
* 对对象类型的值进行聚合，以 [Workshop 图表](/docs/foundry/workshop-widgets/xy-chart/#function-aggregations-function-backed-layers) 的形式显示。
* 通过 [函数支持的操作](/docs/foundry/action-types/function-actions-overview/) 实现一项针对本体的复杂编辑，以更新众多对象。
* 在后端运行逻辑，返回信息供前端的 [Slate](/docs/foundry/slate/overview/) 显示。
* 计算自定义指标或聚合结果，以在 [Quiver](/docs/foundry/quiver/overview/) 中显示。
* 通过 [外部函数](/docs/foundry/functions/webhooks/) 查询外部系统，以丰富本体中的对象。
* 以增量方式流式传输结果，为实时体验提供支持，尤其是在使用 [语言模型](/docs/foundry/functions/streaming-functions/) 时。
* 在 [Pipeline Builder](/docs/foundry/functions/python-functions-builder/) 中将 Python 函数用作边车容器。

函数支持的语言为 [TypeScript ↗](https://www.typescriptlang.org/docs/handbook/basic-types.html) 和 [Python ↗](https://www.python.org/)。

有关各语言的功能支持情况以及如何选择语言或语言版本，请参阅 [语言功能支持规范](/docs/foundry/functions/language-feature-support/)。

若要开始在 Foundry 中使用函数，建议参考以下教程：

* [TypeScript v1 函数入门](/docs/foundry/functions/typescript-v1-getting-started/)
* [TypeScript v2 函数入门](/docs/foundry/functions/typescript-v2-getting-started/)
* [Python 函数入门](/docs/foundry/functions/python-getting-started/)
* ["快速上手：你的第一个本体函数"课程 ↗](https://learn.palantir.com/speedrun-your-first-ontology-function)，位于 Palantir Learning 门户中
