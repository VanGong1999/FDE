<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/foundry-rules-workflow-configuration/
  原文标题: Documentation | Core concepts > Foundry Rules workflow configuration
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# Foundry 规则工作流配置

**工作流配置编辑器**用于更改整个 Foundry 规则工作流的配置方式；例如，添加新的[输入](/docs/foundry/foundry-rules/rule-logic/#inputs)供规则作者使用，或修改[工作流输出](#workflow-outputs)。Foundry 规则工作流[部署](/docs/foundry/foundry-rules/deploy-foundry-rules/)后，可以从[本体管理器](/docs/foundry/ontology-manager/overview/)]进入工作流配置编辑器。Foundry 规则工作流与一个项目关联，并显示为项目文件夹中的资源。该资源控制工作流配置的权限，并允许用户重命名、移动或删除工作流。

## 工作流输入

如[规则逻辑输入](/docs/foundry/foundry-rules/rule-logic/#inputs)一节所述，配置编辑器的 **输入**窗格是工作流所有者添加供规则作者使用的其他输入项的地方。添加对象输入时，所有者还可以选择要开放哪些关联的链接类型。


## 工作流输出

工作流输出用于指定工作流中所有 Foundry 规则输出的目标位置和格式。每个输出对应一个不同的 **Foundry 数据集**；构建该数据集时，其中将包含引用它的所有 Foundry 规则的结果。可以在每个输出中配置输出列的名称和类型。还可以限制输出列[允许的值及其默认采用的值](/docs/foundry/foundry-rules/permitted-and-default-output-values/)。


## 转换配置

本节包含配置生成 Foundry 规则结果的 **转换**时所需的补充信息。其中包括规则状态数据集的位置，以及应用于该转换的所有 **Spark 配置文件**。本节涉及高级配置，首次设置 Foundry 规则工作流时可以忽略。


## 规则执行

Foundry 规则工作流配置还会生成一个用于应用规则的数据管道。规则会在该数据管道中生效，例如创建警报或对数据进行分类/标记。下方[数据血缘](/docs/foundry/data-lineage/overview/) 图展示了一个 Foundry 规则数据管道示例；数据管道的具体结构取决于用例，并且可能因需求和具体情况而存在显著差异。


该数据管道会获取支撑[工作流输入](#workflow-inputs)的数据集以及规则的回写数据集，并将这些规则应用于输入中。然后，它会使用规则输出的行填充[工作流输出](#workflow-outputs)所指定的输出数据集。
