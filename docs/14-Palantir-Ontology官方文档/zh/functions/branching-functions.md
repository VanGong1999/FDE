<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/branching-functions/
  原文标题: Documentation | Functions > Branching functions
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 分支函数

你可以在全局分支上开发、发布和使用函数。目前支持 TypeScript v1、TypeScript v2、Python、AIP 逻辑，以及面向直接模型部署的模型函数。

## 开发函数

在全局分支上开发函数前，请确保你的仓库满足以下要求。

* 要对 TypeScript v1 使用全局分支化，请将 `functions-typescript` 子模板升级到 `0.903.0` 或更高版本。
* 要对 TypeScript v2 使用全局分支化，请将 `typescript-functions` 父模板升级到 `0.1299.0` 或更高版本，并启用[本地本体 SDK](/docs/foundry/functions/local-sdks/)]。
* 要对 Python 使用全局分支化，请将 `python-functions` 父模板升级到 `0.724.0` 或更高版本，并启用本地本体 SDK。

有关具体说明，请参阅[仓库升级文档](/docs/foundry/code-repositories/repository-upgrades/#manual-branch-upgrade)]。

你可以开发依赖全局分支上资源变更的函数，例如依赖新建或修改的本体实体。


准备好后，使用**版本目标**发布函数——即全局分支合并时发布到 `main` 的稳定版本。在分支上开发期间，函数将以不稳定的预览版本形式发布。


成功在分支上发布函数后，即可在 Workshop、AIP 逻辑和由函数支持的操作中使用该分支上的新函数版本。此函数版本带有 `Branched pre-release` 标签。在你的分支上发布的函数无法从其他分支访问，包括 `main`。



:::callout{theme="warning"}
目前，TypeScript v1、TypeScript v2 或 Python 仓库中的函数尚无法依赖查询函数的分支版本。
:::

随着你在分支上继续开发，你可以继续将函数版本发布到同一个版本目标。只要版本目标保持不变，任何使用该函数的资源都会自动拉取最新发布的版本。这样每次发布后都无需手动更新函数引用，即可快速迭代。

如果分支上的版本目标发生变化，你必须将所有依赖该函数、且此前在分支上使用旧版本的依赖项更新为使用新的版本目标。这也会作为一项[检查](/docs/foundry/global-branching/core-concepts/#checks)]显示。

## 直接模型部署函数

当你在全局分支上为直接模型部署发布[模型函数](/docs/foundry/functions/functions-on-models/)]时，Foundry 会创建一个分支本地函数版本，其版本后缀格式为 `-branch-YYYYMMDD-HHMMSS`。要查看此版本，请打开[模型](/docs/foundry/model-integration/models/)]，然后依次选择**实时部署**和**概览**。该版本显示在**函数**部分。你可以在同一全局分支上受支持的应用中使用此函数版本，但无法从 `main` 或其他分支使用。

Foundry 仅支持全局分支上的分支本地模型函数版本。未与全局分支关联的模型分支无法发布分支本地函数版本。

您可以一起审查并合并直接模型部署配置和模型函数。提案合并时，Foundry 会将所选的分支本地函数配置作为稳定函数版本发布到 `main`。如果目标稳定版本已发布到 `main`，请在合并前对部署配置进行变基。

有关添加、审查、变基和合并直接模型部署配置的说明，请参阅 [对直接模型部署进行分支化](/docs/foundry/manage-models/branching-direct-model-deployments/)。

## 冲突解决与函数变基

在分支上开发时，您不会自动收到发布到 `main` 的较新函数版本。这样可以防止主分支的开发工作干扰您的分支工作。如果 `main` 上有较新版本，您会在函数版本选择器和本体管理器中看到通知。然后，您可以对函数版本进行变基，以拉取来自 `main` 的所有较新版本。


如果在开发期间，您的版本目标被发布到 `main`，则必须在合并前选择新的版本目标。完成后，更新所有依赖项以使用新的版本目标。

## 合并

合并全局分支时，已修改的函数将使用稳定版本目标发布到 `main`。使用在您的分支上发布的版本的资源，将自动开始使用作为合并的一部分发布到 `main` 的新稳定版本。

:::callout{theme="warning"}
Foundry 仅将您的版本目标合并到 `main`，不会合并分支上发布的其他版本。分支合并后，这些版本将不会存在于 `main` 上。
:::
