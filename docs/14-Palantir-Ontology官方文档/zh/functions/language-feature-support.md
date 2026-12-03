<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/language-feature-support/
  原文标题: Documentation | Functions > Feature support by language
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 按语言划分的功能支持情况

并非所有语言都支持所有功能。有关按语言划分的功能支持情况，请参阅下方图表。

| 按语言划分的函数能力 | AIP 逻辑 | TypeScript v1 | TypeScript v2 | Python | 描述 |
|----------------------------------|-----------|---------------|---------------|--------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 本体对象支持 | 是 | 是 | 是 | 是 | 在函数中[访问本体对象](/docs/foundry/functions/foo-getting-started/)的能力。 |
| 本体接口支持 | 否 | 否 | 是 | 否 | 在函数中访问和编辑本体接口的能力。 |
| 本体编辑支持 | 是 | 是 | 是 | 是 | 在函数中[编辑本体对象](/docs/foundry/functions/edits-overview/)的能力。 |
| 媒体处理支持 | 否 | 是 | 部分支持 | 部分支持 | 与[媒体项](/docs/foundry/functions/media/)交互的能力。TypeScript v1 支持完整的媒体操作，包括文档 OCR 和音频转录。TypeScript v2 和 Python 支持通过本体编辑上传媒体，以及对媒体属性执行基本操作，但不支持文档专用或音频专用操作。 |
| 可在 Workshop（低代码应用构建器）中查询 | 是 | 是 | 是 | 是 | 从[Workshop 应用](/docs/foundry/workshop/functions-use/)调用函数。 |
| 可在 Pipeline Builder 中使用 | 否 | 否 | 否 | 是 | 从[Pipeline Builder 数据管道](/docs/foundry/functions/python-functions-builder/)调用函数。 |
| 模型函数支持 | 是 | 是 | 是 | 是 | [从函数中](/docs/foundry/functions/functions-on-models/)执行实时部署的模型。TypeScript v2 和 Python 要求使用绑定至本体的模型函数。 |
| 语言模型集成 | 否 | 否 | 是 | 是 | 通过[代理端点](/docs/foundry/functions/language-models-python-tsv2/)调用语言模型，使用模型别名和 Platform SDK 导入。 |
| 语义搜索支持 | 是 | 是 | 是 | 是 | 使用函数为[语义搜索](/docs/foundry/ontology/overview-semantic-search/)创建向量。 |
| Webhook 支持 | 否 | 是 | 部分支持 | 部分支持 | [从函数调用 Webhook](/docs/foundry/functions/webhooks/)的能力。TypeScript v1 可以直接调用 Webhook；TypeScript v2 和 Python 要求先将 Webhook 发布为 [Webhook 函数](/docs/foundry/data-connection/webhooks-reference/#webhook-functions)]。 |
| 外部 API 调用支持 | 否 | 是 | 是 | 是 | 从[函数内部](/docs/foundry/functions/api-calls/)查询外部服务。 |
| 无服务器执行支持 | 是 | 是 | 是 | 是 | 调用无服务器函数时，将按需启动该函数实例。有关详细信息，请参阅下文的[无服务器函数](#serverless-functions)]。 |
| 部署执行支持 | 否 | 否 | 是 | 是 | 已部署的函数将获得为其分配的专属资源，随时可用于处理请求。 |
| 暂存写入支持 \[Beta] | 否 | 否 | 是 | 是 | 在 [TypeScript v2](/docs/foundry/functions/typescript-v2-staged-writes/) 和 [Python](/docs/foundry/functions/python-staged-writes/) 中使用暂存写入，以便在编辑函数中实现写后读保证和原子执行的能力。 |
| 从 API 网关调用函数 | 是 | 是 | 是 | 是 | 从 API 网关调用[查询函数](/docs/foundry/functions/query-functions/)的能力。 |
| Marketplace 支持 | 是 | 是 | 是 | 是 | 在 [Marketplace](/docs/foundry/marketplace/overview/)中打包和发布函数的能力。 |
| 自带模型 | 是 | 是 | 否 | 否 | 将函数[注册为模型](/docs/foundry/aip/bring-your-own-model/)的能力。[函数接口方法](/docs/foundry/aip/chat-completion-function-interface-quickstart/)是一种旧版方案，仅适用于 TypeScript v1。 |

## 本体 SDK 支持

Python 和 TypeScript v2 函数支持[本体 SDK](/docs/foundry/ontology-sdk/overview/) (OSDK)。OSDK 允许您直接从开发环境中使用 Palantir 本体（Ontology），并提供[优势](/docs/foundry/ontology-sdk/overview/#osdk-benefits)，例如与 Developer Console 的兼容性和 OSDK 版本管理。我们建议在函数存储库中使用 Python 或 TypeScript v2，以利用这些优势。

## TypeScript v1 与 TypeScript v2 对比

TypeScript v1 和 TypeScript v2 均允许用户利用 TypeScript 的核心语言功能，但两者支持的平台功能有所不同，如上面的功能支持表所示。我们建议使用 TypeScript v2 函数构建工作流，以利用相较于 TypeScript v1 的多项关键改进：

* **基于完整 Node.js 运行时的无服务器执行：** TypeScript v2 函数在 Node.js 环境中运行，支持 `fs`、`child_process` 和 `crypto` 等核心模块。这可提升与 NPM 库的兼容性，适用于那些会与文件系统交互、并行执行 CPU 密集型任务或需要执行其他系统级操作的库。
* **原生 OSDK 支持：** OSDK 现在可在 TypeScript v2 函数中无缝使用，从而轻松复用平台内外的代码。它还提供更高效的 API，用于处理大规模本体数据。
* **可配置的资源请求：** TypeScript v2 函数最多可请求 8 vCPUs 和 5GB 内存，从而更好地控制性能和可扩展性。
* **暂存写入 \[Beta]:** TypeScript v2 支持[暂存写入](/docs/foundry/functions/typescript-v2-staged-writes/)，这是本体编辑函数的一种替代执行模型，可在函数内提供写后读保证，并允许嵌套调用其他暂存写入函数。

## 无服务器函数

如果您的租户已启用无服务器函数，新建存储库将默认使用无服务器函数。对于大多数使用场景，我们建议使用无服务器函数而非已部署函数。使用无服务器函数时，可以按需提供同一函数的多个版本，从而让升级更加安全。

使用 Python 或 TypeScript v2 函数时，也有[某些情况下更适合使用已部署函数](/docs/foundry/functions/functions-deployed/#choose-between-deployed-and-serverless-execution-modes)，或者必须使用已部署函数而非无服务器函数，但这些情况并不常见。如果无服务器函数可用，出于以下几项原因，应优先选择无服务器函数：

* 无服务器函数支持按需执行同一函数的不同版本，从而让升级更加安全。对于已部署函数，一次只能运行一个函数版本。
* 无服务器函数仅在执行时产生费用，而已部署函数只要部署仍在运行就会持续产生费用。
* 由于基础设施会自动管理，无服务器函数所需的前期设置和长期维护工作更少。
