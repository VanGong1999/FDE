<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/configure-timeseries-foundry-rules/
  原文标题: Documentation | Legacy Foundry Rules setup (Taurus) > Configure time series for Foundry Rules
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 配置时间序列

:::callout{theme="neutral"}
在 2022 年 7 月之前，Foundry 规则（此前称为 Taurus）要求用户自行创建转换来运行 Foundry 规则。只有在 2022 年 7 月之前部署过 Foundry 规则的用户才需要参阅本节。
:::

这些说明假设您的平台中已经设置好时间序列。详细了解如何[在 Foundry 中使用时间序列](/docs/foundry/time-series/time-series-usage/)。如果您正在创建新的工作流，请按照相关步骤[部署 Foundry 规则](/docs/foundry/foundry-rules/deploy-foundry-rules/)。如果您在 2022 年 7 月之前部署过 Foundry 规则，则还必须执行以下附加步骤才能启用时间序列支持。

## Workshop（低代码应用构建器）应用

在 Workshop 应用中开始编写时间序列规则需要执行两个步骤：

1. 必须开启 Rule Editor 中的 **启用时间序列规则** 配置。要进入此设置，请编辑 Workshop 模块，点击 Rule Editor 小组件，然后找到标为 **启用时间序列规则** 的选项。


2. 要创建时间序列规则，源对象必须是根对象类型。将所需的所有根对象类型添加到 **允许的对象类型** 集合中。添加到此处的所有对象也必须添加到转换数据管道中。

## 转换数据管道

Foundry 规则作为转换的一部分运行。请确保您已按照说明完成[数据管道](/docs/foundry/foundry-rules/configure-transforms-pipeline/)的设置。

## 额外输入

本节列出了访问时间序列元数据所需的权限。要运行时间序列规则，您必须在额外输入中添加更多内容：

* 对于每个为时间序列数据提供支持的时间序列同步，请使用 `.addTimeseriesSyncRids` 添加该同步的 RID。
* 对于上述时间序列同步中使用的每个 tick 数据集，请使用 `.addBackingDatasetRids` 添加该 tick 数据集的 RID。这些数据集包含实际的时间序列数据。
* 使用 `.addObjectRids` 添加根对象和传感器对象的 RID。
* 使用 `.addLinkRids` 添加根对象与传感器对象之间关系的 RID。

### 示例

```java
 @AdditionalInputs
    public static Set<InputSpec> additionalInputs = ImmutableOntologyInputs.builder()
        .addObjectRids("ri.ontology.main.object-type.adc4f61c-7ddd-4be2-9ade-a3a0483e63e4") // root object
        .addObjectRids("ri.ontology.main.object-type.98f40fe0-d36f-4fcc-b36c-dc3824be17b5") // sensor object
        .ontologyBranchRid("ri.ontology.main.branch.00000000-0000-0000-0000-000000000000")
        .ontologyRid("ri.ontology.main.ontology.00000000-0000-0000-0000-000000000000")

         // Time series inputs
        .addLinkRids("ri.ontology.main.relation.6e82c6be-2a9a-42be-9cf0-c84a706b4101") // root object <-> sensor Object
        .addTimeseriesSyncRids("ri.time-series-catalog.main.sync.8023a1b6-bae0-4dbf-8df5-9a879d8e0be0") // time series sync
        .addBackingDatasetRids("ri.foundry.main.dataset.7041bedc-c475-46f6-81b6-8b989f099447") // ticks dataset
        .addBackingDatasetRids("ri.foundry.main.dataset.7ee6741c-ea3d-48aa-9ba3-ec43b2ce42e4") // sensor object backing dataset
        .build()
        .getInputSpecs();
```

### 项目引用

此外，还需要使用 [Code Repository](/docs/foundry/code-repositories/ontology-imports/) 的 **设置** 选项卡中的 **本体导入** 辅助工具，将根对象类型、传感器对象类型以及二者之间的关系导入项目。


此外，如果时间序列同步或为其提供支持的 tick 数据集与转换不在同一项目中，则还必须使用项目视图的 **项目引用** 部分，将它们[导入](/docs/foundry/compass/move-and-share-resources/)到项目中。
