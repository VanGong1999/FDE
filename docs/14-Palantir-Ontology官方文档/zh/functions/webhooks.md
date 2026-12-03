<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/webhooks/
  原文标题: Documentation | TypeScript v1 > Use webhooks
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 函数中的 Webhook

:::callout{theme="success"}
本页的源导入说明和代码示例专适用于 TypeScript v1 函数。如需[更稳健的能力](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)，包括对本体 SDK 和可配置资源请求的支持，我们建议[迁移到 TypeScript v2](/docs/foundry/functions/typescript-v2-migration/)。
:::

本指南将带您完成函数的设置，使该函数能够使用 [Webhook](/docs/foundry/data-connection/webhooks-overview/) 向外部系统发起请求。

如果您改为在 TypeScript v2 或 Python 函数中使用 Webhook，请[将其发布为 Webhook 函数](/docs/foundry/data-connection/webhooks-reference/#webhook-functions)。将已发布的函数导入您的函数存储库，然后[使用本体 SDK 调用它](/docs/foundry/functions/query-functions/#call-a-query-function)。Webhook 函数也可以从 [Workshop](/docs/foundry/workshop/functions-use/)、[基于函数的操作](/docs/foundry/action-types/function-actions-overview/) 和其他函数中调用。

支持使用出站应用程序作为后端的 Webhook。有关更多信息，请参阅出站应用程序配置页面中的[支持的工作流](/docs/foundry/administration/configure-outbound-applications/#supported-workflows)部分。

## 前置条件

在按照本指南操作之前，请确保您已：

* 创建了[数据连接源和 Webhook](/docs/foundry/data-connection/external-functions/)。
* 创建了函数存储库，并按照[我们的教程](/docs/foundry/functions/getting-started/)中所述的方法了解了如何编写和发布函数。

## 将源导入函数存储库

必须先启用将源导入 Code Repositories 的功能。为此，请前往 REST API 源的 **Enable code imports** 菜单，并启用允许将该源导入 Code Repositories 的选项。由于并非所有使用函数的工作流都能执行可导出的 Marking 校验，因此，您还必须对每个源通过 **Enable exports** 菜单启用导出到该源（且不进行 Marking 校验）。



接下来，若要在函数中使用 Webhook，必须先将 Webhook 所基于的 REST API 源导入存储库。选择 [**Resource imports** 左侧面板](/docs/foundry/functions/resource-imports-sidebar/)，查看已导入存储库的源。选择 **Add > Sources**，打开一个对话框，在其中可以选择要导入的源。只有具有 API 名称的源才能通过此对话框导入。


:::callout{theme="warning"}
将源导入函数存储库以供 Webhook 使用时，其方式与将源导入 Python 转换存储库和计算模块不同。仅出于 Webhook 使用目的而使用某个源的函数存储库，*不会*显示在源概览页所列出的存储库列表中。任何拥有 `Viewer` 访问权限的用户都可以导入这些 Webhook，并在外部函数中使用。
:::

## 在函数中使用 Webhook

将 REST API 源导入函数存储库后，该源将在 TypeScript 环境中可用，并可通过该源的命名空间进行访问：

```typescript
import { Function } from "@foundry/functions-api";
import { MyDictionarySource } from "@foundry/external-systems/sources";
```

如果遇到错误 `Cannot find module '@foundry/external-systems' or its corresponding type declarations.`，请确保 `functions-typescript/functions.json` 文件中 `enableExternalSystems` 的值设置为 `true`。更新并提交更改后，系统应安装必要的软件包，其中包括 `@foundry/external-systems`。


### 示例：使用单个函数发起多个调用

在下面的示例中，我们将说明如何使用单个函数对字典 API 发起多次调用。

如果你的函数不进行任何本体编辑，则需要创建一个 `@Query()` 函数。如果希望进行本体编辑，则需要改用 `@OntologyEditFunction` 装饰器。有关从函数中进行本体编辑的更多信息，请参阅我们的[文档](/docs/foundry/functions/api-ontology-edits/)。

使用标准的 [TypeScript async/await 模式 ↗](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-1-7.html#asyncawait-support-in-es6-targets-node-v4)，可以同时从函数发起多个 Webhook 调用。使用从 `@foundry/functions-api` 导出的 `isOk` 辅助函数检查调用是否成功。

以下函数接受以 TypeScript 字符串数组表示的单词列表，并为每个单词发起一次调用：

```typescript
import { OntologyEditFunction, isOk } from "@foundry/functions-api";
import { MyDictionarySource } from "@foundry/external-systems/sources";

export class MyFunctions {

    @OntologyEditFunction()
    public async defineWords(words: string[]): Promise<void> {

        const results = await Promise.all(words.map(word => MyDictionarySource.webhooks.GetDefinition.call({
            wordToDefine: word
        })));

        results.forEach((result, i) => {
            if (isOk(result)) {
                const output = result.value.output;
                output.dictionary_definitions.forEach(definitions_for_word => {
                    definitions_for_word.meanings.forEach(meaning => {
                        meaning.definitions.forEach(def_for_part_of_speech => {
                            console.log(`Found a ${meaning.partOfSpeech} definition for "${words[i]}": ${def_for_part_of_speech.definition}`);
                        })
                    })
                });
            }
        });
    }
}
```

输入 `["tuba", "cool"]` 时的日志输出：

```
LOG [2023-07-28T03:16:22.968Z] Found a noun definition for "tuba": A large brass musical instrument, usually in the bass range, played through a vibration of the lips upon the mouthpiece and fingering of the keys.
LOG [2023-07-28T03:16:22.968Z] Found a noun definition for "tuba": A type of Roman military trumpet, distinct from the modern tuba.
LOG [2023-07-28T03:16:22.968Z] Found a noun definition for "tuba": A large reed stop in organs.
LOG [2023-07-28T03:16:22.968Z] Found a noun definition for "tuba": A Malayan plant whose roots are a significant source of rotenone, Derris malaccensis.
LOG [2023-07-28T03:16:22.968Z] Found a noun definition for "tuba": A reddish palm wine made from coconut or nipa sap.
LOG [2023-07-28T03:16:22.968Z] Found a noun definition for "tuba": A tube or tubular organ.
LOG [2023-07-28T03:16:22.968Z] Found a noun definition for "cool": A moderate or refreshing state of cold; moderate temperature of the air between hot and cold; coolness.
LOG [2023-07-28T03:16:22.968Z] Found a noun definition for "cool": A calm temperament.
```

## 错误处理

为帮助减少使用网络化系统时发生的故障，函数通过 Result 对象公开从 Webhook 传播而来的错误。这些对象会提供所发生错误类型的信息：

```typescript
import { OntologyEditFunction, isOk } from "@foundry/functions-api";
import { MyDictionarySource } from "@foundry/external-systems/sources";

export class MyFunctions {

    @OntologyEditFunction()
    public async defineWords(words: string[]): Promise<void> {

        const results = await Promise.all(words.map(word => MyDictionarySource.webhooks.GetDefinition.call({
            wordToDefine: word
        })));

        results.forEach((result, i) => {
            if (isOk(result)) {
                // Extract the response
            } else {
                const errorName = result.error.name;

                if (errorName === "WebhookExecutionFailedToStart") {
                    console.log("We were unable to initiate a request to the dictionary API.");
                } else if (errorName === "ParsingResponseFailed") {
                    console.log("The external request succeeded, but the response couldn't be parsed.");
                } else {
                    console.log("Something went wrong.");
                }
            }
        });
    }
}
```

在处理错误时，用户编写的代码应监听特定的错误名称并作出相应处理。函数目前会返回以下错误：

| 错误 | 说明 |
| ----- | ----------- |
| `WebhookExecutionFailedToStart` | Webhook 启动失败。如果返回此错误，可以安全地认为未向外部系统发出任何请求。 |
| `WebhookExecutionTimedOut` | Webhook 执行已开始，但在配置的 Webhook 时限内未收到外部系统的响应。 |
| `RemoteRestApiReturnedError` | 外部系统返回了错误。仅适用于配置在 REST API 数据源上的 Webhook。 |
| `RemoteApiReturnedError` | 外部系统返回了错误。仅适用于配置在非 REST API 数据源上的 Webhook。 |
| `ParsingResponseFailed` | Webhook 执行成功，但无法成功解析外部系统的响应。例如，当外部系统的响应中缺少预期字段时，可能会发生这种情况。由于 Webhook 调用的结果不一定会被使用，因此是否应向最终用户将此情况标记为失败，由应用构建者决定。 |
| `ServerError` | Webhook 服务或连接器内部出现问题。 |
| `UnknownError` | 发生了无法直接归因于任何 Foundry 服务的错误。 |

此错误类型列表可能会发生变化；当函数执行器返回具有新名称的错误时，用户应调整代码结构以包含默认分支。

### 示例：在单个函数中发起多个 Webhook 调用时处理错误

以下代码说明了如何处理同一个函数中部分成功、部分失败的多个 Webhook 调用。在我们的示例中，如果字典服务器找不到给定单词的定义，则会返回 `RemoteRestApiReturnedError`。

```typescript
import { OntologyEditFunction, isOk } from "@foundry/functions-api";
import { MyDictionarySource } from "@foundry/external-systems/sources";

export class MyFunctions {

    @OntologyEditFunction()
    public async defineWords(words: string[]): Promise<void> {

        const results = await Promise.all(words.map(word => MyDictionarySource.webhooks.GetDefinition.call({
            wordToDefine: word
        })));

        results.forEach((result, i) => {
            if (isOk(result)) {
                const output = result.value.output;
                output.dictionary_definitions.forEach(definitions_for_word => {
                    definitions_for_word.meanings.forEach(meaning => {
                        meaning.definitions.forEach(def_for_part_of_speech => {
                            console.log(`Found a ${meaning.partOfSpeech} definition for "${words[i]}": ${def_for_part_of_speech.definition}`);
                        })
                    })
                });
            } else {
                if (result.error.name === "RemoteRestApiReturnedError") {
                    console.log(`ERROR: ${words[i]} could not be defined`, result.error.message);
                }
            }
        });
    }
}
```

将 `["asdf", "shire"]` 传入上述函数后，会返回以下结果：

```
LOG [2023-07-28T15:38:47.263Z] ERROR: asdf could not be defined Request returned an unsuccessful response code: 404 Response body: {"title":"No Definitions Found","message":"Sorry pal, we couldn't find definitions for the word you were looking for.","resolution":"You can try the search again at later time or head to the web instead."}
LOG [2023-07-28T15:38:47.264Z] Found a noun definition for "shire": Physical area administered by a sheriff.
LOG [2023-07-28T15:38:47.264Z] Found a noun definition for "shire": Former administrative area of Britain; a county.
LOG [2023-07-28T15:38:47.264Z] Found a noun definition for "shire": The general area in which a person lives or comes from, used in the context of travel within the United Kingdom.
LOG [2023-07-28T15:38:47.264Z] Found a noun definition for "shire": A rural or outer suburban local government area of Australia.
LOG [2023-07-28T15:38:47.264Z] Found a noun definition for "shire": A shire horse.
LOG [2023-07-28T15:38:47.264Z] Found a verb definition for "shire": To (re)constitute as one or more shires or counties.
```

## 限制

目前，在本体编辑函数中可以发起的请求数量不受限制，但现有的[函数资源限制](/docs/foundry/functions/manage-functions/#enforced-limits)]仍然适用。[Webhook 限制](/docs/foundry/data-connection/webhooks-reference/#limits)]也同样生效。

函数目前支持使用以下输入和输出类型的 Webhook：

* 附件
* 布尔值
* 整数
* 长整数
* 双精度数
* 字符串
* 可选值
* 日期
* 时间戳
* 列表
* 枚举（允许的 String 类型值的列表）
* 包含或不包含预期字段的记录

从 `@Query` 函数调用 Webhook 时，该 Webhook 必须仅执行不会改变外部系统的 `Read API` 调用。查询函数经常会被重试或在页面加载时静默执行，因此无法提供 `@OntologyEditFunction` 所能实现的同等程度、结构化且明确的执行过程。配置 Webhook 时，您可以使用 `Read API` 或 `Write API` 选项，指定是否可以从查询函数中安全执行。

### 不支持的 Webhook 功能

* 将 `OR` 类型用作输入或输出参数的 Webhook 目前不受支持。不会为这些 Webhook 生成代码。

## 处理函数和 Webhook 中的版本变更

函数和 Webhook 都有版本，调用方可以调用函数或 Webhook 的任意版本。函数发布时，当时可用的最新 Webhook 版本将被固定并关联到该函数。

在 [Code Repositories](/docs/foundry/code-repositories/overview/) 应用程序]中打开函数存储库时，用于自动补全的生成代码绑定将始终使用最新版本的 Webhook。该 Webhook 版本显示在左侧的 **资源导入** 侧面板中。


:::callout{theme="success"}
在发布依赖其功能的函数之前，请确保 Webhook 稳定。
:::

更改 Webhook 或函数后，请记得重新发布函数，并将用户升级到新版本。此前已发布并固定的函数版本仍可供使用。

## 权限

下表汇总了编写、发布和使用外部函数所需的权限。

| 操作 | 用户 | 所需权限 |
|--------|------|---------------------|
| 将 Webhook 导入函数存储库 | 函数编辑者 | 对该 Webhook 拥有 `webhooks:editor` 权限；该权限授予 **Editor** 默认角色。 |
| 发布调用 Webhook 的函数 | 函数编辑者 | 对源拥有 `webhooks:execute` 权限；该权限仅授予 **Owner** 和 **Editor** 默认角色。 |
| 配置操作以使用调用 Webhook 的 `@OntologyEditFunction()` | 操作编辑者 | 对 Webhook 拥有 `webhooks:grant-action-validated-execution` 权限，并对函数拥有 `Viewer` 权限 |
| 从 Workshop 执行 `@Query()` Webhook | 最终用户 | 对源拥有 `webhooks:execute` 权限；该权限仅授予 `Owner` 和 `Editor` 默认角色。 |
| 从操作执行 `@OntologyEditFunction()` | 最终用户 | 用户必须满足该操作的[提交条件](/docs/foundry/action-types/submission-criteria/)]。在此情况下，不会检查用户对源、Webhook 或函数的权限。创建和管理操作的用户必须确保正确配置了提交条件。 |

## 监控、故障排除和调试

使用以下平台工具深入了解函数中的 Webhook 执行情况：

* [Webhook 执行历史记录](/docs/foundry/data-connection/webhooks-reference/#webhook-history)]：在[数据连接](/docs/foundry/data-connection/overview/)]中查看单个 Webhook 时，可在 **历史记录** 选项卡中获取。
* 函数使用历史记录：可在[本体管理器](/docs/foundry/ontology-manager/overview/)]中查看，其中展示了函数执行的历史记录，包括输入、输出以及触发函数的用户。
* [函数指标](/docs/foundry/functions/function-metrics/)]：显示函数的近实时成功/失败计数和 P95 执行时长。
* [函数代码编写预览](/docs/foundry/functions/foo-getting-started/#test-in-live-preview)]：提供性能分析、调试输出等信息。

## 最佳实践

我们建议在使用外部源从函数调用 Webhook 时遵循以下最佳实践：

* 在尝试于函数中使用这些 Webhook 之前，请使用数据连接中的[测试 Webhook 侧面板](/docs/foundry/data-connection/webhooks-setup/#test-the-webhook)]充分测试这些 Webhook。
* 尽可能使用带有预期字段的 Webhook 输入和输出 `record` 类型参数。使用显式类型而非 JSON，可以降低函数代码抛出意外运行时错误的可能性。
* 使用从 `@foundry/functions-api` 导出的 `isOk` 和 `isErr` 内置函数检查成功和错误状态，并通过 name 字段确定错误类型。
* 如果用户要在单次函数调用中同时写入外部系统和本体，请注意，即使对外部系统的写入成功，对本体的写入仍可能失败。务必采取相应措施处理此类不一致情况，并在必要时让用户能够查看其对两个系统的修改状态。
