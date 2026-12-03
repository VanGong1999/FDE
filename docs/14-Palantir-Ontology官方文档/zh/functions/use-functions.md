<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/use-functions/
  原文标题: Documentation | Function consumption > Use functions in the platform
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 在平台中使用函数

本节介绍在整个 Foundry 平台中使用函数的各种方式。此列表会保持基本同步，但可能仍有一些使用函数的方式未在此处收录。

## Workshop

[Workshop（低代码应用构建器）](/docs/foundry/workshop/overview/)支持通过多种方式与函数集成，从而可以在基于 Workshop 构建的各模块中使用自定义逻辑。

### 变量

大多数 Workshop [变量](/docs/foundry/workshop/concepts-variables/)都可以由函数支持，让应用构建者能够使用函数计算值，并在整个 Workshop 中使用这些值。默认情况下，当变量所依赖的另一个变量发生更新时，该变量的值会重新计算。这样便可根据用户反馈灵活地重新计算值——例如，当用户编辑输入组件时，依赖它的、由函数支持的 Object Set 变量会自动重新计算。

:::callout{theme="neutral"}
由函数支持的变量会缓存相同输入所对应的结果，而不是重新计算这些结果。请配置变量的[重新计算行为](/docs/foundry/workshop/concepts-variables/#recompute-variable-value)，或使用[设置变量值](/docs/foundry/workshop/concepts-events/#set-variable-value) 事件显式触发重新计算。
:::

有关如何使用函数为 Workshop 变量提供支持，请参阅[如何使用函数为 Workshop 变量提供支持的教程](/docs/foundry/workshop/functions-use/#function-backed-variables-in-workshop)。

下面是 Workshop 变量类型及其在 TypeScript 中的对应类型映射。每种给定类型的 Workshop 变量都可以由一个函数支持，该函数返回所列有效类型之一。[详细了解可用的函数类型。](/docs/foundry/functions/types-reference/)

* Boolean: `boolean`
* String: `string`
* Numeric: `Integer`、`Long`、`Float`、`Double`
* Date: `LocalDate`
* Timestamp: `Timestamp`
* Array: `BaseType[]` 或 `Set<BaseType>`
* Object Set: `ObjectSet<ObjectType>`（推荐）、`ObjectType[]` 或 `Set<ObjectType>`

### 对象表：派生属性

Workshop 的 **对象表**组件可配置为计算由函数支持的列。此类列可以根据用户输入进行更新，并会在最终用户滚动浏览表格时即时重新计算。可参阅[有关使用此功能的完整教程](/docs/foundry/workshop-widgets/object-table/#function-backed-columns)。

由函数支持的列可以返回媒体引用。当函数返回带有 `mimeType` 和 `reference` 属性的 `mediaReference` 类型时，对象表会将结果自动呈现为媒体，而不是原始数据。这样便可以在表列中根据自定义函数逻辑提供动态媒体。

### 图表：派生聚合

Workshop 的 **Chart: XY** 组件支持使用由函数支持的聚合，按需派生聚合值。如果希望聚合数据基于用户选择生成，这会非常有用。要在图表组件中使用函数，只需点击以配置图表图层，然后选择*函数聚合*。


可参阅 [Aggregation API](/docs/foundry/functions/types-reference/#aggregation-types) 的参考文档。对于更高级的用例，你可能需要阅读有关如何在 [TSv1](/docs/foundry/functions/create-custom-aggregation/) 或 [Python](/docs/foundry/functions/python-functions-create-custom-aggregation/) 中计算自定义聚合的文档。

## 操作

[操作类型](/docs/foundry/action-types/overview/)使应用能够以灵活、安全的方式更改 Palantir 本体（Ontology）中的对象，发出外部通知并触发副作用。在操作中，函数提供完全的灵活性，让代码编写者能够定义对象的更新方式或副作用的配置方式。

### 由函数支持的操作

由函数支持的操作使用 [Ontology edits](/docs/foundry/functions/edits-overview/) API 定义对象的更新逻辑。这样，您就可以用代码表达复杂的编辑操作——例如，更新与某个起始对象链接的所有对象。[了解如何端到端使用由函数支持的操作的教程。](/docs/foundry/action-types/function-actions-getting-started/)

### 副作用：通知

可以将操作配置为向指定用户发送通知。您可以使用函数计算哪些用户应接收通知，以及通知本身的内容。这带来了极大的灵活性，例如加载存储在对象中的收件人用户 ID，或根据对象数据呈现电子邮件内容。要了解更多信息，请参阅 [有关通知的完整文档](/docs/foundry/action-types/notifications/) 和 [有关如何使用函数配置通知的指南](/docs/foundry/functions/configure-notifications/)。

### 副作用：Webhook

操作也可以配置为在执行时触发 Webhook。Webhook 支持将 Foundry 与其他系统集成，使用户执行的操作能够回写至 Foundry 之外的 API。您可以使用函数计算应传递给所执行 Webhook 的参数，从而支持诸如根据对象数据填充 Webhook 参数的工作流。[查看有关 Webhook 的完整文档。](/docs/foundry/action-types/webhooks/)

## Slate

[Slate](/docs/foundry/slate/overview/) 原生支持在 **Platform** 选项卡中查找和使用函数。编辑 Slate 文档时，打开 Platform 选项卡，在左下角添加一个 **Foundry Function**。现在，您可以搜索函数、配置参数，并在 Slate 文档中使用结果。


出于历史原因，Slate 产品对“函数”有自己的概念；这些函数是位于每个 Slate 文档中的 JavaScript 逻辑片段。这就是为什么函数产品称为“Foundry 函数”，并位于 **Platform** 选项卡下。Slate 的函数功能支持在文档中快速、轻松地操作数据，但不具备对对象的原生支持。

您可以将 Slate 函数与 Foundry 函数结合使用——例如，您可以从 Foundry 函数返回数据，并在 Slate 函数中处理这些数据；也可以使用 Slate 函数计算应传入 Foundry 函数的参数。

## Quiver

[Quiver 中的对象集绘图](/docs/foundry/quiver/objects-chart-drilldown/#code-function-categorical-plot)与 Workshop（低代码应用构建器）的 Chart: XY 小组件使用相同的底层组件。因此，您也可以在 Quiver 分析中使用由函数支持的聚合。

**Code function object set** 和 **Code function categorical plot** 卡片支持带有对象参数的函数。您可以引用另一张卡片，或在卡片编辑器中选择对象，以设置参数值。

您还可以从 Quiver 搜索对话框中添加代码函数。**Code functions** 类别支持对象集、分类图、值和时间序列输出。

## Automate

[Automate](/docs/foundry/automate/overview/) 允许您创建由函数支持的自动化，在满足指定条件时自动执行函数。

配置函数效果时，您可以选择一个函数并指定其版本。对于稳定版本（1.0.0 及更高版本），您可以启用自动升级到兼容版本。Automate 中的函数异步执行，最长可运行 4 小时。

将本体编辑返回类型的函数用作 Automate 中的效果时，不会应用这些编辑。要了解更多信息，请参阅[函数效果文档](/docs/foundry/automate/effect-function/)。
