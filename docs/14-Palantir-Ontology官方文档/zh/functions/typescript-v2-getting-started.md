<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/typescript-v2-getting-started/
  原文标题: Documentation | TypeScript v2 > Getting started
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# TypeScript v2 函数入门

TypeScript v2 使用户能够利用若干项关键的[相较于 TypeScript v1 的改进](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)，包括 Node.js 运行时和对 OSDK 的一等支持。请查看以下章节以快速入门。

## 创建 TypeScript v2 函数代码仓库

进入您选择的项目，选择 **+ 新建 > 代码仓库** 以创建新的代码仓库。选择 TypeScript v2 函数模板来初始化仓库。


代码仓库创建完成后，导航至 `typescript-functions/src/functions/helloWorld.ts` 文件。

在将本体类型导入函数之前，请通过 **资源导入** 侧边栏添加对象类型和链接类型，然后生成并安装本体 SDK。有关这些步骤，请参阅[生成本体 SDK](/docs/foundry/functions/typescript-v2-migration/#generate-the-ontology-sdk)。

## 编写函数

要编写新函数，请在仓库的 `typescript-functions/src/functions` 目录中新建文件，并为其指定一个描述性名称，例如 `helloWorld.ts`。使用 `export default` 编写函数，以便 Foundry 检测到该函数。

```typescript tab="TypeScript v2"
export default function helloWorld(): string {
    return "Hello World!";
}
```

要将函数发布到 Foundry，必须满足以下条件：

1. 在 `typescript-functions/src/functions` 目录中的 `.ts` 文件中定义函数。在此目录中，您还可以将相关函数归组到子目录中。
2. 文件名必须与函数名匹配。要发布名为 `myFunction` 的函数，必须在 `typescript-functions/src/functions` 目录中名为 `myFunction.ts` 的文件中定义该函数。
3. TypeScript 函数必须是该文件的默认导出。
4. 函数的输入和输出类型必须符合受支持的函数类型，详见[类型参考](/docs/foundry/functions/types-reference/)。

函数的文件路径用于唯一标识从该文件发布的函数，因此更改文件路径将导致发布一个新的函数。

## 在实时预览中测试

要在实时预览中测试函数，请打开 **函数** 辅助面板并选择 **实时预览**。选择您的函数，然后选择 **运行** 以执行。


## 提交并发布函数

选择窗口右上角的 **提交**，将更改提交到仓库的 `master` 分支。要查看函数的检查项，请打开页面顶部的 **检查** 选项卡。提交后，您应该会看到一项正在运行的检查。


提交工作后，您会看到 **标记版本** 选项。该选项将发布仓库中的所有函数。


选择 **标记版本**，以 `master` 分支为基础标记发布版本。根据更改的范围设置标签名称，然后选择 **标记并发布**。


要查看函数标记和发布的进度，请选择 **查看** 弹出菜单，或导航至 **标签** 选项卡。完成 **步骤 2：发布** 后，选择已发布的函数，即可在函数注册表中查看它们。

:::callout{theme="warning"}
在权限传播完成前，函数可能无法立即在 Workshop 或函数注册表中按名称搜索。
:::


## 使用新函数

在你创建的标签通过检查后，返回 **Code Repositories** 中的 **Code** 选项卡，然后选择 **Functions** 辅助工具。现在，你可以在 **Published** 部分看到你的函数。选择该函数并运行新函数：


## 后续步骤

创建并发布基本函数后，请探索以下功能：

* **本体 SDK：** 若要查询或编辑本体对象，请先导入所需的对象类型和链接类型，然后 [生成并安装本体 SDK](/docs/foundry/functions/typescript-v2-migration/#generate-the-ontology-sdk)。
* **本体编辑：** 了解如何在函数中 [创建、更新和删除对象](/docs/foundry/functions/typescript-v2-ontology-edits/)。
* **暂存写入 \[Beta]：** 对于需要写后读保证或嵌套函数调用的编辑函数，请参阅 [暂存写入](/docs/foundry/functions/typescript-v2-staged-writes/)。
