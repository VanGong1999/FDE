<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/getting-started/
  原文标题: Documentation | Functions > Getting started
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 函数入门

在 Foundry 中开始使用函数时，有三种语言选项：TypeScript v1、TypeScript v2 和 Python。有关各语言所支持功能的更多信息，请参阅[语言功能支持](/docs/foundry/functions/language-feature-support/)规范。

尽管每种语言支持的功能集各不相同，但您都可以使用相同的平台基础功能，包括运行、测试和发布函数。本页概述了这些功能，帮助您了解如何使用函数存储库，无论您使用的是哪种语言。

有关使用特定语言入门的更详细说明，请参阅以下教程：

* [TypeScript v1 函数入门](/docs/foundry/functions/typescript-v1-getting-started/)
* [TypeScript v2 函数入门](/docs/foundry/functions/typescript-v2-getting-started/)
* [Python 函数入门](/docs/foundry/functions/python-getting-started/)

请参阅以下各节，了解有关创建和使用函数存储库的一般信息。

## 创建函数存储库

创建函数存储库时，您可以选择最适合自身需求的语言。您可以从任意项目直接初始化函数存储库，方法是选择 **+ 新建 > 存储库**；也可以在 Code Repositories 应用中点击右上角的 **+ 新建存储库**。存储库初始化后，即可添加和运行函数。


有关如何为特定语言创建函数存储库的详细说明，请参阅以下教程章节：

* [创建 TypeScript v1 函数存储库](/docs/foundry/functions/typescript-v1-getting-started/#create-a-typescript-v1-functions-repository)
* [创建 TypeScript v2 函数存储库](/docs/foundry/functions/typescript-v2-getting-started/#create-a-typescript-v2-functions-repository)
* [创建 Python 函数存储库](/docs/foundry/functions/python-getting-started/#create-a-python-functions-repository)

## 开发环境选项

您可以使用相同的界面和工具，在 [VS Code 工作区](/docs/foundry/vs-code/overview/)中编写函数存储库。VS Code 工作区支持实时预览、资源导入、SDK 生成和发布管理。

您可以使用 Code Repositories 或 VS Code 工作区开发函数存储库：

* **[VS Code 工作区](/docs/foundry/vs-code/overview/)（推荐）：** 通过适用于 Visual Studio Code 的 Palantir 扩展，使用实时预览、资源导入、SDK 生成、分支管理、集成终端和函数发布管理。要在 VS Code 工作区中打开函数存储库，请在存储库页面顶部选择 **在 VS Code 中编辑**。
* **Code Repositories：** 使用下文所述基于 Web 的开发环境来开发和管理函数。

[了解如何在 VS Code 中使用函数。](/docs/foundry/functions/navigating-vscode/)

## 在实时预览中测试

函数实时预览支持您在将函数提交到存储库之前进行测试。将函数添加到存储库后，即可在实时预览中运行该函数。具体操作如下：打开底部工具栏中的 **函数**，选择 **实时预览**。选择函数，填写输入值，然后选择 **运行**以运行该函数。


:::callout{theme="warning"}
实时预览与已发布函数在不同的运行时环境中运行。两者的差异包括 CPU 资源、可用内存，以及函数在超时前可运行的时长。 <br><br>
[管理已发布函数的运行时环境。](/docs/foundry/functions/manage-functions/)
:::

在右上角选择 **提交**，将更改提交到仓库的 `master` 分支。

## 发布函数

提交工作后，您会看到 **标记版本** 选项。这会将仓库中的所有函数发布到函数注册表，[使其可在整个平台中访问](/docs/foundry/functions/use-functions/)。


选择 **标记版本**，基于 `master` 分支标记一个发布版本。根据更改范围设置标记名称，然后选择 **标记并发布**。


要在函数标记和发布过程中查看进度，请选择 **查看** 弹出菜单，或导航至 **标签** 选项卡。**步骤 2：发布** 完成后，选择已发布的函数，即可在函数注册表中查看它们。

:::callout{theme="warning"}
在权限传播期间，函数可能暂时无法在 Workshop（低代码应用构建器）或函数注册表中按名称搜索。
:::


## 运行函数

标记的检查通过后，返回 Code Repositories 中的 **代码** 选项卡，并从底部工具栏中选择 **函数**。您应该会在 **已发布** 部分看到新函数。选择该函数，然后尝试运行新函数：


[进一步了解如何在整个平台中利用函数。](/docs/foundry/functions/use-functions/)
