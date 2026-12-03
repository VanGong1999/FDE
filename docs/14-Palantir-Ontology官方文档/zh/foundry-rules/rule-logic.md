<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/rule-logic/
  原文标题: Documentation | Core concepts > Rule logic
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 规则逻辑

每个 Foundry 规则都关联有相应逻辑。该逻辑由三部分组成：

1. [输入：](#inputs) Foundry 规则的数据输入。
2. [逻辑块：](#logic-blocks) 要应用于所选输入的转换。
3. [规则输出：](#rule-output) 规则的输出格式。


*所有截图均使用模拟数据。*

## 输入

根据具体用例，Foundry 规则的输入可以是数据集，也可以是对象。不过，以对象作为输入可提供更易于使用的界面以及额外功能，例如用于过滤值的自动补全下拉列表。

规则作者可用的数据集和对象由工作流所有者在 [Foundry 规则工作流配置](/docs/foundry/foundry-rules/foundry-rules-workflow-configuration/) 中配置。由受限视图提供支持的对象不能直接用作输入；工作流所有者必须改为将该受限视图所基于的数据集配置为 [备用基础数据集](/docs/foundry/foundry-rules/configure-workflow/#alternate-backing-datasets)。

:::callout{theme="warning"}
Foundry 规则不支持满足以下任一条件的对象类型：由多个数据源提供支持、存在多个物化，或使用仅编辑属性。
:::

## 逻辑块

应用于规则输入的转换以一系列逻辑块表示。可用的转换包括过滤、表达式、聚合和连接。还可以配置其中哪些转换向最终用户提供。详细了解如何[启用可选功能](/docs/foundry/foundry-rules/enable-optional-features/)。

每个逻辑块以前一个块或源输出的行作为输入，应用相应转换，并输出一组新的行和列。点击该块右上角的 **预览** 按钮即可查看输出。

## 规则输出

规则的最后部分是规则输出。每个规则输出都对应一个输出数据集，具体在 [Foundry 规则工作流配置](/docs/foundry/foundry-rules/foundry-rules-workflow-configuration/) 中配置。因此，所选输出指定了 Foundry 规则所输出行的目标位置和格式。每个字段的界面可以[针对其接受的值类型进行定制](/docs/foundry/foundry-rules/permitted-and-default-output-values/)。*生成的输出数据集将包含所有使用该输出的规则所输出的行*。这种行为旨在让不同规则的输出更容易保持一致。

规则输出允许工作流所有者明确规定规则作者必须从其逻辑中输出的列和类型。在视觉上，这种约束表现为一个表单，其中每个表单输入项都对应输出数据集中的一个列。

如果同一应用中的不同 Foundry 规则必须输出具有不同模式的行，则可以配置多个不同的规则输出供选择。或者，如果这些模式相近，则将部分操作参数配置为可选可能更容易，而无需创建新的规则操作。

详细了解如何[配置规则输出](/docs/foundry/foundry-rules/foundry-rules-workflow-configuration/#workflow-outputs)。
