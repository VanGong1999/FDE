<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/
  原文标题: Documentation | Foundry Rules > Overview
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# Foundry 规则

Foundry 规则（此前称为 Taurus）使用户能够通过点击式低代码界面主动管理 Foundry 中的复杂业务逻辑。借助 Foundry 规则，用户可以创建规则，并将这些规则应用于数据集、对象和时间序列，以满足告警生成或数据分类等多种用例需求。

Foundry 规则包含一组用于创建、管理和应用规则的组件：

* **规则**是若干*条件*的集合，这些条件共同作用，可以指定数据集中的特定数据行。
* 构成规则的**条件**应用于数据集的列，其形式可以是简单过滤，也可以是复杂聚合、连接或其他运算符。


以下页面介绍若干[核心概念](/docs/foundry/foundry-rules/core-concepts/)，并提供有关如何[部署](/docs/foundry/foundry-rules/deploy-foundry-rules/)和[自定义](/docs/foundry/foundry-rules/customization/) Foundry 规则的说明。

## 示例用例

Foundry 规则可以简化涉及复杂规则集的使用案例管理流程，例如：

* **反洗钱（AML）：** 通过同时针对单笔交易指标和聚合指标的规则，标记可疑交易。
* **设备监控：** 根据传感器数据，为设备可能退化的情况发出告警（例如，当某些测量值达到特定值时）。
* **分群：** 根据规则将实体归入群组或“群组”。例如，创建具有特定特征的客户群组，以便开展更精准的营销。
