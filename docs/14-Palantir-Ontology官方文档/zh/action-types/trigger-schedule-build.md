<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/trigger-schedule-build/
  原文标题: Documentation | Action types > Trigger schedule build
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 触发计划构建

[计划](/docs/foundry/data-integration/schedules/)定义了一组资源，Foundry 会在[构建](/docs/foundry/data-integration/builds/)过程中重新计算这些资源。通过在操作类型上配置 **计划规则**，可以在每次应用该操作时触发该计划的一次构建。这样，Palantir 本体（Ontology）中的最终用户工作流便能重新计算数据集，用户无需进入 [Data Lineage](/docs/foundry/data-lineage/overview/) 或 [Builds 应用](/docs/foundry/data-integration/application-reference/#builds)。

当操作类型包含计划规则时，该操作的本编辑会在构建开始*之后*应用。编辑不会等待构建完成。相反，该操作会触发构建、捕获计划运行 RID，然后立即应用其余所有规则，包括本体编辑。

## 配置计划规则

向操作类型添加计划规则并选择一个计划。该计划必须处于[项目范围模式](/docs/foundry/data-integration/schedules/#project-scope)]。


如果所选计划已[参数化](/docs/foundry/building-pipelines/parameterization/)]，则必须为每个计划参数提供值。应用操作时，解析后的参数值会传递给计划，并转发到构建中底层的参数化转换。

将计划规则与[并行化的参数化计划](/docs/foundry/building-pipelines/parameterization/#parallelized-mode-advanced)结合使用时尤其有用。有关如何使用本体中的操作来运行并行化计划的更多信息，请参阅[参数化文档](/docs/foundry/building-pipelines/parameterization/#use-action-types-for-parallelized-schedules)。

## 权限

该操作的[提交条件](/docs/foundry/action-types/submission-criteria/)用于管理通过该操作触发计划所需的权限。如果用户满足操作提交条件，即使没有该计划的任何直接权限，也可以运行该计划。

:::callout{theme="warning"}
Foundry 会在首次引用某个计划时以及每次编辑计划规则时，检查用户是否有权运行该计划。从操作类型引用某个计划后，对运行该计划的控制权便从计划本身转移至操作类型。因此，任何能够管理该操作类型中操作的人，都将决定谁可以触发该计划。
:::

## 跟踪构建进度

计划规则触发后，由此产生的计划运行由 **计划运行 RID** 标识。该 RID 会作为一个可供引用的值公开使用，可从操作类型的本体编辑规则中引用，从而将其写入被编辑对象的字符串属性。如果需要在对象上保留由该操作触发的构建记录，此功能会非常有用。

若要捕获计划运行 RID，请在同一操作类型上配置 **修改对象** 或 **创建对象** 规则，并将目标对象的字符串属性映射到计划规则提供的计划运行 RID 值。


若要将存储的 RID 呈现为实时构建状态指示器，请对该属性应用[资源 RID 格式化](/docs/foundry/object-link-types/value-formatting/#supported-value-formatting)]。启用格式化后，Foundry 会将 RID 值显示为链接，其中的图标和文本会反映当前构建状态：`Running`、`Ignored`、`Failed` 或 `Succeeded`。
