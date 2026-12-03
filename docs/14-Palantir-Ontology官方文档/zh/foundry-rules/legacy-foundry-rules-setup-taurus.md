<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/legacy-foundry-rules-setup-taurus/
  原文标题: Documentation | Legacy Foundry Rules setup (Taurus) > Overview
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 旧版 Foundry 规则配置（Taurus）

:::callout{theme="warning"}
在 2022 年 7 月之前，Foundry 规则（此前称为 Taurus）需要额外配置，并且使用了一些略有不同的概念。以下文档介绍了旧版与较新版本 Foundry 规则之间的差异。
:::

## 转换数据管道

过去，Foundry 规则不会自动生成**转换数据管道**，用户必须创建并维护一个运行规则的 [代码仓库](/docs/foundry/code-repositories/overview/)。

详细了解如何创建并 [更新此代码仓库](/docs/foundry/foundry-rules/configure-transforms-pipeline/)。

## Workshop 应用

过去，[规则输入](/docs/foundry/foundry-rules/rule-logic/#inputs)]并非在 [工作流配置编辑器](/docs/foundry/foundry-rules/foundry-rules-workflow-configuration/)] 中配置，而是要求同时在 Workshop 应用和转换数据管道中配置。

此外，规则输出过去需在三处配置：Workshop 应用、转换数据管道和 [本体管理器](/docs/foundry/ontology-manager/overview/)]。有关旧版规则输出的更多信息，请参阅下方的 [规则操作](#rule-actions)] 一节。

详细了解如何在 [Workshop 应用](/docs/foundry/foundry-rules/configure-workshop-app/)] 和 [转换数据管道](/docs/foundry/foundry-rules/configure-transforms-pipeline/)] 中添加和移除规则输入。

## 规则操作

在 [工作流输出](/docs/foundry/foundry-rules/foundry-rules-workflow-configuration/#workflow-outputs)] 之前，输出模式的强制校验通过 Foundry 操作来实现。操作的参数表示数据集列，必须映射到逻辑输出的列，或者映射到用户输入的静态值。可以从 [转换内部](/docs/foundry/foundry-rules/configure-transforms-pipeline/#rule-action-datasets) 调用规则操作，以指定格式检索所有匹配行。检索指定规则操作的结果时，*生成的数据集将包含使用该操作的所有规则输出的行*。这样设计旨在让所有 Foundry 规则更容易保持输出一致。作为 Foundry 操作，它们必须在本体管理器中配置。不过，这些规则操作不会直接在相关对象之上执行；目前，它们唯一的作用是指定输出模式。

详细了解如何 [配置规则操作](/docs/foundry/foundry-rules/configure-rule-actions/)]。

某些在 2021 年 1 月之前部署的旧版 Foundry 规则（此前称为 Taurus）必须先升级，才能使用规则操作。除非您被明确要求执行升级，否则通常无需这么做。详细了解如何 [升级以使用规则操作](/docs/foundry/foundry-rules/upgrade-to-use-rule-actions/)]。
