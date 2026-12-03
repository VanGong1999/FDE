<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/language-models/
  原文标题: Documentation | Models > Language models in TypeScript v1 functions
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# TypeScript v1 函数中的语言模型

:::callout{theme="warning"}
本页介绍 TypeScript v1 函数。对于 TypeScript v2 或 Python，请参阅 [TypeScript v2 和 Python 函数中的语言模型](/docs/foundry/functions/language-models-python-tsv2/)]。若要使用本体 SDK 和可配置的资源请求，请[迁移到 TypeScript v2](/docs/foundry/functions/typescript-v2-migration/)]。
:::

Palantir 提供了一组可在函数中使用的大语言模型。了解有关 [Palantir 提供的大语言模型](/docs/foundry/aip/supported-llms/)]的更多信息。

## 前置条件

若要使用 Palantir 提供的大语言模型，请确保：

* [您的注册环境已启用 AIP](/docs/foundry/aip/enable-aip-features/)]。
* 您拥有使用 [AIP 构建器功能](/docs/foundry/aip/aip-features/#aip-applications-and-builder-capabilities)]的权限。

## 导入语言模型

若要开始使用语言模型，您必须按照以下步骤，将特定模型导入到编写函数的代码仓库中：

1. 导航并打开 **模型导入** 侧面板，查看所有已导入的模型。


2. 若要导入新的语言模型，请在 **资源导入** 面板右上角选择 **添加**，然后选择 **模型**。这将打开一个新窗口，其中可查看您有权使用的 Palantir 提供的模型。


3. 您还会看到一个标签页，其中可查看通过 Modeling Objectives 应用程序或之前进行的直接模型部署所创建的自定义模型。有关如何使用这些模型的更多信息，请参阅[模型函数](/docs/foundry/functions/functions-on-models/)文档。

4. 选择要导入的模型，然后选择 **确认选择**，将模型导入仓库。任务运行器将执行 `localDev` 任务，生成用于与这些模型交互的代码绑定。

5. 导入语言模型后，在侧边栏中选择该模型，查看此模型提供的详细功能。您还可以复制代码片段，以帮助您导入模型并编写使用该模型的函数。


## 编写使用语言模型的函数

此时，您可以使用已导入的语言模型编写函数。在本例中，假设您已导入 GPT-4.1。

首先，在文件中添加以下导入语句：

```typescript
import { Function, Uses } from "@foundry/functions-api";
import { Gpt41 } from "@foundry/languagemodelservice/models";
```

每个语言模型都会提供一组具有强类型输入和输出的生成方法。例如，GPT-4.1 模型提供 `createChatCompletion`、`createChatVisionCompletion` 和 `createChatCompletionStreamed`，作为与该模型交互的不同 API。导入模型的后续版本可能会扩展功能列表。

Foundry 必须知道您从已发布函数中调用了哪些模型方法。静态分析会自动检测大多数调用；如果静态分析未检测到某次调用，则会引发运行时错误，提示您添加 `@Uses` 装饰器，以扩充自动检测到的使用信息。请在该装饰器的 `queries` 键下声明模型方法，如下所示，也如模型详情面板中的代码片段所示。

在以下示例中，所提供的 GPT-4.1 模型用于对用户提供的一段文本或一张图片执行简单的情感分析。该函数会将文本分类为 "Good"、"Bad" 或 "Uncertain"。

```typescript

const SYSTEM_PROMPT =
    "Provide an estimation of the sentiment the text the user has provided. \
You may respond with either Good, Bad, or Uncertain. Only choose Good or Bad if you are overwhelmingly \
sure that the text is either good or bad. If the text is neutral, or you are unable to determine, choose Uncertain.";

export class MyFunctions {
    @Function()
    @Uses({ queries: [Gpt41.createChatCompletion] })
    public async llmFunction_createChatCompletion(userPrompt: string): Promise<string | undefined> {
        const response = await Gpt41.createChatCompletion({
            messages: [
                {
                    role: "SYSTEM",
                    content: SYSTEM_PROMPT,
                },
                {
                    role: "USER",
                    content: userPrompt,
                },
            ],
            params: {
                temperature: 0,
            },
        });
        return response.type === "ok" ? response.value.completion : "error";
    }

    @Function()
    @Uses({ queries: [Gpt41.createChatVisionCompletion] })
    public async llmFunction_createChatVisionCompletion(
        userPrompt: string,
        pngBase64String: string,
    ): Promise<string | undefined> {
        const response = await Gpt41.createChatVisionCompletion({
            messages: [
                {
                    role: "USER",
                    content: [
                        { type: "text", text: userPrompt },
                        {
                            type: "genericMedia",
                            genericMedia: {
                                mimeType: "IMAGE_PNG",
                                // Base64 encoded PNG String
                                content: pngBase64String,
                            },
                        },
                    ],
                },
            ],
            params: {
                temperature: 0,
            },
        });
        return response.type === "ok" ? response.value.completion : "error";
    }
}
```

此函数随后可在整个平台中使用。

[`@Uses` 装饰器](/docs/foundry/functions/query-functions/#call-a-query-function)]也适用于已导入的模型。在 `queries` 下声明这些调用，例如 `@Uses({ queries: [Gpt41.createChatCompletion] })`。

## 嵌入向量

除了生成式语言模型之外，Palantir 还提供可用于生成嵌入向量的模型。简单示例如下：

```typescript
@Function()
@Uses({ queries: [Textembedding3large.createEmbeddings] })
public async llmFunction_embeddings(inputs: string[]): Promise<Double[][]> {
    const response = await Textembedding3large.createEmbeddings({ inputs });
    return response.type === "ok" ? response.value.embeddings : [[]];
}
```

这最常用于执行[语义搜索](/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/)]工作流。

## 升级函数中的旧版语言模型

函数中的更新版语言模型提供更高级的能力，例如更好地支持视觉和流式处理。我们强烈建议升级您的仓库，以利用最新的 AIP 功能。如果您使用的是未导入任何[旧版语言模型](/docs/foundry/functions/language-models-legacy/)]的新仓库，可以跳过以下步骤。

:::callout{theme="warning"}
以下过程将导致代码仓库在编译时中断，因为代码语法将发生更新。请参阅侧边栏中各个更新模型的代码片段，以更新您的代码。
:::

1. 如果您已导入现有的[旧版语言模型](/docs/foundry/functions/language-models-legacy/)]，侧边栏中将出现升级警告图标。点击**选择导入项**以打开模型导入对话框。


2. 在模型导入对话框中，选择 **修复** 以移除所有已弃用的旧版语言模型。


3. 重新选择要迁移至更新后语言模型版本的模型。你可以在对话框中央的详细信息面板中查看此版本支持的其他功能。


4. 现在，你可以在侧边栏中查看更新后的模型导入项。选择某个模型后，会显示一个详细信息面板，其中包含代码片段，帮助你更新代码以利用这些附加功能。


## 性能注意事项

某些模型可能会设有速率限制，从而限制在特定时间段内可传入的 token 数量。该限制将与适用于函数的所有标准限制一并执行。

***

> 注意：AIP（AI 平台）功能的可用性可能会发生变化，并且可能因客户而异。
