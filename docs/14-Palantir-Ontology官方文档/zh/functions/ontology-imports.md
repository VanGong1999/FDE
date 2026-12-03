<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/ontology-imports/
  原文标题: Documentation | Functions on objects > Import object, interface, and link types
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 导入对象类型、接口类型和链接类型

要在函数中使用的所有对象类型、接口或链接类型，都必须导入到包含您仓库的项目中。选择 **资源导入** 侧边栏，即可查看已导入该项目的对象类型。


如需导入其他对象类型，请选择 **资源导入** 侧边栏中的 **添加** 按钮。如果尚未选择本体，系统会提示您选择一个本体。如果已导入至少一个本体类型，则会自动解析所选本体。

选择本体后，将出现搜索模态框。您选择的本体取决于组织中可用的对象类型。首先选择几个对象类型，以及连接这些对象类型的链接类型。本示例除了导入它们之间的链接类型外，还会导入 `Airport` 和 `Flight` 对象。您的组织可能没有 `Airport` 和 `Flight` 对象类型；按照这些步骤操作时，请使用您有权访问的对象类型。


您还可以通过选择 **添加** 按钮下的 **接口** 来导入本体接口。


选择 **保存**，将本体类型导入项目。Code Assist 将自动重启，以重新生成代码绑定，使其反映您新导入的对象类型和链接类型。

代码中提供这些类型的包取决于仓库所使用的模板。

在 TypeScript v1 仓库中，您现在可以从 `@foundry/ontology-api` 包导入本体类型。如果使用的是私有本体，包名则会是 `@foundry/ontology-api/<ontology-api-name>`。

在 TypeScript v2 仓库中，您必须先导入本体类型，然后[生成本体 SDK](/docs/foundry/functions/typescript-v2-migration/#generate-the-ontology-sdk)，再从 `@ontology/sdk` 包中导入这些类型。

在 Python 仓库中，以相同方式[生成 Python 本体 SDK](/docs/foundry/functions/python-functions-on-objects/#generate-a-python-ontology-sdk)。随后，从 `ontology_sdk.ontology.objects` 导入对象类型，并从 `ontology_sdk.ontology.object_sets` 导入对象集。

在 TypeScript v1 仓库中，Code Assist 启动后，您可以使用 `Ctrl` + 点击 `@foundry/ontology-api` 包名称，查看所有可用的对象类型。打开的 `index.ts` 文件会显示所有可导入代码的有效对象类型：


在 TypeScript v2 或 Python 仓库中，生成的本体 SDK 将取代此引用，并为已导入的类型提供代码补全。

如果您可以访问多个本体，可以使用选择器来选择要使用的本体。目前，尚不支持将多个本体导入单个项目。
