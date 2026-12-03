<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/local-sdks/
  原文标题: Documentation | TypeScript v2 > Local Ontology SDKs
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 本地本体 SDK

TypeScript v2 和 Python 函数支持**本地本体 SDK**。在这种模式下，OSDK 会根据你的资源导入自动生成，无需手动进行版本管理并作为单独的包安装。这意味着，SDK 类型始终会与最新的资源导入保持同步。本地 SDK 是完整支持[全局分支化](/docs/foundry/global-branching/overview/)]的必要条件。

## 设置新的本地 SDK

如果这是你首次为仓库创建本地 SDK，请按照以下步骤操作：

1. 在 Code Repositories 或 VS Code 中打开 **Resources** 侧面板。
2. 从面板右下角选择 **Select**。代码编辑器中将打开一个 **Modify Import Resources** 标签页。
3. 从下拉菜单中选择可用的本体。
4. 从侧面板中选择要导入的对象类型、链接类型、接口类型及其他实体。


每当你从本体中添加实体，SDK 都会自动更新至新版本，并在你的仓库中生成代码绑定。随后，你便可以从 SDK 包中导入本体实体，并在函数签名中使用这些实体。为函数版本打标签时，SDK 会在 CI 中生成并与该函数版本一同打包，且反映打标签时本体的状态。

## 从命令行生成 SDK

如果你不使用 VS Code，可以使用 `./rune` 命令行工具生成和重新生成本地 SDK。首先，请准备开发环境：

```bash
./rune env prepare
```

首次生成 SDK 时，请提供包名称：

```bash
./rune sdk generate --sdk-package-name ontology
```

包名称决定代码中本体实体的导入路径（例如，`import { MyObjectType } from "@ontology/sdk"`）。你可以选择任意包名称，但 `ontology` 是默认约定。

更改资源导入后，重新生成 SDK：

```bash
./rune sdk generate
```

如果仓库中缺少 `./rune`，请运行 `.palantir-scripts/install-rune` 进行安装。

## 将现有仓库迁移到本地 SDK

要将仓库从独立 SDK 迁移到本地 SDK：

1. 在仓库中找到 `functions.json` 文件，然后将 `useSdkSidebar` 设置为 `false`。

2. 转到 **Resources** 侧面板。选择顶部的 **Migrate** 以生成本地 SDK，并提交自动生成的更改。对于 TypeScript v2，这会更新 `package.json` 和 `package-lock.json` 文件。对于 Python，这会更新 `meta.yaml` 和 `hawk.lock` 文件。
