<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/configure-workshop-app/
  原文标题: Documentation | Legacy Foundry Rules setup (Taurus) > Configure Workshop application
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 配置 Workshop 应用

:::callout{theme="warning"}
2022 年 7 月之前，Foundry 规则（此前称为 Taurus）要求用户在 Workshop 应用中提供额外配置。只有在 2022 年 7 月之前部署过 Foundry 规则时，本节才适用。
:::

部署[规则工作流模板](/docs/foundry/foundry-rules/deploy-workflow/)]后，请按照以下步骤配置规则 Workshop 应用：

*所有截图均使用示意数据。*

1. **配置输入：**在部署工作流模板生成的 Workshop 模块中，选择 **规则** 选项卡中的 **规则编辑器** 小组件。

   * **允许的对象类型**集合默认包含工作流模板中选定的**源**对象。不过，若要在 Foundry 规则中使用更多对象类型，请选择对象集变量，然后选择 **与另一个对象集组合**。
   * 如果除了对象之外还要添加数据集，请选择 **添加数据集** 按钮，然后输入输入数据集 RID 和显示名称。稍后配置转换管道时，将使用该名称引用输入数据集。
   * 在此处添加的所有其他对象或数据集，也需要在后续[配置转换管道](/docs/foundry/foundry-rules/configure-transforms-pipeline/)]时添加到转换管道中。


2. **添加规则操作：**如果在[部署工作流模板](/docs/foundry/foundry-rules/deploy-workflow/)]时已配置规则操作，则说明已经配置了一个规则操作。要添加更多规则操作，请先在本体管理器中创建这些操作，然后点击 **添加规则操作** 将其添加进来。


   详细了解如何[配置规则操作](/docs/foundry/foundry-rules/configure-rule-actions/)]。

3. **启用可选功能：**要自定义 Foundry 规则的功能，可在 Workshop 应用的规则编辑器小组件配置中找到多个选项。切换这些选项可启用或禁用高级功能，详见[可选功能](/docs/foundry/foundry-rules/enable-optional-features/)]文档。

4. **配置查看提案时的差异对比：**为确保提案小组件正确显示差异，请将以下类型类添加到相关的**提案对象**属性中。这些类型类应添加到**对象类型**的属性上，而不是任何**操作参数**上。

   * 对于希望在提案审阅器小组件中显示的每个属性，请为**当前**属性添加 `foundry-rules.property-diff-for:ID_OF_NEW_PROPERTY` 类型类。
   * 例如，假设提案对象上的 `new_rule_name` 属性表示规则名称的新值，而提案对象上的 `current_rule_name` 属性表示旧值，则应为 `current_rule_name` 属性添加 `foundry-rules.property-diff-for:new_rule_name` 注解。


完成上述步骤后，了解如何[配置你创建的转换管道](/docs/foundry/foundry-rules/configure-transforms-pipeline/)]，使其适合你的工作流。
