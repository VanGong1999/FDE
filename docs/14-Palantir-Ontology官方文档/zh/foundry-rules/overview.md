<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/overview/
  原文标题: Documentation | Foundry Rules > Overview
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# Foundry 规则

Foundry 规则（以前称为 Taurus）使用户能够通过点选式低代码界面主动管理 Foundry 中的复杂业务逻辑。借助 Foundry 规则，用户可以创建规则，并将这些规则应用于数据集、对象和时间序列，从而满足警报生成或数据分类等多种使用场景的需求。

Foundry 规则由一组用于创建、管理和应用规则的组件构成：

* **规则**是一组*条件*，这些条件结合起来，可以指定数据集中的特定数据行。
* 构成规则的**条件**适用于数据集的各列，范围可以从简单的过滤器到复杂的聚合、连接或其他运算符。


以下页面介绍若干[核心概念](/docs/foundry/foundry-rules/core-concepts/)，并说明如何[部署](/docs/foundry/foundry-rules/deploy-foundry-rules/)和[自定义](/docs/foundry/foundry-rules/customization/) Foundry 规则。

## 使用场景示例

Foundry 规则可以简化涉及复杂规则集的使用场景管理流程，例如：

* **反洗钱（AML）：** 通过同时针对单笔交易指标和聚合指标的规则，标记可疑交易。
* **设备监控：** 根据传感器数据，在设备可能发生劣化时发出警报（例如，当特定测量值达到指定数值时）。
* **分群：** 根据规则将实体分类为不同群组。例如，创建具有特定特征的客户群组，以便开展更有针对性的营销。
