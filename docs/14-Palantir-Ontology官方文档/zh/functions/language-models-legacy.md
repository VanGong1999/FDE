<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/language-models-legacy/
  原文标题: Documentation | Models > Legacy language models in functions
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 函数中的旧版语言模型

:::callout{theme="warning" title="旧版"}
本页介绍函数中的**旧版**语言模型。对于 TypeScript v2 和 Python，请参阅[使用代理端点和模型别名的工作流](/docs/foundry/functions/language-models-python-tsv2/)。更新后的 [TypeScript v1 语言模型](/docs/foundry/functions/language-models/) 支持视觉和流式传输等能力。要使用更新后的 TypeScript v1 模型，请遵循[升级说明](/docs/foundry/functions/language-models/#upgrade-from-legacy-language-models-within-functions)。
:::

Palantir 提供了一组可在函数中使用的语言模型。[详细了解 Palantir 提供的大语言模型（LLM）](/docs/foundry/aip/supported-llms/)。

## 前置条件

要使用 Palantir 提供的语言模型，请确保：

* [你的租户已启用 AIP（AI 平台）](/docs/foundry/aip/enable-aip-features/)。
* 你拥有使用 [AIP 构建器功能](/docs/foundry/aip/aip-features/#aip-applications-and-builder-capabilities) 的权限。

## 导入语言模型

要开始使用语言模型，你必须按照以下步骤，将特定模型导入编写函数的代码存储库：

1. 进入并打开 **模型导入** 侧面板，以查看所有已导入的模型。


2. 要导入新的语言模型，请选择 **资源导入** 面板右上角的 **添加**，然后选择 **模型**。这会打开一个新窗口，你可以在其中查看 Palantir 提供的可用模型。


3. 你还会看到一个选项卡，可在其中查看此前通过 Modeling Objectives 应用或直接部署模型创建的自定义模型。有关使用这些模型的更多信息，请参阅[模型函数](/docs/foundry/functions/functions-on-models/)文档。

4. 选择要导入的模型，然后选择 **确认选择**，将这些模型导入你的代码存储库。任务运行器将执行 `localDev` 任务，生成用于与这些模型交互的代码绑定。

5. 导入语言模型后，你现在可以将以下导入语句添加到代码存储库中使用这些模型，并将 GPT\_4o 替换为你已导入代码存储库的语言模型名称：

```typescript
import { GPT_4o } from "@foundry/models-api/language-models"
```

## 编写使用语言模型的函数

现在，我们可以编写使用已导入语言模型的函数。本例假设我们已按上述方式导入了 GPT\_4o。

我们首先在文件中添加以下导入语句：

```typescript
import { GPT_4o } from "@foundry/models-api/language-models"
```

每个语言模型都会生成相应的方法，这些方法支持强类型输入和输出。例如，GPT\_4o 模型提供 createChatCompletion 方法，用户可以通过该方法传入一组消息以及其他参数，以修改模型行为，例如温度或最大 token 数。

在下面的示例中，我们使用提供的 GPT\_4o 模型，对用户提供的一段文本进行简单的情感分析。该函数会将文本分类为 "良好"、"不佳" 或 "不确定"。

```typescript
@Function()
public async sentimentAnalysis(userPrompt: string): Promise<string> {
    const systemPrompt = "Provide an estimation of the sentiment the text the user has provided. \
    You may respond with either Good, Bad, or Uncertain. Only choose Good or Bad if you are overwhelmingly \
    sure that the text is either good or bad. If the text is neutral, or you are unable to determine, choose Uncertain."

    const systemMessage = { role: "SYSTEM", contents: [{ text: systemPrompt }] };
    const userMessage = { role: "USER", contents: [{ text: userPrompt }] };
    const gptResponse = await GPT_4o.createChatCompletion({messages: [systemMessage, userMessage], params: { temperature: 0.7 } });
    return gptResponse.choices[0].message.content ?? "Uncertain";
}
```

随后，此函数便可在整个平台中使用。

## 嵌入向量

除了生成式语言模型之外，Palantir 还提供可用于生成嵌入向量的模型。简单示例如下：

```typescript
@Function()
public async generateEmbeddingsForText(inputs: string[]): Promise<Double[][]> {
    const response = await TextEmbeddingAda_002.createEmbeddings({ inputs });
    return response.embeddings;
}
```

这最常用于执行[语义搜索](/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/)]工作流。

## 性能注意事项

某些模型可能设有速率限制，从而限制在一定时间内可传入的 token 数量。此限制将与适用于函数的所有标准限制一并强制执行。

***

注意：AIP 功能可能会发生变化，且不同客户之间可能存在差异。
