<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/version-range-dependencies-for-functions/
  原文标题: Documentation | Function consumption > Version range dependencies
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 函数的版本范围依赖项

Workshop（低代码应用构建器）、Actions 和 Automate 既可以依赖固定版本的函数，也可以依赖版本范围。版本范围支持运行时自动升级，能够减少开发工作量，并让[已部署的函数](/docs/foundry/functions/functions-deployed/)在不停机的情况下完成升级。

虽然版本范围依赖项是一项强大的功能，但它也伴随着一定风险（例如，[Actions 特有的权限管理影响](#permissions-and-provenance-in-actions)）。本文档介绍版本范围解析背后的机制，帮助您更好地理解这些风险，并据此判断版本范围依赖项是否适合您的应用程序。

本文档默认您已了解向后兼容性和语义化版本（Semantic Versioning）等主题。如果您不熟悉这些主题，请查阅我们的[函数版本管理文档](/docs/foundry/functions/functions-versioning/)。

您还应熟悉[语义化版本规范 ↗](https://semver.org/#spec-item-11)中定义的版本优先级规则。换言之，给定两个不同的版本，您应该能够判断哪个版本的优先级较低。例如，`1.0.0-rc.1` < `1.0.0` < `1.0.1` < `1.1.0` < `2.0.0`。

## 版本范围

在最简单的形式下，版本范围是一组版本不等式；如果某个版本满足其中的所有不等式，就称该版本“满足”该范围。例如，版本 `1.2.0` 满足范围 `>=1.0.0 <2.0.0`。

在内部，函数版本范围的语义采用自 NPM——JavaScript 生态系统中一款流行的包管理器。请查阅[NPM 关于版本范围的文档 ↗](https://docs.npmjs.com/cli/v6/using-npm/semver#ranges)，以了解严格的定义。

目前，Workshop 和 Actions 等应用程序仅允许使用由向后兼容版本（即次版本或补丁版本升级）组成的版本范围。NPM 中与这种向后兼容范围等效的是[插入符范围 ↗](https://docs.npmjs.com/cli/v6/using-npm/semver#caret-ranges-123-025-004)。

## 版本范围解析

除已部署的函数外，当您以版本范围依赖某个函数时，将在执行过程中于运行时选择一个满足该范围的具体版本。具体而言，最终会选取满足条件的*最大*版本（选取新发布的版本可能需要几分钟时间）。

### 已部署的函数

对于已部署的函数，如果当前已部署版本满足该范围，则会直接解析为该具体版本。如果已部署版本不满足该范围，将返回错误。

## 风险

尽管函数开发者会按照语义化版本规范和通用最佳实践进行开发，但在非主版本发布中仍有可能意外引入破坏性变更。函数发布者可以通过[将稳定版本标签限制在受保护分支](/docs/foundry/code-repositories/branch-settings/#restrict-stable-version-tags)来降低这一风险；这一限制要求在发布稳定版本之前进行代码审查，因为下游应用程序可能会自动选用该稳定版本。

如果您的应用程序在升级时引入了破坏性变更，可能会引发各种问题，例如运行时失败或意外行为。

发现破坏性变更后，您应立即联系该函数的开发者，以便其[发布修复版本](/docs/foundry/functions/functions-versioning/#accidentally-releasing-a-backward-incompatible-change-as-a-patch-or-minor-version)；与此同时，您应将函数依赖项固定到最后一个正常工作的版本。

:::callout{theme="warning"}
已部署的函数依赖项是一个例外：如果您的应用程序对正常运行时间有严格要求，且无法容忍任何破坏性变更，则应使用固定版本依赖项。
:::

### 操作中的权限与溯源

在[基于函数的操作](/docs/foundry/action-types/function-actions-overview/)中使用函数版本范围时，需要注意权限与溯源方面的重要事项，因为这些因素可能影响操作的行为。有关这些影响的更多信息，请参阅关于[自动升级](/docs/foundry/action-types/function-actions-getting-started/#auto-upgrades)的操作文档。
