<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/configure-workflow/
  原文标题: Documentation | Deploy > Configure workflow
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 配置工作流

完成[部署工作流模板](/docs/foundry/foundry-rules/deploy-workflow/)后，以下步骤将指导你完成[配置工作流](/docs/foundry/foundry-rules/foundry-rules-workflow-configuration/)的过程。

1. **访问现有规则：** 在 Foundry 规则主页上，可以从现有规则列表中选择相应项目。或者，你也可以在 **Files** 中找到该规则所属的项目，进入该项目并选择该规则。 <br><br>
    <br><br>

2. **添加工作流输入：** 显示该规则时，点击 **添加输入** 按钮，为工作流添加对象或数据集输入。下一节中编写规则时，可将其用作输入。
   * 你可以在此处添加任意数量的输入，但所有工作流都必须至少包含一个输入。
   * 添加对象类型输入时，每个对象类型下方都会显示链接类型部分。在[规则管理应用](/docs/foundry/foundry-rules/workshop-application/)中，可以将选中的链接用于连接不同的对象。 <br><br>
      <br><br>

:::callout{theme="warning"}
受限视图支持的对象不能直接用作输入。相反，请将支撑该受限视图的数据集配置为[备用基础数据集](/docs/foundry/foundry-rules/configure-workflow/#alternate-backing-datasets)。
:::

3. **添加工作流输出：** 在编辑器的第三部分，点击 **添加数据集输出**，并提供用于输出规则结果的数据集的名称和位置。 <br><br>
    <br><br>

   * 为输出提供名称，该名称将显示给 **规则管理应用** 中的规则编写者 (a)。
   * 点击 **添加列**，为输出添加至少一列 (b)。为该列设置一个在数据集中使用的名称，以及一个向规则编写者显示的显示名称。你可以配置列类型，并确定编写规则时是否必须提供此列。详细了解[允许的输出值和默认输出值](/docs/foundry/foundry-rules/permitted-and-default-output-values/)。
   * 为希望从规则结果中捕获的每项信息添加一列。例如，告警工作流可以包含用于 `Alert ID`、`Severity` 和 `Assignee` 的列，以及一个用于捕获触发告警的对象标识符的列（例如 `Machine ID`）。 <br><br>
      <br><br>

4. **保存工作流：** 在配置编辑器右上角，点击保存按钮。
   * 保存工作流后，编辑器顶部应出现绿色横幅，表示[转换数据管道](/docs/foundry/foundry-rules/foundry-rules-workflow-configuration/#rule-execution)已成功创建。 <br><br>
      <br><br>

完成上述步骤后，了解如何[编写并运行规则](/docs/foundry/foundry-rules/author-and-run-a-rule/)。

## 高级配置

### 备用基础数据集

您可以为对象输入配置备用基础数据集。这意味着，规则将依据所提供的备用基础数据集进行评估，而不是使用本体中配置的回写（或基础）数据集。

以下场景适用：

* 在基于受限视图的对象上编写规则
* 在对象底层数据的子集上运行规则 <br><br>

<br><br>
