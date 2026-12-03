# Palantir Foundry 本体论文档（中文版）

本目录是 [Palantir Foundry 官方文档](https://www.palantir.com/docs/foundry/ontology/overview/) 中与**本体（Ontology）**和 **AI FDE（AI 前置部署工程师）**相关的 **433 个页面**的中文翻译，覆盖「Ontology building（本体构建）」一级栏目下的全部子栏目。

## 目录结构

| 路径 | 说明 |
|---|---|
| `zh/<栏目>/` | 中文译文，按官方栏目分目录，文件名与官方 URL 结构一一对应 |
| `en/<栏目>/` | 抓取到的英文原文 Markdown，用于逐段核对 |
| `GLOSSARY.md` | 术语对照表，译文统一按此表用词 |
| `Palantir-Foundry-Ontology-中文全集.md` | 全部页面合并成一个文件，便于全文检索 |
| `tools/` | 抓取、翻译、图片下载与校验脚本，可复现整个流程 |

## 翻译说明

- 由 `MiniMax-M3.1-Flash` / `MiniMax-M2.7-highspeed`（Anthropic 兼容 API）批量翻译，逐页保留原文的标题层级、列表、表格列数、代码块与链接结构
- 代码块、行内代码、API 名、类型名、参数名（如 `ObjectType`、`OntologyClient`）保留英文原样
- 每篇译文开头有一行 HTML 注释，记录原文链接、原文标题与所属栏目
- 术语以 `GLOSSARY.md` 为准，全文统一
- 官方文档另有官方中文版（`palantir.com/docs/zh/foundry/...`），本译文为独立翻译，措辞可能与官方版本略有差异

## 栏目导航

### 操作类型 / Action Types（40 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [操作类型](zh/action-types/action-types.md) | [EN](https://www.palantir.com/docs/foundry/action-types/) |
| 2 | [操作日志](zh/action-types/action-log.md) | [EN](https://www.palantir.com/docs/foundry/action-types/action-log/) |
| 3 | [操作指标](zh/action-types/action-metrics.md) | [EN](https://www.palantir.com/docs/foundry/action-types/action-metrics/) |
| 4 | [回退或撤销操作](zh/action-types/action-reverts.md) | [EN](https://www.palantir.com/docs/foundry/action-types/action-reverts/) |
| 5 | [接口上的操作](zh/action-types/actions-on-interfaces.md) | [EN](https://www.palantir.com/docs/foundry/action-types/actions-on-interfaces/) |
| 6 | [结构体上的操作](zh/action-types/actions-on-structs.md) | [EN](https://www.palantir.com/docs/foundry/action-types/actions-on-structs/) |
| 7 | [分支操作类型](zh/action-types/branching-action-types.md) | [EN](https://www.palantir.com/docs/foundry/action-types/branching-action-types/) |
| 8 | [配置分区](zh/action-types/configure-sections.md) | [EN](https://www.palantir.com/docs/foundry/action-types/configure-sections/) |
| 9 | [一致性与隔离性](zh/action-types/consistency-guarantees.md) | [EN](https://www.palantir.com/docs/foundry/action-types/consistency-guarantees/) |
| 10 | [调试冲突错误](zh/action-types/debug-conflict-errors.md) | [EN](https://www.palantir.com/docs/foundry/action-types/debug-conflict-errors/) |
| 11 | [对象下拉菜单的安全注意事项](zh/action-types/dropdown-security.md) | [EN](https://www.palantir.com/docs/foundry/action-types/dropdown-security/) |
| 12 | [探索其他操作类型](zh/action-types/explore-action-types.md) | [EN](https://www.palantir.com/docs/foundry/action-types/explore-action-types/) |
| 13 | [批处理执行](zh/action-types/function-actions-batched-execution.md) | [EN](https://www.palantir.com/docs/foundry/action-types/function-actions-batched-execution/) |
| 14 | [入门指南](zh/action-types/function-actions-getting-started.md) | [EN](https://www.palantir.com/docs/foundry/action-types/function-actions-getting-started/) |
| 15 | [基于函数的操作](zh/action-types/function-actions-overview.md) | [EN](https://www.palantir.com/docs/foundry/action-types/function-actions-overview/) |
| 16 | [快速入门](zh/action-types/getting-started.md) | [EN](https://www.palantir.com/docs/foundry/action-types/getting-started/) |
| 17 | [内联编辑](zh/action-types/inline-edits.md) | [EN](https://www.palantir.com/docs/foundry/action-types/inline-edits/) |
| 18 | [将操作类型添加到 Marketplace 产品](zh/action-types/marketplace-action-types.md) | [EN](https://www.palantir.com/docs/foundry/action-types/marketplace-action-types/) |
| 19 | [操作监控](zh/action-types/monitoring.md) | [EN](https://www.palantir.com/docs/foundry/action-types/monitoring/) |
| 20 | [通知](zh/action-types/notifications.md) | [EN](https://www.palantir.com/docs/foundry/action-types/notifications/) |
| 21 | [操作类型](zh/action-types/overview.md) | [EN](https://www.palantir.com/docs/foundry/action-types/overview/) |
| 22 | [参数](zh/action-types/parameter-overview.md) | [EN](https://www.palantir.com/docs/foundry/action-types/parameter-overview/) |
| 23 | [参数配置的性能注意事项](zh/action-types/parameter-performance-considerations.md) | [EN](https://www.palantir.com/docs/foundry/action-types/parameter-performance-considerations/) |
| 24 | [设置参数默认值](zh/action-types/parameters-default-value.md) | [EN](https://www.palantir.com/docs/foundry/action-types/parameters-default-value/) |
| 25 | [筛选参数下拉菜单中的结果](zh/action-types/parameters-filter.md) | [EN](https://www.palantir.com/docs/foundry/action-types/parameters-filter/) |
| 26 | [覆盖规则](zh/action-types/parameters-override.md) | [EN](https://www.palantir.com/docs/foundry/action-types/parameters-override/) |
| 27 | [权限](zh/action-types/permissions.md) | [EN](https://www.palantir.com/docs/foundry/action-types/permissions/) |
| 28 | [读取和写入授权](zh/action-types/read-write-authorizations.md) | [EN](https://www.palantir.com/docs/foundry/action-types/read-write-authorizations/) |
| 29 | [规则](zh/action-types/rules.md) | [EN](https://www.palantir.com/docs/foundry/action-types/rules/) |
| 30 | [规模与属性限制](zh/action-types/scale-property-limits.md) | [EN](https://www.palantir.com/docs/foundry/action-types/scale-property-limits/) |
| 31 | [设置通知](zh/action-types/set-up-notification.md) | [EN](https://www.palantir.com/docs/foundry/action-types/set-up-notification/) |
| 32 | [设置 Webhook](zh/action-types/set-up-webhook.md) | [EN](https://www.palantir.com/docs/foundry/action-types/set-up-webhook/) |
| 33 | [副作用](zh/action-types/side-effects-overview.md) | [EN](https://www.palantir.com/docs/foundry/action-types/side-effects-overview/) |
| 34 | [提交条件](zh/action-types/submission-criteria.md) | [EN](https://www.palantir.com/docs/foundry/action-types/submission-criteria/) |
| 35 | [测试运行](zh/action-types/test-run.md) | [EN](https://www.palantir.com/docs/foundry/action-types/test-run/) |
| 36 | [触发计划构建](zh/action-types/trigger-schedule-build.md) | [EN](https://www.palantir.com/docs/foundry/action-types/trigger-schedule-build/) |
| 37 | [上传附件](zh/action-types/upload-attachments.md) | [EN](https://www.palantir.com/docs/foundry/action-types/upload-attachments/) |
| 38 | [上传媒体](zh/action-types/upload-media.md) | [EN](https://www.palantir.com/docs/foundry/action-types/upload-media/) |
| 39 | [在平台中使用操作](zh/action-types/use-actions.md) | [EN](https://www.palantir.com/docs/foundry/action-types/use-actions/) |
| 40 | [Webhook](zh/action-types/webhooks.md) | [EN](https://www.palantir.com/docs/foundry/action-types/webhooks/) |

### 动态调度 / Dynamic Scheduling（20 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [动态调度](zh/dynamic-scheduling/dynamic-scheduling.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/) |
| 2 | [小组件配置](zh/dynamic-scheduling/program-scheduling-configuration.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/program-scheduling-configuration/) |
| 3 | [Program Scheduling 组件](zh/dynamic-scheduling/program-scheduling-overview.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/program-scheduling-overview/) |
| 4 | [Scheduling Calendar 小组件](zh/dynamic-scheduling/scheduling-calendar-overview.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-calendar-overview/) |
| 5 | [小组件配置](zh/dynamic-scheduling/scheduling-calendar-widget.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-calendar-widget/) |
| 6 | [核心概念](zh/dynamic-scheduling/scheduling-concepts.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-concepts/) |
| 7 | [拖放](zh/dynamic-scheduling/scheduling-drag-and-drop.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-drag-and-drop/) |
| 8 | [拖动创建](zh/dynamic-scheduling/scheduling-drag-to-create.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-drag-to-create/) |
| 9 | [调度甘特图组件](zh/dynamic-scheduling/scheduling-gantt-chart-widget.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-gantt-chart-widget/) |
| 10 | [入门](zh/dynamic-scheduling/scheduling-getting-started.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-getting-started/) |
| 11 | [内联指标](zh/dynamic-scheduling/scheduling-inline-metrics.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-inline-metrics/) |
| 12 | [本体基元与数据模型配置](zh/dynamic-scheduling/scheduling-ontology-primitives.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-ontology-primitives/) |
| 13 | [动态调度](zh/dynamic-scheduling/scheduling-overview.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-overview/) |
| 14 | [行级交互](zh/dynamic-scheduling/scheduling-row-level-interactions-overview.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-row-level-interactions-overview/) |
| 15 | [在行上触发操作和事件](zh/dynamic-scheduling/scheduling-row-level-triggering-actions-and-events.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-row-level-triggering-actions-and-events/) |
| 16 | [配置计划层级别的交互](zh/dynamic-scheduling/scheduling-schedule-layer-level-interactions.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-schedule-layer-level-interactions/) |
| 17 | [计划层（块）样式](zh/dynamic-scheduling/scheduling-schedule-layer-style.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-schedule-layer-style/) |
| 18 | [搜索函数](zh/dynamic-scheduling/scheduling-search-functions.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-search-functions/) |
| 19 | [建议函数](zh/dynamic-scheduling/scheduling-suggestion-functions.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-suggestion-functions/) |
| 20 | [验证规则](zh/dynamic-scheduling/scheduling-validation-rules.md) | [EN](https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-validation-rules/) |

### Foundry 规则与自动化 / Foundry Rules（28 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [Foundry 规则](zh/foundry-rules/foundry-rules.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/) |
| 2 | [添加自定义属性](zh/foundry-rules/add-a-custom-property.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/add-a-custom-property/) |
| 3 | [编写并运行规则](zh/foundry-rules/author-and-run-a-rule.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/author-and-run-a-rule/) |
| 4 | [故障排查参考](zh/foundry-rules/common-issues.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/common-issues/) |
| 5 | [配置规则操作](zh/foundry-rules/configure-rule-actions.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/configure-rule-actions/) |
| 6 | [配置时间序列](zh/foundry-rules/configure-timeseries-foundry-rules.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/configure-timeseries-foundry-rules/) |
| 7 | [配置转换数据管道](zh/foundry-rules/configure-transforms-pipeline.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/configure-transforms-pipeline/) |
| 8 | [配置工作流](zh/foundry-rules/configure-workflow.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/configure-workflow/) |
| 9 | [配置 Workshop 应用](zh/foundry-rules/configure-workshop-app.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/configure-workshop-app/) |
| 10 | [核心概念](zh/foundry-rules/core-concepts.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/core-concepts/) |
| 11 | [自定义 Foundry Rules](zh/foundry-rules/customization.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/customization/) |
| 12 | [自定义 Foundry 规则数据管道](zh/foundry-rules/customize-foundry-rules-pipeline.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/customize-foundry-rules-pipeline/) |
| 13 | [部署 Foundry 规则](zh/foundry-rules/deploy-foundry-rules.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/deploy-foundry-rules/) |
| 14 | [部署时间序列 Foundry 规则](zh/foundry-rules/deploy-timeseries-foundry-rules.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/deploy-timeseries-foundry-rules/) |
| 15 | [部署工作流](zh/foundry-rules/deploy-workflow.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/deploy-workflow/) |
| 16 | [启用可选功能](zh/foundry-rules/enable-optional-features.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/enable-optional-features/) |
| 17 | [Foundry 规则工作流配置](zh/foundry-rules/foundry-rules-workflow-configuration.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/foundry-rules-workflow-configuration/) |
| 18 | [旧版 Foundry 规则配置（Taurus）](zh/foundry-rules/legacy-foundry-rules-setup-taurus.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/legacy-foundry-rules-setup-taurus/) |
| 19 | [将 Foundry 规则添加到 Marketplace 产品](zh/foundry-rules/marketplace.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/marketplace/) |
| 20 | [迁移到 Foundry 规则](zh/foundry-rules/migrate-to-foundry-rules.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/migrate-to-foundry-rules/) |
| 21 | [对象模型](zh/foundry-rules/object-model.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/object-model/) |
| 22 | [Foundry 规则](zh/foundry-rules/overview.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/overview/) |
| 23 | [允许的输出值和默认值](zh/foundry-rules/permitted-and-default-output-values.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/permitted-and-default-output-values/) |
| 24 | [规则逻辑](zh/foundry-rules/rule-logic.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/rule-logic/) |
| 25 | [编辑规则的权限](zh/foundry-rules/rule-permissions.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/rule-permissions/) |
| 26 | [时间序列规则 \[弃用\]](zh/foundry-rules/timeseries-concepts.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/timeseries-concepts/) |
| 27 | [升级以使用规则操作](zh/foundry-rules/upgrade-to-use-rule-actions.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/upgrade-to-use-rule-actions/) |
| 28 | [Workshop（低代码应用构建器）应用程序](zh/foundry-rules/workshop-application.md) | [EN](https://www.palantir.com/docs/foundry/foundry-rules/workshop-application/) |

### 函数 / Functions（74 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [函数](zh/functions/functions.md) | [EN](https://www.palantir.com/docs/foundry/functions/) |
| 2 | [添加 npm 依赖项](zh/functions/add-dependencies.md) | [EN](https://www.palantir.com/docs/foundry/functions/add-dependencies/) |
| 3 | [从函数发起 API 调用](zh/functions/api-calls.md) | [EN](https://www.palantir.com/docs/foundry/functions/api-calls/) |
| 4 | [API：对象集](zh/functions/api-object-sets.md) | [EN](https://www.palantir.com/docs/foundry/functions/api-object-sets/) |
| 5 | [API：对象与链接](zh/functions/api-objects-links.md) | [EN](https://www.palantir.com/docs/foundry/functions/api-objects-links/) |
| 6 | [本体编辑](zh/functions/api-ontology-edits.md) | [EN](https://www.palantir.com/docs/foundry/functions/api-ontology-edits/) |
| 7 | [附件](zh/functions/attachments.md) | [EN](https://www.palantir.com/docs/foundry/functions/attachments/) |
| 8 | [分支函数](zh/functions/branching-functions.md) | [EN](https://www.palantir.com/docs/foundry/functions/branching-functions/) |
| 9 | [配置通知](zh/functions/configure-notifications.md) | [EN](https://www.palantir.com/docs/foundry/functions/configure-notifications/) |
| 10 | [创建自定义聚合](zh/functions/create-custom-aggregation.md) | [EN](https://www.palantir.com/docs/foundry/functions/create-custom-aggregation/) |
| 11 | [自定义别名](zh/functions/custom-aliases.md) | [EN](https://www.palantir.com/docs/foundry/functions/custom-aliases/) |
| 12 | [调试函数](zh/functions/debug.md) | [EN](https://www.palantir.com/docs/foundry/functions/debug/) |
| 13 | [装饰器](zh/functions/decorators.md) | [EN](https://www.palantir.com/docs/foundry/functions/decorators/) |
| 14 | [为新对象生成唯一 ID](zh/functions/edits-generate-id.md) | [EN](https://www.palantir.com/docs/foundry/functions/edits-generate-id/) |
| 15 | [本体编辑](zh/functions/edits-overview.md) | [EN](https://www.palantir.com/docs/foundry/functions/edits-overview/) |
| 16 | [对象函数入门](zh/functions/foo-getting-started.md) | [EN](https://www.palantir.com/docs/foundry/functions/foo-getting-started/) |
| 17 | [函数接口](zh/functions/function-interfaces.md) | [EN](https://www.palantir.com/docs/foundry/functions/function-interfaces/) |
| 18 | [函数指标](zh/functions/function-metrics.md) | [EN](https://www.palantir.com/docs/foundry/functions/function-metrics/) |
| 19 | [部署函数](zh/functions/functions-deployed.md) | [EN](https://www.palantir.com/docs/foundry/functions/functions-deployed/) |
| 20 | [模型函数](zh/functions/functions-on-models.md) | [EN](https://www.palantir.com/docs/foundry/functions/functions-on-models/) |
| 21 | [对象上的函数（FOO）](zh/functions/functions-on-objects.md) | [EN](https://www.palantir.com/docs/foundry/functions/functions-on-objects/) |
| 22 | [函数设置](zh/functions/functions-settings.md) | [EN](https://www.palantir.com/docs/foundry/functions/functions-settings/) |
| 23 | [函数版本管理](zh/functions/functions-versioning.md) | [EN](https://www.palantir.com/docs/foundry/functions/functions-versioning/) |
| 24 | [函数入门](zh/functions/getting-started.md) | [EN](https://www.palantir.com/docs/foundry/functions/getting-started/) |
| 25 | [函数中的检测与遥测](zh/functions/instrumentation-telemetry.md) | [EN](https://www.palantir.com/docs/foundry/functions/instrumentation-telemetry/) |
| 26 | [按语言划分的功能支持情况](zh/functions/language-feature-support.md) | [EN](https://www.palantir.com/docs/foundry/functions/language-feature-support/) |
| 27 | [函数中的旧版语言模型](zh/functions/language-models-legacy.md) | [EN](https://www.palantir.com/docs/foundry/functions/language-models-legacy/) |
| 28 | [TypeScript v2 和 Python 函数中的语言模型](zh/functions/language-models-python-tsv2.md) | [EN](https://www.palantir.com/docs/foundry/functions/language-models-python-tsv2/) |
| 29 | [TypeScript v1 函数中的语言模型](zh/functions/language-models.md) | [EN](https://www.palantir.com/docs/foundry/functions/language-models/) |
| 30 | [本地本体 SDK](zh/functions/local-sdks.md) | [EN](https://www.palantir.com/docs/foundry/functions/local-sdks/) |
| 31 | [管理已发布的函数](zh/functions/manage-functions.md) | [EN](https://www.palantir.com/docs/foundry/functions/manage-functions/) |
| 32 | [Marketplace 中的函数](zh/functions/marketplace-functions.md) | [EN](https://www.palantir.com/docs/foundry/functions/marketplace-functions/) |
| 33 | [媒体](zh/functions/media.md) | [EN](https://www.palantir.com/docs/foundry/functions/media/) |
| 34 | [模型别名](zh/functions/model-aliases.md) | [EN](https://www.palantir.com/docs/foundry/functions/model-aliases/) |
| 35 | [函数监控](zh/functions/monitoring.md) | [EN](https://www.palantir.com/docs/foundry/functions/monitoring/) |
| 36 | [在 VS Code 中导航](zh/functions/navigating-vscode.md) | [EN](https://www.palantir.com/docs/foundry/functions/navigating-vscode/) |
| 37 | [对象标识符](zh/functions/object-identifiers.md) | [EN](https://www.palantir.com/docs/foundry/functions/object-identifiers/) |
| 38 | [导入对象类型、接口类型和链接类型](zh/functions/ontology-imports.md) | [EN](https://www.palantir.com/docs/foundry/functions/ontology-imports/) |
| 39 | [优化性能](zh/functions/optimize-performance.md) | [EN](https://www.palantir.com/docs/foundry/functions/optimize-performance/) |
| 40 | [函数](zh/functions/overview.md) | [EN](https://www.palantir.com/docs/foundry/functions/overview/) |
| 41 | [权限](zh/functions/permissions.md) | [EN](https://www.palantir.com/docs/foundry/functions/permissions/) |
| 42 | [使用 Foundry 平台 SDK 调用平台 API](zh/functions/platform-sdk.md) | [EN](https://www.palantir.com/docs/foundry/functions/platform-sdk/) |
| 43 | [在 Pipeline Builder 中使用 Python 函数](zh/functions/python-functions-builder.md) | [EN](https://www.palantir.com/docs/foundry/functions/python-functions-builder/) |
| 44 | [创建自定义聚合](zh/functions/python-functions-create-custom-aggregation.md) | [EN](https://www.palantir.com/docs/foundry/functions/python-functions-create-custom-aggregation/) |
| 45 | [本地开发](zh/functions/python-functions-local-development.md) | [EN](https://www.palantir.com/docs/foundry/functions/python-functions-local-development/) |
| 46 | [对象上的函数](zh/functions/python-functions-on-objects.md) | [EN](https://www.palantir.com/docs/foundry/functions/python-functions-on-objects/) |
| 47 | [在 Workshop 中使用 Python 函数](zh/functions/python-functions-workshop.md) | [EN](https://www.palantir.com/docs/foundry/functions/python-functions-workshop/) |
| 48 | [Python 函数入门](zh/functions/python-getting-started.md) | [EN](https://www.palantir.com/docs/foundry/functions/python-getting-started/) |
| 49 | [本体编辑](zh/functions/python-ontology-edits.md) | [EN](https://www.palantir.com/docs/foundry/functions/python-ontology-edits/) |
| 50 | [Python 中的暂存写入 \[测试版\]](zh/functions/python-staged-writes.md) | [EN](https://www.palantir.com/docs/foundry/functions/python-staged-writes/) |
| 51 | [查询](zh/functions/query-functions.md) | [EN](https://www.palantir.com/docs/foundry/functions/query-functions/) |
| 52 | [将资源导入代码存储库](zh/functions/resource-imports-sidebar.md) | [EN](https://www.palantir.com/docs/foundry/functions/resource-imports-sidebar/) |
| 53 | [作用域模式 \[测试版]](zh/functions/scoped-mode.md) | [EN](https://www.palantir.com/docs/foundry/functions/scoped-mode/) |
| 54 | [源别名](zh/functions/source-aliases.md) | [EN](https://www.palantir.com/docs/foundry/functions/source-aliases/) |
| 55 | [流式函数](zh/functions/streaming-functions.md) | [EN](https://www.palantir.com/docs/foundry/functions/streaming-functions/) |
| 56 | [类型参考](zh/functions/types-reference.md) | [EN](https://www.palantir.com/docs/foundry/functions/types-reference/) |
| 57 | [错误类型](zh/functions/typescript-error-types.md) | [EN](https://www.palantir.com/docs/foundry/functions/typescript-error-types/) |
| 58 | [TypeScript v1 函数入门](zh/functions/typescript-v1-getting-started.md) | [EN](https://www.palantir.com/docs/foundry/functions/typescript-v1-getting-started/) |
| 59 | [TypeScript v2 函数入门](zh/functions/typescript-v2-getting-started.md) | [EN](https://www.palantir.com/docs/foundry/functions/typescript-v2-getting-started/) |
| 60 | [从 TypeScript v1 迁移到 TypeScript v2](zh/functions/typescript-v2-migration.md) | [EN](https://www.palantir.com/docs/foundry/functions/typescript-v2-migration/) |
| 61 | [Palantir 本体（Ontology）编辑](zh/functions/typescript-v2-ontology-edits.md) | [EN](https://www.palantir.com/docs/foundry/functions/typescript-v2-ontology-edits/) |
| 62 | [暂存写入 \[测试版\]](zh/functions/typescript-v2-staged-writes.md) | [EN](https://www.palantir.com/docs/foundry/functions/typescript-v2-staged-writes/) |
| 63 | [处理未定义值](zh/functions/undefined-values.md) | [EN](https://www.palantir.com/docs/foundry/functions/undefined-values/) |
| 64 | [模拟日期、时间戳和 UUID](zh/functions/unit-test-dates-timestamps.md) | [EN](https://www.palantir.com/docs/foundry/functions/unit-test-dates-timestamps/) |
| 65 | [调试](zh/functions/unit-test-debugging.md) | [EN](https://www.palantir.com/docs/foundry/functions/unit-test-debugging/) |
| 66 | [入门](zh/functions/unit-test-getting-started.md) | [EN](https://www.palantir.com/docs/foundry/functions/unit-test-getting-started/) |
| 67 | [为对象搜索和聚合设置桩](zh/functions/unit-test-object-searches.md) | [EN](https://www.palantir.com/docs/foundry/functions/unit-test-object-searches/) |
| 68 | [验证本体编辑](zh/functions/unit-test-ontology-edits.md) | [EN](https://www.palantir.com/docs/foundry/functions/unit-test-ontology-edits/) |
| 69 | [创建桩对象](zh/functions/unit-test-stub-objects.md) | [EN](https://www.palantir.com/docs/foundry/functions/unit-test-stub-objects/) |
| 70 | [模拟用户和用户组](zh/functions/unit-test-users-groups.md) | [EN](https://www.palantir.com/docs/foundry/functions/unit-test-users-groups/) |
| 71 | [在平台中使用函数](zh/functions/use-functions.md) | [EN](https://www.palantir.com/docs/foundry/functions/use-functions/) |
| 72 | [面向用户的错误](zh/functions/user-facing-error.md) | [EN](https://www.palantir.com/docs/foundry/functions/user-facing-error/) |
| 73 | [函数的版本范围依赖项](zh/functions/version-range-dependencies-for-functions.md) | [EN](https://www.palantir.com/docs/foundry/functions/version-range-dependencies-for-functions/) |
| 74 | [函数中的 Webhook](zh/functions/webhooks.md) | [EN](https://www.palantir.com/docs/foundry/functions/webhooks/) |

### 接口 / Interfaces（10 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [接口](zh/interfaces/interfaces.md) | [EN](https://www.palantir.com/docs/foundry/interfaces/) |
| 2 | [创建接口](zh/interfaces/create-interface.md) | [EN](https://www.palantir.com/docs/foundry/interfaces/create-interface/) |
| 3 | [编辑接口定义](zh/interfaces/edit-interface-definition.md) | [EN](https://www.palantir.com/docs/foundry/interfaces/edit-interface-definition/) |
| 4 | [编辑接口实现](zh/interfaces/edit-interface-implementation.md) | [EN](https://www.palantir.com/docs/foundry/interfaces/edit-interface-implementation/) |
| 5 | [扩展接口](zh/interfaces/extend-interface.md) | [EN](https://www.palantir.com/docs/foundry/interfaces/extend-interface/) |
| 6 | [实现接口](zh/interfaces/implement-interface.md) | [EN](https://www.palantir.com/docs/foundry/interfaces/implement-interface/) |
| 7 | [接口操作类型约束](zh/interfaces/interface-action-type-constraints.md) | [EN](https://www.palantir.com/docs/foundry/interfaces/interface-action-type-constraints/) |
| 8 | [接口链接类型约束](zh/interfaces/interface-link-types-overview.md) | [EN](https://www.palantir.com/docs/foundry/interfaces/interface-link-types-overview/) |
| 9 | [元数据参考](zh/interfaces/interface-metadata.md) | [EN](https://www.palantir.com/docs/foundry/interfaces/interface-metadata/) |
| 10 | [接口](zh/interfaces/interface-overview.md) | [EN](https://www.palantir.com/docs/foundry/interfaces/interface-overview/) |

### 机制 / Machinery（7 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [Machinery](zh/machinery/machinery.md) | [EN](https://www.palantir.com/docs/foundry/machinery/) |
| 2 | [分析和监控流程](zh/machinery/analyze-and-monitor.md) | [EN](https://www.palantir.com/docs/foundry/machinery/analyze-and-monitor/) |
| 3 | [将数据连接到 Machinery](zh/machinery/connect-data.md) | [EN](https://www.palantir.com/docs/foundry/machinery/connect-data/) |
| 4 | [核心概念](zh/machinery/core-concepts.md) | [EN](https://www.palantir.com/docs/foundry/machinery/core-concepts/) |
| 5 | [使用 Machinery 绘制流程](zh/machinery/draw-a-graph.md) | [EN](https://www.palantir.com/docs/foundry/machinery/draw-a-graph/) |
| 6 | [Machinery](zh/machinery/overview.md) | [EN](https://www.palantir.com/docs/foundry/machinery/overview/) |
| 7 | [流程挖掘](zh/machinery/process-mining.md) | [EN](https://www.palantir.com/docs/foundry/machinery/process-mining/) |

### 地图与地理空间 / Map & Geospatial（38 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [地图](zh/map/map.md) | [EN](https://www.palantir.com/docs/foundry/map/) |
| 2 | [操作](zh/map/actions.md) | [EN](https://www.palantir.com/docs/foundry/map/actions/) |
| 3 | [向地图添加数据](zh/map/add-to-map.md) | [EN](https://www.palantir.com/docs/foundry/map/add-to-map/) |
| 4 | [注释](zh/map/annotations.md) | [EN](https://www.palantir.com/docs/foundry/map/annotations/) |
| 5 | [控制面板](zh/map/control-panel.md) | [EN](https://www.palantir.com/docs/foundry/map/control-panel/) |
| 6 | [核心概念](zh/map/core-concepts.md) | [EN](https://www.palantir.com/docs/foundry/map/core-concepts/) |
| 7 | [创建并保存地图](zh/map/create-save-maps.md) | [EN](https://www.palantir.com/docs/foundry/map/create-save-maps/) |
| 8 | [事件](zh/map/events.md) | [EN](https://www.palantir.com/docs/foundry/map/events/) |
| 9 | [入门指南](zh/map/getting-started.md) | [EN](https://www.palantir.com/docs/foundry/map/getting-started/) |
| 10 | [直方图](zh/map/histogram.md) | [EN](https://www.palantir.com/docs/foundry/map/histogram/) |
| 11 | [本体操作](zh/map/integrate-actions.md) | [EN](https://www.palantir.com/docs/foundry/map/integrate-actions/) |
| 12 | [基于函数的样式设置](zh/map/integrate-functions.md) | [EN](https://www.palantir.com/docs/foundry/map/integrate-functions/) |
| 13 | [本体对象](zh/map/integrate-objects.md) | [EN](https://www.palantir.com/docs/foundry/map/integrate-objects/) |
| 14 | [地图周边搜索](zh/map/integrate-searcharounds.md) | [EN](https://www.palantir.com/docs/foundry/map/integrate-searcharounds/) |
| 15 | [地图图层编辑器](zh/map/layer-editor.md) | [EN](https://www.palantir.com/docs/foundry/map/layer-editor/) |
| 16 | [图层管理](zh/map/layer-management.md) | [EN](https://www.palantir.com/docs/foundry/map/layer-management/) |
| 17 | [地图界面概览](zh/map/map-overview.md) | [EN](https://www.palantir.com/docs/foundry/map/map-overview/) |
| 18 | [将地图模板添加到 Marketplace 产品](zh/map/marketplace-map-templates.md) | [EN](https://www.palantir.com/docs/foundry/map/marketplace-map-templates/) |
| 19 | [导航](zh/map/navigation.md) | [EN](https://www.palantir.com/docs/foundry/map/navigation/) |
| 20 | [加载方式](zh/map/objects-loading-methods.md) | [EN](https://www.palantir.com/docs/foundry/map/objects-loading-methods/) |
| 21 | [地图](zh/map/overview.md) | [EN](https://www.palantir.com/docs/foundry/map/overview/) |
| 22 | [选择](zh/map/selection.md) | [EN](https://www.palantir.com/docs/foundry/map/selection/) |
| 23 | [系列面板 \[计划弃用\]](zh/map/series-panel.md) | [EN](https://www.palantir.com/docs/foundry/map/series-panel/) |
| 24 | [设置](zh/map/settings.md) | [EN](https://www.palantir.com/docs/foundry/map/settings/) |
| 25 | [形状](zh/map/shapes.md) | [EN](https://www.palantir.com/docs/foundry/map/shapes/) |
| 26 | [地图模板](zh/map/templates.md) | [EN](https://www.palantir.com/docs/foundry/map/templates/) |
| 27 | [地图中的时间与时态数据](zh/map/time-overview.md) | [EN](https://www.palantir.com/docs/foundry/map/time-overview/) |
| 28 | [时间选择](zh/map/time-selection.md) | [EN](https://www.palantir.com/docs/foundry/map/time-selection/) |
| 29 | [时间序列](zh/map/time-series.md) | [EN](https://www.palantir.com/docs/foundry/map/time-series/) |
| 30 | [时间线](zh/map/timeline.md) | [EN](https://www.palantir.com/docs/foundry/map/timeline/) |
| 31 | [分级设色图](zh/map/visualize-choropleths.md) | [EN](https://www.palantir.com/docs/foundry/map/visualize-choropleths/) |
| 32 | [聚类](zh/map/visualize-clusters.md) | [EN](https://www.palantir.com/docs/foundry/map/visualize-clusters/) |
| 33 | [可视化 Palantir 本体（Ontology）数据](zh/map/visualize-objects.md) | [EN](https://www.palantir.com/docs/foundry/map/visualize-objects/) |
| 34 | [点位显示](zh/map/visualize-points.md) | [EN](https://www.palantir.com/docs/foundry/map/visualize-points/) |
| 35 | [多边形和线条显示](zh/map/visualize-polygons-lines.md) | [EN](https://www.palantir.com/docs/foundry/map/visualize-polygons-lines/) |
| 36 | [时间轴几何图形](zh/map/visualize-timeline.md) | [EN](https://www.palantir.com/docs/foundry/map/visualize-timeline/) |
| 37 | [轨迹显示](zh/map/visualize-tracks.md) | [EN](https://www.palantir.com/docs/foundry/map/visualize-tracks/) |
| 38 | [在 Workshop 模块中嵌入地图模板](zh/map/widget.md) | [EN](https://www.palantir.com/docs/foundry/map/widget/) |

### 对象后端 / Object Backend（5 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [本体架构](zh/object-backend/object-backend.md) | [EN](https://www.palantir.com/docs/foundry/object-backend/) |
| 2 | [聚合注意事项](zh/object-backend/aggregation-considerations.md) | [EN](https://www.palantir.com/docs/foundry/object-backend/aggregation-considerations/) |
| 3 | [Object Storage v1 与 Object Storage v2 之间的破坏性变更](zh/object-backend/object-storage-v2-breaking-changes.md) | [EN](https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes/) |
| 4 | [从 Object Storage v1（Phonograph）迁移到 Object Storage v2](zh/object-backend/osv1-osv2-migration.md) | [EN](https://www.palantir.com/docs/foundry/object-backend/osv1-osv2-migration/) |
| 5 | [本体架构](zh/object-backend/overview.md) | [EN](https://www.palantir.com/docs/foundry/object-backend/overview/) |

### 对象数据库 / Object Databases（2 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [Object Storage v1 (Phonograph) \[计划弃用\]](zh/object-databases/object-databases.md) | [EN](https://www.palantir.com/docs/foundry/object-databases/) |
| 2 | [Object Storage v1 (Phonograph) \[计划弃用\]](zh/object-databases/object-storage-v1.md) | [EN](https://www.palantir.com/docs/foundry/object-databases/object-storage-v1/) |

### 对象编辑 / Object Edits（7 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [对象编辑与物化](zh/object-edits/object-edits.md) | [EN](https://www.palantir.com/docs/foundry/object-edits/) |
| 2 | [用户编辑的应用方式](zh/object-edits/how-edits-applied.md) | [EN](https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/) |
| 3 | [物化](zh/object-edits/materializations.md) | [EN](https://www.palantir.com/docs/foundry/object-edits/materializations/) |
| 4 | [对象编辑与物化](zh/object-edits/overview.md) | [EN](https://www.palantir.com/docs/foundry/object-edits/overview/) |
| 5 | [应用操作时的权限检查](zh/object-edits/permission-checks.md) | [EN](https://www.palantir.com/docs/foundry/object-edits/permission-checks/) |
| 6 | [管理架构更改](zh/object-edits/schema-migrations.md) | [EN](https://www.palantir.com/docs/foundry/object-edits/schema-migrations/) |
| 7 | [启用用户编辑历史](zh/object-edits/user-edit-history.md) | [EN](https://www.palantir.com/docs/foundry/object-edits/user-edit-history/) |

### 对象浏览器 / Object Explorer（17 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [对象浏览器](zh/object-explorer/object-explorer.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/) |
| 2 | [使用 SQL 分析对象 \[测试版]](zh/object-explorer/analyze-sql.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/analyze-sql/) |
| 3 | [应用操作](zh/object-explorer/apply-actions.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/apply-actions/) |
| 4 | [比较对象集](zh/object-explorer/compare-object-sets.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/compare-object-sets/) |
| 5 | [配置对象浏览器](zh/object-explorer/configure.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/configure/) |
| 6 | [使用图表探索](zh/object-explorer/explore-charts.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/explore-charts/) |
| 7 | [过滤结果](zh/object-explorer/filter-results.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/filter-results/) |
| 8 | [生成对象浏览器 URL](zh/object-explorer/generate-urls.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/generate-urls/) |
| 9 | [入门](zh/object-explorer/getting-started.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/getting-started/) |
| 10 | [对象浏览器](zh/object-explorer/overview.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/overview/) |
| 11 | [切换视角以浏览关联对象](zh/object-explorer/pivot-linked.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/pivot-linked/) |
| 12 | [保存探索](zh/object-explorer/save-explorations.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/save-explorations/) |
| 13 | [保存列表](zh/object-explorer/save-lists.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/save-lists/) |
| 14 | [搜索对象](zh/object-explorer/search-objects.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/search-objects/) |
| 15 | [搜索语法](zh/object-explorer/search-syntax.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/search-syntax/) |
| 16 | [了解文本搜索](zh/object-explorer/understanding-text-search.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/understanding-text-search/) |
| 17 | [查看结果](zh/object-explorer/view-results.md) | [EN](https://www.palantir.com/docs/foundry/object-explorer/view-results/) |

### 对象索引 / Object Indexing（7 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [索引](zh/object-indexing/object-indexing.md) | [EN](https://www.palantir.com/docs/foundry/object-indexing/) |
| 2 | [数据限制](zh/object-indexing/data-restrictions.md) | [EN](https://www.palantir.com/docs/foundry/object-indexing/data-restrictions/) |
| 3 | [直接数据源 \[测试版\]](zh/object-indexing/direct-datasources.md) | [EN](https://www.palantir.com/docs/foundry/object-indexing/direct-datasources/) |
| 4 | [常见问题](zh/object-indexing/faq.md) | [EN](https://www.palantir.com/docs/foundry/object-indexing/faq/) |
| 5 | [Funnel 批处理数据管道](zh/object-indexing/funnel-batch-pipelines.md) | [EN](https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines/) |
| 6 | [Funnel 流式数据管道](zh/object-indexing/funnel-streaming-pipelines.md) | [EN](https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines/) |
| 7 | [索引](zh/object-indexing/overview.md) | [EN](https://www.palantir.com/docs/foundry/object-indexing/overview/) |

### 对象类型与链接类型 / Object & Link Types（46 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [类型参考](zh/object-link-types/object-link-types.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/) |
| 2 | [允许用户编辑对象和链接](zh/object-link-types/allow-editing.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/allow-editing/) |
| 3 | [基类型](zh/object-link-types/base-types.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/base-types/) |
| 4 | [](zh/object-link-types/conditional-formatting.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/conditional-formatting/) |
| 5 | [创建链接类型](zh/object-link-types/create-link-type.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/create-link-type/) |
| 6 | [创建对象类型](zh/object-link-types/create-object-type.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/create-object-type/) |
| 7 | [从 Gaia 创建本体对象](zh/object-link-types/create-ontology-objects-from-gaia.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/create-ontology-objects-from-gaia/) |
| 8 | [创建共享属性](zh/object-link-types/create-shared-property.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/create-shared-property/) |
| 9 | [创建结构体属性类型](zh/object-link-types/create-struct-type.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/create-struct-type/) |
| 10 | [创建值类型](zh/object-link-types/create-value-type.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/create-value-type/) |
| 11 | [配置派生属性](zh/object-link-types/derived-properties.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/derived-properties/) |
| 12 | [编辑链接类型](zh/object-link-types/edit-link-types.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/edit-link-types/) |
| 13 | [编辑对象类型](zh/object-link-types/edit-object-type.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/edit-object-type/) |
| 14 | [仅可编辑属性](zh/object-link-types/edit-only-properties.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/edit-only-properties/) |
| 15 | [编辑对象类型属性](zh/object-link-types/edit-properties.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/edit-properties/) |
| 16 | [编辑共享属性](zh/object-link-types/edit-shared-property.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/edit-shared-property/) |
| 17 | [编辑结构体属性类型](zh/object-link-types/edit-struct-type.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/edit-struct-type/) |
| 18 | [通过类型映射启用 Gotham 集成](zh/object-link-types/enable-gotham-integration.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/enable-gotham-integration/) |
| 19 | [元数据参考](zh/object-link-types/link-type-metadata.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/link-type-metadata/) |
| 20 | [链接类型](zh/object-link-types/link-types-overview.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/link-types-overview/) |
| 21 | [强制控制属性](zh/object-link-types/mandatory-control-properties.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/mandatory-control-properties/) |
| 22 | [将对象类型和链接类型添加到 Marketplace 产品](zh/object-link-types/marketplace-ontology-types.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/marketplace-ontology-types/) |
| 23 | [渲染提示](zh/object-link-types/metadata-render-hints.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/metadata-render-hints/) |
| 24 | [状态](zh/object-link-types/metadata-statuses.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/metadata-statuses/) |
| 25 | [类型类](zh/object-link-types/metadata-typeclasses.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/metadata-typeclasses/) |
| 26 | [元数据参考](zh/object-link-types/object-type-metadata.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/object-type-metadata/) |
| 27 | [对象类型](zh/object-link-types/object-types-overview.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/object-types-overview/) |
| 28 | [属性](zh/object-link-types/properties-overview.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/properties-overview/) |
| 29 | [元数据参考](zh/object-link-types/property-metadata.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/property-metadata/) |
| 30 | [属性归约器 \[Beta]](zh/object-link-types/property-reducers.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/property-reducers/) |
| 31 | [必填属性](zh/object-link-types/required-properties.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/required-properties/) |
| 32 | [元数据参考](zh/object-link-types/shared-property-metadata.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/shared-property-metadata/) |
| 33 | [共享属性](zh/object-link-types/shared-property-overview.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/shared-property-overview/) |
| 34 | [自动映射结构体属性](zh/object-link-types/struct-automapping.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/struct-automapping/) |
| 35 | [结构体主字段 \[Beta]](zh/object-link-types/struct-main-fields.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/struct-main-fields/) |
| 36 | [结构属性与共享属性类型](zh/object-link-types/struct-shared-properties.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/struct-shared-properties/) |
| 37 | [结构体](zh/object-link-types/structs-overview.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/structs-overview/) |
| 38 | [对象类型组](zh/object-link-types/type-groups.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/type-groups/) |
| 39 | [类型参考](zh/object-link-types/type-reference.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/type-reference/) |
| 40 | [在对象类型上使用共享属性](zh/object-link-types/use-shared-property.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/use-shared-property/) |
| 41 | [使用值类型](zh/object-link-types/use-value-type.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/use-value-type/) |
| 42 | [添加值格式化](zh/object-link-types/value-formatting.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/value-formatting/) |
| 43 | [值类型约束](zh/object-link-types/value-type-constraints.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/value-type-constraints/) |
| 44 | [值类型](zh/object-link-types/value-types-overview.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/value-types-overview/) |
| 45 | [值类型权限](zh/object-link-types/value-types-permissions.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/value-types-permissions/) |
| 46 | [值类型版本](zh/object-link-types/value-types-versions.md) | [EN](https://www.palantir.com/docs/foundry/object-link-types/value-types-versions/) |

### 对象监控 / Object Monitors（12 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [对象监控 \[淘汰]](zh/object-monitors/object-monitors.md) | [EN](https://www.palantir.com/docs/foundry/object-monitors/) |
| 2 | [操作](zh/object-monitors/actions.md) | [EN](https://www.palantir.com/docs/foundry/object-monitors/actions/) |
| 3 | [活动](zh/object-monitors/activity.md) | [EN](https://www.palantir.com/docs/foundry/object-monitors/activity/) |
| 4 | [条件](zh/object-monitors/condition.md) | [EN](https://www.palantir.com/docs/foundry/object-monitors/condition/) |
| 5 | [创建新的对象监控](zh/object-monitors/create-new-object-monitor.md) | [EN](https://www.palantir.com/docs/foundry/object-monitors/create_new_object_monitor/) |
| 6 | [错误参考](zh/object-monitors/errors.md) | [EN](https://www.palantir.com/docs/foundry/object-monitors/errors/) |
| 7 | [评估](zh/object-monitors/evaluation.md) | [EN](https://www.palantir.com/docs/foundry/object-monitors/evaluation/) |
| 8 | [输入](zh/object-monitors/input.md) | [EN](https://www.palantir.com/docs/foundry/object-monitors/input/) |
| 9 | [限制](zh/object-monitors/limits.md) | [EN](https://www.palantir.com/docs/foundry/object-monitors/limits/) |
| 10 | [监控](zh/object-monitors/monitor.md) | [EN](https://www.palantir.com/docs/foundry/object-monitors/monitor/) |
| 11 | [通知](zh/object-monitors/notifications.md) | [EN](https://www.palantir.com/docs/foundry/object-monitors/notifications/) |
| 12 | [对象监控 \[Sunset]](zh/object-monitors/overview.md) | [EN](https://www.palantir.com/docs/foundry/object-monitors/overview/) |

### 对象权限 / Object Permissioning（8 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [对象权限](zh/object-permissioning/object-permissioning.md) | [EN](https://www.palantir.com/docs/foundry/object-permissioning/) |
| 2 | [配置基于受限视图的对象类型](zh/object-permissioning/configuring-rv-access-controls.md) | [EN](https://www.palantir.com/docs/foundry/object-permissioning/configuring-rv-access-controls/) |
| 3 | [管理对象安全](zh/object-permissioning/managing-object-security.md) | [EN](https://www.palantir.com/docs/foundry/object-permissioning/managing-object-security/) |
| 4 | [多数据源对象类型（MDO）](zh/object-permissioning/multi-datasource-objects.md) | [EN](https://www.palantir.com/docs/foundry/object-permissioning/multi-datasource-objects/) |
| 5 | [对象和属性安全策略](zh/object-permissioning/object-security-policies.md) | [EN](https://www.palantir.com/docs/foundry/object-permissioning/object-security-policies/) |
| 6 | [本体权限 \[Legacy\]](zh/object-permissioning/ontology-permissions-legacy.md) | [EN](https://www.palantir.com/docs/foundry/object-permissioning/ontology-permissions-legacy/) |
| 7 | [本体权限](zh/object-permissioning/ontology-permissions.md) | [EN](https://www.palantir.com/docs/foundry/object-permissioning/ontology-permissions/) |
| 8 | [对象权限控制](zh/object-permissioning/overview.md) | [EN](https://www.palantir.com/docs/foundry/object-permissioning/overview/) |

### 对象视图 / Object Views（22 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [对象视图](zh/object-views/object-views.md) | [EN](https://www.palantir.com/docs/foundry/object-views/) |
| 2 | [对对象视图进行分支化](zh/object-views/branching-object-views.md) | [EN](https://www.palantir.com/docs/foundry/object-views/branching-object-views/) |
| 3 | [为对象添加评论](zh/object-views/comment-on-objects.md) | [EN](https://www.palantir.com/docs/foundry/object-views/comment-on-objects/) |
| 4 | [配置应用程序侧边栏](zh/object-views/config-app-sidebar.md) | [EN](https://www.palantir.com/docs/foundry/object-views/config-app-sidebar/) |
| 5 | [配置旧版对象视图](zh/object-views/config-legacy-object-views.md) | [EN](https://www.palantir.com/docs/foundry/object-views/config-legacy-object-views/) |
| 6 | [已配置的完整对象视图](zh/object-views/config-object-views.md) | [EN](https://www.palantir.com/docs/foundry/object-views/config-object-views/) |
| 7 | [配置化对象视图概览](zh/object-views/config-overview.md) | [EN](https://www.palantir.com/docs/foundry/object-views/config-overview/) |
| 8 | [配置型面板对象视图](zh/object-views/config-panel-views.md) | [EN](https://www.palantir.com/docs/foundry/object-views/config-panel-views/) |
| 9 | [配置用户配置文件](zh/object-views/config-profiles.md) | [EN](https://www.palantir.com/docs/foundry/object-views/config-profiles/) |
| 10 | [配置选项卡](zh/object-views/config-tabs.md) | [EN](https://www.palantir.com/docs/foundry/object-views/config-tabs/) |
| 11 | [生成对象视图 URL](zh/object-views/generate-urls.md) | [EN](https://www.palantir.com/docs/foundry/object-views/generate-urls/) |
| 12 | [对象视图版本管理](zh/object-views/manage-versions.md) | [EN](https://www.palantir.com/docs/foundry/object-views/manage-versions/) |
| 13 | [将对象视图添加到 Marketplace 产品](zh/object-views/marketplace-object-views.md) | [EN](https://www.palantir.com/docs/foundry/object-views/marketplace-object-views/) |
| 14 | [对象视图](zh/object-views/overview.md) | [EN](https://www.palantir.com/docs/foundry/object-views/overview/) |
| 15 | [标准对象视图](zh/object-views/standard-object-views.md) | [EN](https://www.palantir.com/docs/foundry/object-views/standard-object-views/) |
| 16 | [使用完整对象视图](zh/object-views/use-full-views-in-platform.md) | [EN](https://www.palantir.com/docs/foundry/object-views/use-full-views-in-platform/) |
| 17 | [使用面板对象视图](zh/object-views/use-panel-views-in-platform.md) | [EN](https://www.palantir.com/docs/foundry/object-views/use-panel-views-in-platform/) |
| 18 | [应用与文件](zh/object-views/widgets-apps-files.md) | [EN](https://www.palantir.com/docs/foundry/object-views/widgets-apps-files/) |
| 19 | [过滤](zh/object-views/widgets-filtering.md) | [EN](https://www.palantir.com/docs/foundry/object-views/widgets-filtering/) |
| 20 | [布局](zh/object-views/widgets-layout.md) | [EN](https://www.palantir.com/docs/foundry/object-views/widgets-layout/) |
| 21 | [属性和链接](zh/object-views/widgets-properties-links.md) | [EN](https://www.palantir.com/docs/foundry/object-views/widgets-properties-links/) |
| 22 | [可视化](zh/object-views/widgets-visualization.md) | [EN](https://www.palantir.com/docs/foundry/object-views/widgets-visualization/) |

### 多本体管理 / Ontologies（12 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [本体](zh/ontologies/ontologies.md) | [EN](https://www.palantir.com/docs/foundry/ontologies/) |
| 2 | [对本体进行分支化](zh/ontologies/branching-ontology.md) | [EN](https://www.palantir.com/docs/foundry/ontologies/branching-ontology/) |
| 3 | [计算用量：本体索引](zh/ontologies/compute-usage.md) | [EN](https://www.palantir.com/docs/foundry/ontologies/compute-usage/) |
| 4 | [在分支上进行索引](zh/ontologies/indexing-on-branch.md) | [EN](https://www.palantir.com/docs/foundry/ontologies/indexing-on-branch/) |
| 5 | [本体](zh/ontologies/ontologies-overview.md) | [EN](https://www.palantir.com/docs/foundry/ontologies/ontologies-overview/) |
| 6 | [本体提案 \[旧版\]](zh/ontologies/ontology-branches-legacy.md) | [EN](https://www.palantir.com/docs/foundry/ontologies/ontology-branches-legacy/) |
| 7 | [将本体资源迁移到另一个本体](zh/ontologies/ontology-migration.md) | [EN](https://www.palantir.com/docs/foundry/ontologies/ontology-migration/) |
| 8 | [对象集服务限制](zh/ontologies/oss-limitations.md) | [EN](https://www.palantir.com/docs/foundry/ontologies/oss-limitations/) |
| 9 | [使用本体查询时的计算用量](zh/ontologies/query-compute-usage.md) | [EN](https://www.palantir.com/docs/foundry/ontologies/query-compute-usage/) |
| 10 | [审查本体提案](zh/ontologies/review-ontology-proposals.md) | [EN](https://www.palantir.com/docs/foundry/ontologies/review-ontology-proposals/) |
| 11 | [共享本体](zh/ontologies/shared-ontologies.md) | [EN](https://www.palantir.com/docs/foundry/ontologies/shared-ontologies/) |
| 12 | [本体用量](zh/ontologies/volume-usage.md) | [EN](https://www.palantir.com/docs/foundry/ontologies/volume-usage/) |

### 本体论总览 / Ontology building（24 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [本体构建](zh/ontology/ontology.md) | [EN](https://www.palantir.com/docs/foundry/ontology/) |
| 2 | [选择多模态模型和嵌入模型](zh/ontology/aip-multimodal-and-embedding-models.md) | [EN](https://www.palantir.com/docs/foundry/ontology/aip-multimodal-and-embedding-models/) |
| 3 | [本体感知的应用](zh/ontology/applications.md) | [EN](https://www.palantir.com/docs/foundry/ontology/applications/) |
| 4 | [核心概念](zh/ontology/core-concepts.md) | [EN](https://www.palantir.com/docs/foundry/ontology/core-concepts/) |
| 5 | [派生属性参考](zh/ontology/derived-properties-reference.md) | [EN](https://www.palantir.com/docs/foundry/ontology/derived-properties-reference/) |
| 6 | [派生属性](zh/ontology/derived-properties.md) | [EN](https://www.palantir.com/docs/foundry/ontology/derived-properties/) |
| 7 | [文档处理](zh/ontology/document-processing.md) | [EN](https://www.palantir.com/docs/foundry/ontology/document-processing/) |
| 8 | [合并场景](zh/ontology/merge-scenario.md) | [EN](https://www.palantir.com/docs/foundry/ontology/merge-scenario/) |
| 9 | [本体中的模型](zh/ontology/models.md) | [EN](https://www.palantir.com/docs/foundry/ontology/models/) |
| 10 | [本体设计：反模式](zh/ontology/ontology-anti-patterns.md) | [EN](https://www.palantir.com/docs/foundry/ontology/ontology-anti-patterns/) |
| 11 | [本体增强的生成](zh/ontology/ontology-augmented-generation.md) | [EN](https://www.palantir.com/docs/foundry/ontology/ontology-augmented-generation/) |
| 12 | [本体（Ontology）设计：最佳实践](zh/ontology/ontology-best-practices.md) | [EN](https://www.palantir.com/docs/foundry/ontology/ontology-best-practices/) |
| 13 | [本体设计：验证](zh/ontology/ontology-design-validation.md) | [EN](https://www.palantir.com/docs/foundry/ontology/ontology-design-validation/) |
| 14 | [本体设计：结构化指导](zh/ontology/ontology-structural-guidance.md) | [EN](https://www.palantir.com/docs/foundry/ontology/ontology-structural-guidance/) |
| 15 | [OSDK 使用场景](zh/ontology/osdk-scenario.md) | [EN](https://www.palantir.com/docs/foundry/ontology/osdk-scenario/) |
| 16 | [场景 \[测试版]](zh/ontology/overview-ontology-scenario.md) | [EN](https://www.palantir.com/docs/foundry/ontology/overview-ontology-scenario/) |
| 17 | [语义搜索](zh/ontology/overview-semantic-search.md) | [EN](https://www.palantir.com/docs/foundry/ontology/overview-semantic-search/) |
| 18 | [本体构建](zh/ontology/overview.md) | [EN](https://www.palantir.com/docs/foundry/ontology/overview/) |
| 19 | [将场景元数据存储为对象](zh/ontology/persisted-scenario.md) | [EN](https://www.palantir.com/docs/foundry/ontology/persisted-scenario/) |
| 20 | [搜索语法](zh/ontology/search-syntax.md) | [EN](https://www.palantir.com/docs/foundry/ontology/search-syntax/) |
| 21 | [临时场景](zh/ontology/temporary-scenario.md) | [EN](https://www.palantir.com/docs/foundry/ontology/temporary-scenario/) |
| 22 | [使用自定义模型创建语义搜索工作流](zh/ontology/using-custom-models-to-create-a-semantic-search-workflow.md) | [EN](https://www.palantir.com/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow/) |
| 23 | [使用 Palantir 提供的模型创建语义搜索工作流](zh/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow.md) | [EN](https://www.palantir.com/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/) |
| 24 | [为什么要创建本体？](zh/ontology/why-ontology.md) | [EN](https://www.palantir.com/docs/foundry/ontology/why-ontology/) |

### 本体管理器 / Ontology Manager（10 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [本体管理器](zh/ontology-manager/ontology-manager.md) | [EN](https://www.palantir.com/docs/foundry/ontology-manager/) |
| 2 | [本体清理](zh/ontology-manager/cleanup.md) | [EN](https://www.palantir.com/docs/foundry/ontology-manager/cleanup/) |
| 3 | [导出、编辑和导入本体](zh/ontology-manager/export-import.md) | [EN](https://www.palantir.com/docs/foundry/ontology-manager/export-import/) |
| 4 | [迁移到基于项目的权限](zh/ontology-manager/migrate-to-project-based-permissions.md) | [EN](https://www.palantir.com/docs/foundry/ontology-manager/migrate-to-project-based-permissions/) |
| 5 | [导航](zh/ontology-manager/navigation.md) | [EN](https://www.palantir.com/docs/foundry/ontology-manager/navigation/) |
| 6 | [本体角色迁移 \[Legacy]](zh/ontology-manager/ontology-roles-migration.md) | [EN](https://www.palantir.com/docs/foundry/ontology-manager/ontology-roles-migration/) |
| 7 | [本体管理器](zh/ontology-manager/overview.md) | [EN](https://www.palantir.com/docs/foundry/ontology-manager/overview/) |
| 8 | [审查和恢复更改](zh/ontology-manager/restore-changes.md) | [EN](https://www.palantir.com/docs/foundry/ontology-manager/restore-changes/) |
| 9 | [保存对本体（Ontology）的更改](zh/ontology-manager/save-changes.md) | [EN](https://www.palantir.com/docs/foundry/ontology-manager/save-changes/) |
| 10 | [本体指标](zh/ontology-manager/view-usage.md) | [EN](https://www.palantir.com/docs/foundry/ontology-manager/view-usage/) |

### 顶点 / Vertex（31 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [Vertex](zh/vertex/vertex.md) | [EN](https://www.palantir.com/docs/foundry/vertex/) |
| 2 | [配置链式模型 \[Sunset]](zh/vertex/chained-models.md) | [EN](https://www.palantir.com/docs/foundry/vertex/chained-models/) |
| 3 | [配置事件](zh/vertex/configure-events.md) | [EN](https://www.palantir.com/docs/foundry/vertex/configure-events/) |
| 4 | [配置阈值](zh/vertex/configure-thresholds.md) | [EN](https://www.palantir.com/docs/foundry/vertex/configure-thresholds/) |
| 5 | [使用函数派生属性](zh/vertex/derive-property-functions.md) | [EN](https://www.palantir.com/docs/foundry/vertex/derive-property-functions/) |
| 6 | [创建和编辑图](zh/vertex/diagrams.md) | [EN](https://www.palantir.com/docs/foundry/vertex/diagrams/) |
| 7 | [在 Workshop 模块中嵌入图形](zh/vertex/embed-graph-workshop.md) | [EN](https://www.palantir.com/docs/foundry/vertex/embed-graph-workshop/) |
| 8 | [事件和时间序列](zh/vertex/events-overview.md) | [EN](https://www.palantir.com/docs/foundry/vertex/events-overview/) |
| 9 | [示例用例](zh/vertex/example-use-cases.md) | [EN](https://www.palantir.com/docs/foundry/vertex/example-use-cases/) |
| 10 | [探索对象关系](zh/vertex/explore-object-relationships.md) | [EN](https://www.palantir.com/docs/foundry/vertex/explore-object-relationships/) |
| 11 | [浏览相关事件](zh/vertex/explore-related-events.md) | [EN](https://www.palantir.com/docs/foundry/vertex/explore-related-events/) |
| 12 | [浏览相关时间序列](zh/vertex/explore-time-series.md) | [EN](https://www.palantir.com/docs/foundry/vertex/explore-time-series/) |
| 13 | [从其他应用程序生成图](zh/vertex/generate-graph-apps.md) | [EN](https://www.palantir.com/docs/foundry/vertex/generate-graph-apps/) |
| 14 | [使用函数生成图](zh/vertex/generate-graph-functions.md) | [EN](https://www.palantir.com/docs/foundry/vertex/generate-graph-functions/) |
| 15 | [对象和边的显示选项](zh/vertex/graphs-display-options.md) | [EN](https://www.palantir.com/docs/foundry/vertex/graphs-display-options/) |
| 16 | [浏览现有图谱](zh/vertex/graphs-explore.md) | [EN](https://www.palantir.com/docs/foundry/vertex/graphs-explore/) |
| 17 | [创建图模板](zh/vertex/graphs-template.md) | [EN](https://www.palantir.com/docs/foundry/vertex/graphs-template/) |
| 18 | [配置链接合并](zh/vertex/link-merging.md) | [EN](https://www.palantir.com/docs/foundry/vertex/link-merging/) |
| 19 | [将 Vertex 图模板添加到 Marketplace 产品](zh/vertex/marketplace-vertex.md) | [EN](https://www.palantir.com/docs/foundry/vertex/marketplace-vertex/) |
| 20 | [媒体图层与图像注释](zh/vertex/media-layers.md) | [EN](https://www.palantir.com/docs/foundry/vertex/media-layers/) |
| 21 | [顶点](zh/vertex/overview.md) | [EN](https://www.palantir.com/docs/foundry/vertex/overview/) |
| 22 | [只读模式](zh/vertex/read-only-mode.md) | [EN](https://www.palantir.com/docs/foundry/vertex/read-only-mode/) |
| 23 | [保存、共享与协作](zh/vertex/save-share.md) | [EN](https://www.palantir.com/docs/foundry/vertex/save-share/) |
| 24 | [已保存的 Search Around V1](zh/vertex/saved-search-around-v1.md) | [EN](https://www.palantir.com/docs/foundry/vertex/saved-search-around-v1/) |
| 25 | [已保存的 Search Around V2](zh/vertex/saved-search-around-v2.md) | [EN](https://www.palantir.com/docs/foundry/vertex/saved-search-around-v2/) |
| 26 | [入门](zh/vertex/scenarios-getting-started.md) | [EN](https://www.palantir.com/docs/foundry/vertex/scenarios-getting-started/) |
| 27 | [场景选项](zh/vertex/scenarios-options.md) | [EN](https://www.palantir.com/docs/foundry/vertex/scenarios-options/) |
| 28 | [场景](zh/vertex/scenarios-overview.md) | [EN](https://www.palantir.com/docs/foundry/vertex/scenarios-overview/) |
| 29 | [在时间轴上查看和筛选事件](zh/vertex/timeline.md) | [EN](https://www.palantir.com/docs/foundry/vertex/timeline/) |
| 30 | [使用时间选择](zh/vertex/use-time-selection.md) | [EN](https://www.palantir.com/docs/foundry/vertex/use-time-selection/) |
| 31 | [在 Control Panel 中配置 Vertex 设置](zh/vertex/vertex-settings-control-panel.md) | [EN](https://www.palantir.com/docs/foundry/vertex/vertex-settings-control-panel/) |

### Vulcan（5 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [Vulcan](zh/vulcan/vulcan.md) | [EN](https://www.palantir.com/docs/foundry/vulcan/) |
| 2 | [Vulcan](zh/vulcan/overview.md) | [EN](https://www.palantir.com/docs/foundry/vulcan/overview/) |
| 3 | [模式参考](zh/vulcan/schema-reference.md) | [EN](https://www.palantir.com/docs/foundry/vulcan/schema-reference/) |
| 4 | [工具](zh/vulcan/tool-overview.md) | [EN](https://www.palantir.com/docs/foundry/vulcan/tool-overview/) |
| 5 | [在 Workshop 模块中嵌入 Vulcan](zh/vulcan/widget.md) | [EN](https://www.palantir.com/docs/foundry/vulcan/widget/) |

### AI FDE（AI 前置部署工程师）/ AI Forward Deployed Engineer（8 页）

| # | 页面 | 英文原文 |
|---|---|---|
| 1 | [管理配置](zh/ai-fde/admin-configuration.md) | [EN](https://www.palantir.com/docs/foundry/ai-fde/admin-configuration/) |
| 2 | [AIP 技能](zh/ai-fde/aip-skills.md) | [EN](https://www.palantir.com/docs/foundry/ai-fde/aip-skills/) |
| 3 | [使用 AI FDE 的最佳实践](zh/ai-fde/best-practices.md) | [EN](https://www.palantir.com/docs/foundry/ai-fde/best-practices/) |
| 4 | [模式和能力](zh/ai-fde/modes-and-capabilities.md) | [EN](https://www.palantir.com/docs/foundry/ai-fde/modes-and-capabilities/) |
| 5 | [导航](zh/ai-fde/navigation.md) | [EN](https://www.palantir.com/docs/foundry/ai-fde/navigation/) |
| 6 | [AI FDE](zh/ai-fde/overview.md) | [EN](https://www.palantir.com/docs/foundry/ai-fde/overview/) |
| 7 | [使用 URL 参数预填会话](zh/ai-fde/prefill-sessions.md) | [EN](https://www.palantir.com/docs/foundry/ai-fde/prefill-sessions/) |
| 8 | [安全与治理](zh/ai-fde/security-and-governance.md) | [EN](https://www.palantir.com/docs/foundry/ai-fde/security-and-governance/) |

---

**合计 433 页。**

抓取与翻译时间：2026-12-02。原文版权归 Palantir 所有，本目录仅作学习与内部参考用途。
