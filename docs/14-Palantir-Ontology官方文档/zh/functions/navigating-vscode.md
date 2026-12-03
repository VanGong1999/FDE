<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/navigating-vscode/
  原文标题: Documentation | Functions > Navigating VS Code
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 在 VS Code 中导航

您可以将 [VS Code 工作区](/docs/foundry/vs-code/overview/)与 [Palantir extension for Visual Studio Code](/docs/foundry/palantir-extension-for-visual-studio-code/overview/)配合使用，在不离开编辑器的情况下导入资源、预览函数、管理分支、提交和发布更改、升级仓库以及使用本地开发工具。

## 将资源导入函数仓库

在函数中使用 Foundry 资源之前，请先将它们导入仓库。

### 导入本体和平台资源

1. 在 VS Code 活动栏中选择向下箭头所示的 **资源导入**图标。
2. 在 **资源**面板中，根据要导入的资源选择 **本体 SDK** 或 **平台**选项卡。
3. 选择 **添加**，然后选择一种资源类型，例如对象类型、接口、操作或查询函数。要导入源，请按照[导入源](#import-a-source)中的步骤操作。
4. 找到并选择要使用的资源，然后确认选择。
5. 在代码中引用该资源之前，请等待代码生成和依赖项安装完成。


要获取最新的可用资源类型，请确保通过[仓库升级](/docs/foundry/code-repositories/repository-upgrades/)将仓库更新至最新版本。有关[导入本体类型](/docs/foundry/functions/ontology-imports/)的更多信息，请参阅相关文档。

### 导入源

导入源之前，需要对其进行额外配置。在数据连接中，打开该源的 **连接设置**部分，然后[启用导出](/docs/foundry/data-connection/export-overview/#enable-exports-for-source)并允许[将源导入代码仓库](/docs/foundry/data-connection/external-transforms/#prerequisite-import-a-source-into-code)。

配置源后，即可在仓库中使用它。在 VS Code 的 **资源导入**面板中，选择 **添加 > 源**以打开选择对话框。该对话框仅允许您搜索并选择已启用用于当前仓库的源。如果在该对话框中未找到所需的源，请点击页脚的 **外部系统**链接。该链接会打开仓库设置，您可以在其中配置已启用用于该仓库的源。


1. 将源添加到仓库后，返回 VS Code 工作区，在 **修改资源导入**对话框中选择 **重新加载结果**。
2. 添加要使用的源。它会出现在 **资源导入**侧面板中，您可以在其中配置其别名。
3. 通过别名引用源，即可在函数中使用它。有关[源别名](/docs/foundry/functions/source-aliases/)的更多信息，请参阅相关文档。

有关[从函数发起 API 调用](/docs/foundry/functions/api-calls/)和[使用 Webhook](/docs/foundry/functions/webhooks/)的更多信息，请参阅相关文档。

## 使用 Palantir 扩展进行开发和发布

在活动栏中选择 Palantir 图标以打开 Palantir 面板——该面板提供分支、预览、提交、发布和仓库管理操作。


### 创建或切换分支

开始编辑之前，使用 **分支**部分创建或切换分支：

1. 选择 **Code** 或 **Global** 标签页。
   * **Code** 分支是代码存储库中变更所基于的底层 Git 分支。
   * **Global** 分支可以包含跨多个受支持的 Foundry 应用程序和资源的相关更改。
2. 选择创建分支图标，该图标形似一个带加号的分支。
3. 为新分支输入名称，然后确认并创建。

全局分支支持取决于函数语言和存储库配置。了解有关 [VS Code 中的分支](/docs/foundry/vs-code/global-branching/)、[Code Repositories 中的分支选项](/docs/foundry/code-repositories/navigation/#branch-options)，以及[在全局分支上开发和发布函数](/docs/foundry/functions/branching-functions/)的更多信息。

### 预览函数

1. 在 Palantir 面板中，选择 **Function preview**。
2. 选择一个函数并填写输入，然后点击运行，使用所提供的输入值执行代码。
3. 代码执行时，查看输出、日志、编辑等内容。这有助于您调试和测试函数。

如果您在全局分支上开发，预览将基于 Palantir 面板中当前选中的分支运行。了解有关[在实时预览中测试函数](/docs/foundry/functions/getting-started/#test-in-live-preview)的更多信息。

### 提交、提出和标记更改

当预览和测试均成功后：

1. 在 **Changes** 部分选择 **Commit**，审阅已更改的文件，并输入描述性的提交消息。
2. 如果您的工作在合并前需要经过代码审查，请选择 **Propose changes**。
3. 选择 **Tag version**，以选择版本并发布所选分支中的函数。

:::callout{theme="warning"}
打标签会发布存储库中的所有函数，而不仅是您最近编辑过的函数。
:::

了解有关 [发布函数](/docs/foundry/functions/getting-started/#publish-your-functions)和[函数版本管理](/docs/foundry/functions/functions-versioning/)的更多信息。

### 升级存储库

在 **Changes** 部分选择 **Upgrade**，即可开始升级存储库。审阅系统生成的更改，再次运行测试和函数预览，然后提交此次升级。了解有关[自动和手动存储库升级](/docs/foundry/code-repositories/repository-upgrades/)的更多信息。

## VS Code 的提示和技巧

以下各节介绍可选的 VS Code 功能和快捷键，可加快函数开发速度。

### 在函数项目中运行 npm 命令

打开集成终端并切换到 `functions-typescript` 目录，该目录包含函数项目的 `package.json` 文件。TypeScript v1 和 TypeScript v2 函数存储库使用相同的路径：

```bash
cd functions-typescript
npm test
```

运行 `npm run` 可列出当前项目中可用的脚本。有关随附测试框架的更多信息，请参阅 [函数单元测试](/docs/foundry/functions/unit-test-getting-started/)。

### 保存时格式化

打开 **Settings**，搜索 `format on save`，并启用 **Editor: Format On Save**。按 `Cmd+S` (macOS) 或 `Ctrl+S` (Windows/Linux) 可保存当前文件并运行所配置的格式化程序。您也可以从命令面板运行 **Format Document**。

了解有关 [VS Code 中的格式化 ↗](https://code.visualstudio.com/docs/editing/codebasics#_formatting) 的更多信息。

### 使用 AI 开发工具

Palantir MCP 默认集成到 VS Code 工作区中，并为 TypeScript 函数存储库提供上下文工具，使 Continue 扩展能够引用您的函数代码、已导入的本体资源和 Foundry 上下文。

了解有关 [VS Code 工作区中的 AI 开发工具](/docs/foundry/vs-code/ai-development-tools/)和[Palantir MCP](/docs/foundry/palantir-mcp/overview/)的更多信息。

### 使用内置导航和编辑快捷键

VS Code 包含一些可减少上下文切换的快捷键：

| 操作 | macOS | Windows/Linux |
| --- | --- | --- |
| 打开命令面板 | `Cmd+Shift+P` | `Ctrl+Shift+P` |
| 快速打开文件 | `Cmd+P` | `Ctrl+P` |
| 在整个仓库中搜索 | `Cmd+Shift+F` | `Ctrl+Shift+F` |
| 转到当前文件中的符号 | `Cmd+Shift+O` | `Ctrl+Shift+O` |
| 转到符号的定义位置 | `F12` | `F12` |
| 查找对符号的引用 | `Shift+F12` | `Shift+F12` |
| 重命名符号并更新其引用 | `F2` | `F2` |
| 显示可用的快速修复 | `Cmd+.` | `Ctrl+.` |

在快速打开中，在文件名后添加冒号和行号，例如 `myFunction.ts:42`，即可直接跳转到该行。你也可以在选择位置时按住 `Option` (macOS) 或 `Alt` (Windows/Linux)，添加多个光标并同时编辑重复代码。查看[默认 VS Code 键盘快捷键 ↗](https://code.visualstudio.com/docs/reference/default-keybindings)以获取完整列表。
