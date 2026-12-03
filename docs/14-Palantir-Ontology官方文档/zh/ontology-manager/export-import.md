<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology-manager/export-import/
  原文标题: Documentation | Ontology Manager > Export, edit, and import an Ontology
  所属栏目: ontology-manager
  抓取时间: 2026-12-02
-->
# 导出、编辑和导入本体

:::callout{theme="warning"}
你不应依赖导出的 JSON 架构，因为它可能会随时间发生变化。
:::

本体架构定义存储在一个 [JSON 文件 ↗](https://en.wikipedia.org/wiki/JSON) 中。你可以将本体 JSON 文件导出，并使用代码编辑器或文本编辑器进行编辑，然后再将其导入回 Foundry。此导入/导出功能为高级用户提供两种工作流：

* 如果你更倾向于通过代码编辑本体，可以绕过本体管理器界面：导出本体 JSON 文件，直接在代码编辑器或文本编辑器中编辑该 JSON 文件，然后将修改后的本体 JSON 文件导入回平台。
* 如果你想将一个本体的当前工作状态复制到另一个本体，可以将本体当前状态导出为 JSON 文件，然后将复制后的 JSON 导入回平台（并使用代码编辑器对 JSON 进行所需的修改）。


## 导出

你可以在应用程序主页中选择 **高级** 设置页面，然后选择 **导出**，以导出本体工作状态。导出内容会包含你在工作状态中所做的所有更改。

## 导入

你可以在应用程序主页中选择 **高级** 设置页面，然后选择 **导入**，以导入之前导出的本体工作状态。系统会提示你从本地驱动器中选择一个本体文件。

接下来，选择 **导入**，这将根据 JSON 文件在应用程序中重新创建整个工作状态。你会在应用程序标头中看到文件中需要保存到应用程序的更改数量。

:::callout{theme="warning"}
如果导出的本体工作状态为其属性配置了条件格式规则，则该工作状态无法导入到导出时所用的本体之外的任何本体中。
:::

## 故障排除

### 错误：`OntologyMetadata:UnreferencedRuleSets`

如果收到错误 `OntologyMetadata:UnreferencedRuleSets`，说明你尝试导入的本体工作状态包含条件格式规则，但这些规则未在目标本体中定义，因此无法迁移。导入前，你需要从本体工作状态中删除这些条件格式规则。
