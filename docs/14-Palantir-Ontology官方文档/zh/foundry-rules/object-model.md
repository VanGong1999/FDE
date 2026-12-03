<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/object-model/
  原文标题: Documentation | Core concepts > Object model
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 对象模型

有两个与 Foundry 规则相关的主要对象模型概念：

* [规则](#rules)，应用于数据；以及
* [提案](#proposals)，提供了一种更改规则的方式。

### 规则

规则是由以下部分组成的标准对象：

* 一组*规则元数据属性*，例如名称、描述、作者、规则类型等。
* 一组要应用于过滤后的数据集或传递给转换的*自定义属性*。
  * 对于“告警”模式，这些属性可能是 `alert_severity`、`alert_assignee` 或 `priority`。
  * 对于“分类”模式，这些属性可能是 `group`、`sub-group` 等。
* 一个*逻辑属性*，其中包含该规则的匹配条件。
  * 逻辑以压缩后的 JSON blob 形式存储，并符合特定语法，以确保序列化的一致性。


了解如何[自定义属性](/docs/foundry/foundry-rules/add-a-custom-property/)以适应您自己的工作流。

### 提案

许多规则管理用例都有相应的审计和审查流程要求，用于管理规则的创建、编辑和删除。为满足这些需求，Foundry 规则支持**规则提案**，作为提交、审查和监控规则变更的方式。规则提案类似于软件开发中的["拉取请求" ↗](https://en.wikipedia.org/wiki/Distributed_version_control#Pull_requests)，因此每条规则在同一时间都可以有多个提案。

提案是一项可选功能，并非 Foundry 规则的必需项。由于 Foundry 规则使用标准对象和操作来创建此审批流程，因此可以根据需要自定义工作流，以满足规则变更管理的任何运营或监管要求。

提案表示为对象，其中包含：

* 拟编辑、创建或删除的规则的*规则 ID*。
* *提案元数据*，例如提案作者、时间戳、状态（开启、已批准、已拒绝）和审核者。
* 提案中*变更的差异*（即变更列表），分别记录在以下属性中：`old_rule_name`、`new_rule_name`、`old_logic`、`new_logic` 等。
