<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/typescript-v1-getting-started/
  原文标题: Documentation | TypeScript v1 > Getting started
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# TypeScript v1 函数入门

:::callout{theme="success"}
以下文档专适用于 TypeScript v1 函数。如需了解本页面的 TypeScript v2 版本，请参阅[TypeScript v2 函数入门](/docs/foundry/functions/typescript-v2-getting-started/)]。若需[更强大的功能](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)]，包括对本体 SDK 和可配置资源请求的支持，我们建议[迁移到 TypeScript v2](/docs/foundry/functions/typescript-v2-migration/)]。
:::

## 创建 TypeScript v1 函数存储库

导航至所选项目，选择 **+ New > Repository**，创建新的代码存储库。选择 TypeScript 函数模板来初始化存储库。


存储库创建完成后，进入 `functions-typescript/src/index.ts` 文件。

## 编写函数

此存储库中的函数必须在 TypeScript 类中定义，并且必须从 `functions-typescript/src/index.ts` 文件导出该类。您可以在 `index.ts` 中预填充的示例中编写函数，也可以创建新文件。如果创建新文件，请确保从 `index.ts` 导出该类。

下面是基本示例：

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";

export class ExampleFunctions {

    @Function()
    public addIntegers(a: Integer, b: Integer): Integer {
         return a + b;
    }
}
```

如果上述代码位于名为 `exampleFunctions.ts` 的文件中，则必须从 index 文件导出该类，如下所示：

```typescript tab="TypeScript v1"
// in functions-typescript/src/index.ts

export * from "./relative/path/to/exampleFunctions";
```

## 在实时预览中测试

添加新函数后，即可在 Functions 助手中运行它。打开 **Functions** 助手并选择 **Live Preview**。选择 `range` 函数，输入值，然后选择 **Run** 运行代码。


选择右上角的 **Commit**，将更改提交到存储库的 `master` 分支。

## 发布函数

提交工作后，将看到 **Tag version** 选项。该操作会发布存储库中的所有函数。


选择 **Tag version**，以 `master` 分支为基础创建发布标记。根据更改范围设置标记名称，然后选择 **Tag and release**。


要查看函数标记和发布的进度，请选择 **View** 弹出菜单或转到 **Tags** 标签页。**Step 2: Release** 完成后，选择已发布的函数，即可在函数注册表中查看它们。

:::callout{theme="warning"}
在权限传播期间，函数可能无法立即在 Workshop（低代码应用构建器）或函数注册表中按名称搜索到。
:::


## 使用新函数

标签检查通过后，返回 **Code Repositories** 中的 **Code** 标签页，然后选择 **Functions** 助手。现在，您应当能在 **Published** 部分下看到新的 `range` 函数。选择并运行该函数。


### 后续步骤

在本教程中，您学习了如何使用 Code Repositories 编写、发布和测试存储库中的 TypeScript v1 函数。接下来，我们建议您学习如何编写[对象上的函数](/docs/foundry/functions/foo-getting-started/)。
