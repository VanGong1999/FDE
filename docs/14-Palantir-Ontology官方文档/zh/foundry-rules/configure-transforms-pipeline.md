<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/configure-transforms-pipeline/
  原文标题: Documentation | Legacy Foundry Rules setup (Taurus) > Configure transforms pipeline
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 配置转换数据管道

:::callout{theme="warning"}
在 2022 年 7 月之前，Foundry 规则（此前称为 Taurus）要求用户创建自己的转换来运行 Foundry 规则。仅当您在 2022 年 7 月之前部署过 Foundry 规则时，本节才与您相关。
:::

规则在 [Workshop（低代码应用构建器）中编写并审核](/docs/foundry/foundry-rules/author-and-run-a-rule/)后，编码后的逻辑将作为转换的一部分被应用。本节介绍该转换的各个组成部分，以及如何根据您的用例对其进行配置。该转换的大部分内容通过默认部署进行默认配置；但是，对工作流的扩展可能需要额外的步骤。

## 示例转换

在[部署 Foundry 规则转换](/docs/foundry/foundry-rules/deploy-workflow/)]后，转换的外观将类似于以下示例：

```java
public final class FoundryRulesTransformExample {
    // In addition to replacing the RIDs below, you will also need to import the relevant object types
    // and relations into the Project using the "Ontology" section of the 'Settings' tab above
    @AdditionalInputs
    public static Set<InputSpec> additionalInputs = ImmutableOntologyInputs.builder()
            .addObjectRids("ri.ontology.main.object-type.4168ed49-00...") // employee
            // .addLinkRids("...") // add all referenced relations
            .ontologyRid("ri.ontology.main.ontology.00000000-0000-0000-0000-000000000000")
            .ontologyBranchRid("ri.ontology.main.branch.00000000-0000-0000-0000-000000000000")
            .build()
            .getInputSpecs();

    @Compute
    public void compute(
            @Input("ri.foundry.main.dataset.0000...") FoundryInput source_object_backing_dataset,
            @Input("ri.foundry.main.dataset.0000...") FoundryInput rules_input,
            @Output("ri.foundry.main.dataset.0000...") FoundryOutput outcome_output,
            @Output("REPLACE WITH PATH TO WRITE STATUS DATASET TO") FoundryOutput rule_status_output,
            TransformContext transformContext) {

        Dataset<Row> source = source_object_backing_dataset.asDataFrame().read();
        Dataset<Row> rulesDataset = rules_input.asDataFrame().read();

        // Configuring the Taurus Rule Runner
        Args ruleRunnerArgs = new TaurusRuleRunner.Args.Builder()
                .rules(new Rules.Builder()
                        .logicColumnName("RuleLogic")
                        .ruleIdColumnName("RuleId")
                        .dataset(rulesDataset)
                        .build())
                // Put all sources used in Foundry Rules editor Workshop app here (for datasets the name here
                // must match the dataset name in the Foundry Rules app)
                .putSources(SourceReference.objectTypeId("employee"), source)
                // .putSources(SourceReference.dataset(DatasetName.of("name in Foundry Rules app")), dataset)
                // Required if you use many-many ontology join tables:
                // .manyToManyJoinTables(ImmutableMap.of(LinkTypeId.of("relation-id"), dataset))
                // set to true to ensure the rule execution output matches the rule editor widget's preview (this flag is false by default)
                // .shouldMatchContourExecutionBehavior(true)
                .context(transformContext)
                .build();

        // Run the rules using Spark (lazily evaluated)
        RuleEffects ruleEffects = TaurusRuleRunner.runRules(ruleRunnerArgs);

        // Get the results from all the rules that use the specified actions
        Dataset<Row> outcomes = ruleEffects.actionReadyMergedDataset(
            ActionTypeRid.valueOf("ri.actions.main.action-type.b6f052c7-f7b1-4b4f-83ee-f81d9e854114"));
        outcome_output.getDataFrameWriter(outcomes).write();

        rule_status_output.getDataFrameWriter(ruleEffects.statusDataset()).write();
    }
}
```

***

## 使用 `@AdditionalInputs` 添加本体输入

```java
@AdditionalInputs
public static Set<InputSpec> additionalInputs = ImmutableOntologyInputs.builder()
        .addObjectRids("ri.ontology.main.object-type.4168ed49-00...") // employee
        // .addLinkRids("...") // add all referenced relations
        .ontologyRid("ri.ontology.main.ontology.00000000-0000-0000-0000-000000000000")
        .ontologyBranchRid("ri.ontology.main.branch.00000000-0000-0000-0000-000000000000")
        .build()
        .getInputSpecs();
```

您可以使用 `@AdditionalInputs` 授予访问 Foundry 规则所用对象类型元数据的权限。在 Foundry 规则 Workshop（低代码应用构建器）应用中配置使用的所有对象类型都必须添加到此处。第一个对象类型的 RID 将默认填入，但作为[部署工作流模板](/docs/foundry/foundry-rules/deploy-workflow/)部分的一部分添加的任何其他对象，都必须添加为额外的 `.addObjectRids()` 条目。

此外，Workshop 应用中使用的所有*关系*也必须在此处添加为 `.addLinkRids()` 条目。可以分别通过对象类型页面和关系页面从[本体管理器](/docs/foundry/ontology-manager/overview/)获取 RID。

添加这些条目后，还必须使用 Code Repository 的 **Settings** 选项卡中的 **Ontology Imports** 辅助工具，将对象类型和关系导入项目。


## 输入和输出数据集

```java
@Compute
public void compute(
        @Input("ri.foundry.main.dataset.0000...") FoundryInput source_object_backing_dataset,
        @Input("ri.foundry.main.dataset.0000...") FoundryInput rules_input,
        @Output("ri.foundry.main.dataset.0000...") FoundryOutput outcome_output,
        @Output("REPLACE WITH PATH TO WRITE STATUS DATASET TO") FoundryOutput rule_status_output,
```

此部分为您的应用程序中 Foundry 规则使用的所有[输入](/docs/foundry/foundry-rules/rule-logic/#inputs)提供数据。其中包括 Foundry 规则中使用的所有对象所对应的底层数据集，以及多对多连接表。默认情况下，其中若干项会预先填充。

但是，在[部署工作流模板](/docs/foundry/foundry-rules/deploy-workflow/)时添加的任何其他对象或数据集，都必须在此处添加为新的 `@Input` 条目。后续需要使用这些数据集，作为 [TaurusRuleRunner.Args](#foundry-rules-rule-runner)的一部分。

此外，您必须为 `rule_status_output` 的输出提供路径。此数据集包含未成功运行的任何规则的详细信息，是一个实用的调试工具。

## Foundry 规则运行器

```java
// Configuring the Foundry Rules rule runner
Args ruleRunnerArgs = new TaurusRuleRunner.Args.Builder()
        .rules(new Rules.Builder()
                .logicColumnName("RuleLogic")
                .ruleIdColumnName("RuleId")
                .dataset(rulesDataset)
                .build())
        // Put all sources used in Foundry Rules editor Workshop app here (for datasets the name here must
        // match the dataset name in the Foundry Rules application)
        .putSources(SourceReference.objectTypeId("employee"), source)
        // .putSources(SourceReference.dataset(DatasetName.of("name in Foundry Rules app")), dataset)
        // Required if you use many-many ontology join tables:
        // .manyToManyJoinTables(ImmutableMap.of(LinkTypeId.of("relation-id"), dataset))
        // set to true to ensure the rule execution output matches the rule editor widget's preview (this flag is false by default)
        // .shouldMatchContourExecutionBehavior(true)
        .context(transformContext)
        .build();
```

本节用于配置规则运行器（`TaurusRuleRunner`），它最终将运行 `rulesDataset` 中提供的 Foundry 规则。本节默认也已完成大部分预配置，但正如 [输入和输出数据集](#input-and-output-datasets)中所述，任何额外的 [输入](/docs/foundry/foundry-rules/rule-logic/#inputs)都必须通过添加额外的 `.putSources()` 条目注册到 `TaurusRuleRunner` 中。此外，使用 Foundry 规则配置的对象之间所用的任何多对多连接表，都必须在此处使用 `.manyToManyJoinTables()` 注册，如上例所示。

## 规则操作数据集

```java
RuleEffects ruleEffects = TaurusRuleRunner.runRules(ruleRunnerArgs);

Dataset<Row> outcomes = ruleEffects.actionReadyMergedDataset(
    ActionTypeRid.valueOf("ri.actions.main.action-type.b6f052c7-f7b1-4b4f-83ee-f81d9e854114"));
outcome_output.getDataFrameWriter(outcomes).write();
```

**规则操作**充当一组 Foundry 规则的通用输出模式。使用 `.runRules()` 运行所有规则后，可以调用 `.actionReadyMergedDataset()` 并传入所需操作的 **操作类型 RID**，从而获取特定规则操作的所有结果行。可在 [本体管理器](/docs/foundry/ontology-manager/overview/) 的操作类型视图中找到此 RID。


返回的数据集可写入转换的输出，如上例所示。该数据集将包含该操作的每个操作参数对应的一列，另有一个 `Foundry Rules_rule_id` 列，其中包含该结果行来源规则的 ID。

复制示例，然后替换操作类型 RID 并添加新的输出数据集，即可将添加到 Workshop（低代码应用构建器）应用中的其他 **规则操作** 包含在此处，如 [输入和输出数据集](#input-and-output-datasets) 一节所述。

如果运行转换或 CI 检查时遇到任何错误，请参阅 [故障排除参考](/docs/foundry/foundry-rules/common-issues/)。

### 参考实现

如果您的 Palantir 代表为您配置了相关设置，则可能有上述转换的参考实现可用。搜索 `Business Rules with Rules Workflow` 文件夹，或导航至 **Foundry Training and Resources** 项目，然后进入 **Reference Examples → Application Development in Workshop → Business Rules with Rules Workflow**。

在这里，您将找到一个模板 Workflow 应用，以及一个基于示例航空 Palantir 本体（Ontology）构建的转换数据管道。
