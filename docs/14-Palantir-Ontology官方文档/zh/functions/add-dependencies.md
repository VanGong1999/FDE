<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/add-dependencies/
  原文标题: Documentation | TypeScript v1 > Add NPM dependencies
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 添加 npm 依赖项

:::callout{theme="success"}
以下文档专门适用于 TypeScript v1 函数。如需[更强大的能力](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)，包括对本体 SDK 和可配置资源请求的支持，我们建议[迁移到 TypeScript v2](/docs/foundry/functions/typescript-v2-migration/)。
:::

函数仓库使用 [npm ↗](https://www.npmjs.com/) 管理依赖项，其中包括用于基于 Foundry 本体生成代码以及发现代码中函数的软件包。您可以使用 `npm` 将外部依赖项安装到仓库中，使用标准软件包来实现以下用途，例如处理数字和日期、执行统计计算或处理 XML 等数据格式。

函数运行时仅支持纯 JavaScript 库——不支持任何依赖 NodeJS 运行时并进行系统调用的软件包。

## 启用从公共 npm 注册表获取依赖项

默认情况下，函数仓库不会从公共 npm 注册表获取软件包。

如果您的仓库尚未从公共 npm 注册表获取依赖项，当您在 Code Repositories 中打开 `package.json` 文件时，会显示一个用于启用此功能的横幅通知。


## 在 Code Repositories 中添加依赖项

您可以使用 **Code Repositories** 中的库侧边栏向函数仓库添加软件包。搜索所需软件包，然后选择一项结果，即可查看最新版本等详细信息。搜索结果包括来自 Foundry 和 <https://npmjs.com> 的软件包。


选择要将该软件包添加到 `package.json` 文件中的 `dependencies` 还是 `devDependencies`。选择 **添加并安装库**，即可将该软件包添加到您的仓库。


如果该软件包的源仓库尚未配置为后备仓库，系统会弹出对话框，提示您导入额外的资源。**添加并安装库** 按钮会自动将该软件包及其依赖项导入函数仓库，并更新您的 `package.json` 和 `package-lock.json`。

当前运行的安装任务完成后，该软件包即可在仓库中使用。

如果您使用的 `typescript-functions` 模板版本低于 0.520.0，则无法通过任务运行器进行安装。在这种情况下，请提交更新后的 `package.json` 文件，确保检查成功通过，然后重启 Code Assist，使新软件包可用。

## 手动添加依赖项

您可以通过修改 Code Repositories 中的 `package.json` 文件来手动添加软件包。如果需要安装特定版本的软件包，此方法会非常方便。打开 `package.json`，添加依赖项并从 <https://npmjs.com> 中选择相应版本，然后选择 **提交**。确认检查成功通过后，请重启 Code Assist，使新软件包可用。


下面是手动将 `d3-array` 软件包添加到仓库中 `package.json` 文件的示例：

```typescript
  "dependencies": {
    ...
    "d3-array": "^2.3.1"
  },
  "devDependencies": {
    ...
    "@types/d3-array": "^2.0.0"
  }
```
