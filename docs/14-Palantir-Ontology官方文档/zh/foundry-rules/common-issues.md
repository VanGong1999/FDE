<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/common-issues/
  原文标题: Documentation | Foundry Rules > Troubleshooting reference
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 故障排查参考

本页介绍 Foundry 规则中的一些常见问题以及相应的调试步骤。

## 错误消息

### `ReadonlyObjectError`

确保您创建的每个对象都关联了回写数据集。有关更多信息，请参阅[编写并运行规则](/docs/foundry/foundry-rules/author-and-run-a-rule/)中的“构建回写数据集”步骤。

### 400: `Actions:InvalidParametersForApply`

操作请求中未提供某些必需参数。请验证操作是否已正确配置。

## 自定义属性的提案差异未正确显示

若要让提案小组件正确显示差异，请按以下步骤操作：

1. 在 Workshop（低代码应用构建器）应用中，将 `new_<PROPERTY>` 属性添加到 Proposal Reviewer 小组件配置的 **Properties grouped by section** 中。此处无需选择 "current" 值。

2. 如有需要，可编辑属性名称以移除 ”new“ 前缀。


3. 将 `foundry-rules.property-diff-for:ID_OF_NEW_PROPERTY` 类型类添加到 **proposal object** 的 **current** 属性中。类型类由 *kind* 和 *name* 标识，其书写形式为 `kind.name`。在 `foundry-rules.property-diff-for:new_<PROPERTY>` 的情况下，kind 为 `foundry-rules`，name 为 `property-diff-for:new_<PROPERTY>`。


## 早期错误

2022 年 7 月之前，Foundry 规则（以前称为 Taurus）需要额外配置，并采用了略有不同的概念。以下错误均与该流程相关。如果您是在 2022 年 7 月之后部署了 Foundry 规则，并遇到以下任一问题，请尝试导航到 [Workflow Configuration Editor](/docs/foundry/foundry-rules/foundry-rules-workflow-configuration/)，查看工作流中是否存在错误。

### `Taurus:MissingOntologyInformation`

此错误表明，错误消息中标识的所请求本体信息要么不存在，要么该转换无权访问。请按以下步骤修复此错误：

1. 验证消息中的 RID 或 ID 是否存在于[本体管理器](/docs/foundry/ontology-manager/overview/)]中。

2. 验证 Foundry 规则 Workshop 应用中使用的所有对象类型 *和* 关系是否已通过 Code Repository 的 **Settings** 选项卡中的 **Ontology Imports** 辅助工具导入 Project。

3. 验证 Foundry 规则 Workshop 应用中使用的所有对象类型 *和* 关系的 RID 是否列在转换代码顶部的 `@AdditionalInputs` 部分中。了解更多信息，请参阅[使用 `@AdditionalInputs`](/docs/foundry/foundry-rules/configure-transforms-pipeline/#using-additionalinputs-to-add-ontology-inputs)。

4. 确保 Foundry 规则 Workshop 应用中使用的对象类型和多对多关系的所有底层数据集均已通过 Project 视图的 **Project References** 部分[导入](/docs/foundry/compass/move-and-share-resources/) Project 中。这包括由 Restricted Views 支撑的任何对象或关系。

### `TransformsGradlePlugin:StaticTaurusDependencyDisallowed`

此错误表明，不再允许声明对 `tau-execution-core` 的静态版本号依赖。要修复此错误，请将声明的版本从静态版本号更改为版本范围 `[0,1[`：

1. 首先，导航到包含 Foundry Rules 转换的 [**代码存储库**](/docs/foundry/code-repositories/overview/)]。
2. 启用 **显示隐藏文件和文件夹**。
3. 在项目级 `build.gradle` 文件中，将
   `compile "com.palantir.tau-execution:tau-execution-core:0.x.x"`
   更改为 `compile "com.palantir.tau-execution:tau-execution-core:[0,1["`。
   * 如果还有另一行 `compile "com.palantir.tau-grammar:tau-grammar-api-objects:0.x.x"`，则*删除此行*。
4. 提交结果，各项检查应会通过。

### 规则编辑器预览与 Foundry Rules 转换的输出不匹配

1. 验证 Foundry Rules 转换的输入数据集是否与规则编辑器预览中用于支持对象的数据集一致。
2. 验证 Foundry Rules 转换中的标志 `.shouldMatchContourExecutionBehavior(true)` 是否设置为 `true`（见下方示例）。此标志可确保 Foundry Rules 转换所执行逻辑的运行方式与规则编辑器预览一致。

```java
    // Configuring the Foundry Rules Rule Runner
    Args ruleRunnerArgs = new TaurusRuleRunner.Args.Builder()
            .rules(new Rules.Builder()
                    .logicColumnName("RuleLogic")
                    .ruleIdColumnName("RuleId")
                    .dataset(rulesDataset)
                    .build())
            .putSources(SourceReference.objectTypeId("employee"), source)
            // set to true to ensure the rule execution output matches the rule editor widget's preview
            .shouldMatchContourExecutionBehavior(true)
            .context(transformContext)
            .build();
```

### `Taurus:UnknownMeasureName`

当传感器对象缺失或转换没有相应权限时，可能会出现此错误。请检查以下各项以解决该错误：

* 检查根对象与传感器对象之间链接的 RID 是否已通过代码存储库 **设置**选项卡中的 Ontology Imports 助手导入项目。
* 检查根对象与传感器对象之间链接的 RID 是否列在转换代码顶部的 `@AdditionalInputs` 部分中。
* 检查传感器对象的后备数据集是否列在转换代码顶部的 `@AdditionalInputs` 部分中。
* 检查传感器对象的后备数据集是否已通过项目视图的 **项目引用**部分[导入](/docs/foundry/compass/move-and-share-resources/)到项目中。

验证您是否遵循了[部署指南](/docs/foundry/foundry-rules/configure-transforms-pipeline/)中的所有步骤。
