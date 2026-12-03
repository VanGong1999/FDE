<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/chained-models/
  原文标题: Documentation | Scenarios > Configure chained models [Sunset]
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 配置链式模型 \[Sunset]

:::callout{theme="warning" title="停用"}
Vertex 中的模型链接功能目前处于[停用](/docs/foundry/platform-overview/development-life-cycle/)]开发阶段，未来将被弃用。完整支持仍然可用。若要继续在 Vertex 场景中使用模型，我们建议[为模型配置函数](/docs/foundry/model-integration/model-functions-guide/)]，并将[该函数导入](/docs/foundry/functions/functions-on-models/)到[由函数支持的操作](/docs/foundry/action-types/function-actions-getting-started/)中。
:::

随着你开始连接建模域中的各个系统和流程，你必须能够理解系统的各个独立方面如何在全局范围内交互。Vertex 允许你将相互连接的模型链接起来，以理解和量化变更的端到端影响，从而实现最佳决策。

将模型添加到案例研究后，你可以选择 **+ 添加新模型**，搜索并选择其他相关模型。模型输出所生成并映射到某个参数、随后用作后续模型输入的任何值，都将作为输入值传递给该模型。该值会显示在输入单元格中，并附带链接图标。

所选模型将添加到场景窗格中，你可以在其中选择要在案例研究中显示的输入/输出参数。这些参数按所示的各个模型分别选择。

在执行“what if”模拟时，为任意所选模型输入添加覆盖值，都会显示链式模型中受影响的其他输入；如果启用了相应选项，还会触发基线场景运行。
