<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/resource-imports-sidebar/
  原文标题: Documentation | TypeScript v1 > Import resources into Code Repositories
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 将资源导入代码存储库

:::callout{theme="success"}
以下文档专适用于 TypeScript v1 函数。如需[更稳健的能力](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)（包括对本体 SDK 和可配置资源请求的支持），建议[迁移到 TypeScript v2](/docs/foundry/functions/typescript-v2-migration/)。
:::

代码存储库中的**资源导入**侧边栏提供了一个集中式界面，用于管理 TypeScript 函数存储库中已导入的 Foundry 资源。通过该侧边栏，您可以导入、移除各种资源并查看其详情，包括本体类型、LMS 语言模型、实时部署，以及 REST API 等外部系统。


## 选择本体

导入对象类型和链接类型时必须选择一个本体。要选择本体：

1. 选择**添加**以打开资源选择器菜单，然后选择**本体**以开始导入本体类型。如果尚未选择本体，系统将自动打开本体选择器对话框。

   如果已经导入至少一个本体类型，系统会自动选中该类型所属的本体。要更改本体，请选择所选本体名称旁边的**编辑**按钮，以打开本体选择器对话框。


存储库中所有已导入的资源都必须关联到同一个本体，因此，更改本体后再导入资源，将覆盖来自其他本体的所有现有导入项。

## 导入资源

:::callout{theme="warning"}
TypeScript v1 模板的较新版本会将存储库导入项的当前状态保存在一个已签入存储库的 `resources.json` 文件中。 <br><br>
如果侧边栏中出现有关无法解析文件的警告，请参阅[基于文件的本体导入](#file-based-repository-imports)部分，了解预期的文件格式以及解决该问题的故障排查步骤。
:::

使用侧边栏导入资源：

1. 使用侧边栏右上角的**添加**按钮，并选择所需的资源类型。这将打开相应资源的选择器对话框。
2. 使用搜索栏和筛选器查找要导入的资源。
3. 选择某个资源，以显示包含详细信息的预览面板。
4. 使用**选择**按钮将资源添加到当前选择中。
5. 展开购物车面板以核对所选内容，然后选择**确认选择**以完成确认。

确认选择后，Code Assist 将重新启动，以重新执行必要的代码生成任务并应用您的更改。随后，每个已导入资源都会以生成包的形式提供，因此，您需要从生成包的路径导入该资源，而不是从相对于自身文件的路径导入。例如，本体类型从 `@foundry/ontology-api` 导入；具体路径取决于资源类型。


详细了解如何导入特定类型的资源：

* [本体类型](/docs/foundry/functions/ontology-imports/)
* [语言模型](/docs/foundry/functions/language-models-python-tsv2/#import-a-language-model)
* [实时部署](/docs/foundry/functions/functions-on-models/#import-a-live-deployment-in-a-repository)
* [外部源](/docs/foundry/functions/webhooks/)

## 管理已导入的资源

侧边栏按类型对资源进行分类：

* 本体：对象类型、接口类型和链接类型
* 模型：LMS 模型和实时部署
* 源：REST API 等外部系统

选择侧边栏顶部相应的资源图标可按类型过滤，也可使用文本输入框按名称搜索。要移除资源，请将鼠标悬停在资源图标上，然后选择 **移除** 按钮。要同时添加或移除多个资源，请使用选择器对话框。要查看更多详细信息，请选择一个已导入的资源以打开其预览面板。

某些资源类型可能与其他资源之间存在依赖关系。例如，链接类型按各自的对象类型进行组织。如果已导入的资源具有依赖项，资源标题旁会显示类似“(1 个链接类型)”的消息。要查看资源的依赖关系，请将鼠标悬停在资源图标上，然后选择出现的箭头图标。


## 导入没有 API 名称的资源

若要在 TypeScript 函数存储库的代码中引用资源，该资源必须具有 API 名称。如果资源缺少 API 名称，界面会显示警告。将鼠标悬停在警告标志上可了解更多信息，也可以选择 **添加 API 名称**，轻松配置 API 名称。另外，选择 **了解更多**，可查看有关如何添加 API 名称的文档，其中内容会针对具体资源类型进行相应调整。


## 导入具有值类型依赖项的资源

某些资源依赖[值类型](/docs/foundry/object-link-types/value-types-overview/)来定义与其交互时所用的数据类型，例如函数接口。对于这些资源，其值类型依赖项会自动导入存储库，以便与资源一同使用。

在某些情况下，同时导入多个此类资源可能会导致值类型依赖项冲突。发生这种情况的原因是，不同资源依赖同一个值类型，但所依赖的版本不同。同一值类型的两个版本无法同时导入，这会导致编译错误。侧边栏中会同时显示警告，您可借此查看存在依赖项冲突的资源。


## 基于文件的存储库导入

较新版本的 TypeScript v1 模板使用检入存储库的 `resources.json` 文件来维护存储库导入项的当前状态。这样即可获得完整的 Git 语义支持，能够审查导入项的更改、为其创建分支并回退更改。资源导入侧边栏会通过自动将条目插入 `resources.json` 文件来帮助你更新该文件。

如果 `resources.json` 文件处于无效状态，侧边栏中会出现警告，提示你无法处理该文件。如果遇到此错误，请确保文件中包含一个具有以下数据的 JSON 对象：

| 字段                   | 类型                                        |
|----------------------|---------------------------------------------|
| `objectTypes`        | `{ rid: string }` 的数组                  |
| `linkTypes`          | `{ rid: string }` 的数组                  |
| `sources`            | `{ rid: string }` 的数组                  |
| `functions`          | `{ rid: string, version: string }` 的数组 |
| `valueTypes`         | `{ rid: string, version: string }` 的数组 |
| `functionInterfaces` | `{ rid: string, version: string }` 的数组 |
| `_comment`           | 字符串                                      |
| `version`\         | 整数                                     |

`resources.json` `version` 字段用于表示 `resources.json` 文件的版本和格式。目前仅支持 `version: 1`。`version: 0` 用于指示您的仓库必须从原有的仓库级导入工作流迁移。当创建包含 `version: 0` 的提交时，系统会自动应用补丁来处理此迁移。

由于 `resources.json` 文件已提交到您的仓库，您可以查看提交历史，并利用历史记录将该文件回退到正常运行状态。

## 启用资源类型

默认情况下，您的仓库中可能尚未启用某些资源类型。启用的资源类型由您的 `functions.json` 文件决定。以下是典型默认 `functions.json` 文件的内容。

```json
{
  "useOntologyApiNames" : true,
  "enableModelFunctions" : false,
  "enableModelGraphFunctions" : false,
  "enableDiscoverImproperOntologyAccess": false,
  "enableQueries": false,
  "enableModelMetadata": false,
  "useDeploymentApiNames": true,
  "enableVectorProperties": true,
  "enableTimeSeriesProperties": false,
  "enableExternalSystems": false,
  "enableMediaReferenceProperties": false
}
```

如果导入资源时未在 `functions.json` 文件中启用相应标志，仓库中的检查可能会失败。若要使用导入的实时部署，请将 `enableModelFunctions` 设置为 true。若要使用导入的源，请将 `enableExternalSystems` 设置为 true。
