<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/scenarios-overview/
  原文标题: Documentation | Scenarios > Overview
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 场景

场景允许您与建模后的系统环境进行交互，从而提出“如果不……”之类的问题，以模拟不同的运行条件。要进一步了解 Palantir 将模型与组织成果相连接的高层方法，请参阅[本体（Ontology）中的模型](/docs/foundry/ontology/models/)。

场景基于系统图谱进行配置，可对[操作](/docs/foundry/action-types/overview/)和建模输入进行评估，从而比较潜在的运行条件。对于新的模型集成，请使用[场景中基于函数的操作](/docs/foundry/vertex/scenarios-getting-started/#add-actions)。

:::callout{theme="warning" title="停用"}
Vertex 中旧版模型选择、配置、运行和串联工作流已进入[停用](/docs/foundry/platform-overview/development-life-cycle/)开发阶段。目前仍提供完整支持。此状态仅适用于这些旧版模型工作流，不适用于 Palantir 本体（Ontology）场景或基于函数的操作。请按照[入门指南](/docs/foundry/vertex/scenarios-getting-started/#add-actions)操作，或参阅[配置串联模型](/docs/foundry/vertex/chained-models/)了解旧版工作流。
:::

## Foundry 中的业务逻辑与模型

为了模拟运行条件，您首先需要定义这些条件、它们之间的本体关系以及预期行为。您可以通过创建[基于模型的函数](/docs/foundry/functions/functions-on-models/)来定义，并在 Foundry 中编写、评估和部署基于模型的业务逻辑。

可以将模型视为作业：接收一组预先定义的输入，并返回一组计算输出。模型版本会指定输入和输出参数，并且可与系统图谱中看到的本体对象一同配置。这使您能够让建模概念与数字孪生紧密契合，从而实现动态的系统交互。[进一步了解 Foundry 中的机器学习与建模。](/docs/foundry/model-integration/overview/)

[发布为操作](/docs/foundry/action-types/function-actions-getting-started/)后，基于模型的函数将可用于 Vertex 中的配置。您可以在 Vertex 中以交互方式运行场景，以了解潜在运行条件所产生的影响。

要迁移旧版集成，请[为模型配置函数](/docs/foundry/model-integration/functions-on-models/)，将其导入[基于函数的操作](/docs/foundry/action-types/function-actions-getting-started/)，然后将该操作添加到场景中。

Foundry 中的函数使代码编写者能够创建可快速在运营环境中执行的逻辑，例如仪表板和旨在支持决策流程的应用。发布后，函数还可用于 Vertex，以支持动态模拟案例研究。[进一步了解函数。](/docs/foundry/functions/overview/)

## 场景中的时间序列

为了了解系统随时间发生的变化并与之交互，您必须将测量值塑造成时间序列，以便将其配置为模型输入；模型将生成计算后的时间序列输出，供比较使用。这样，您便可以监控当前状态、查看历史趋势，并通过模拟方式覆盖建模条件来预测未来变化。

有关时间序列设置的更多信息，请参阅[时间序列文档](/docs/foundry/time-series/time-series-overview/)。如需进一步协助，请联系您的 Palantir 代表。
