<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/
  原文标题: Documentation | Semantic search > Use Palantir-provided models to create a semantic search workflow
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# 使用 Palantir 提供的模型创建语义搜索工作流

:::callout{theme="neutral"}
要使用 Palantir 提供的语言模型，必须先在您的租户（Palantir 实例）上[启用 AIP](/docs/foundry/aip/enable-aip-features/)。您还必须拥有使用 [AIP 开发人员能力](/docs/foundry/platform-overview/aip-capabilities/)的权限。使用自定义模型？请改为参阅[使用自定义模型创建语义搜索工作流](/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow/)]。
:::

本页介绍如何使用 [Palantir 提供的嵌入模型](/docs/foundry/aip/supported-llms/)构建一个概念性的端到端语义搜索工作流。

## 说明

首先，您需要生成嵌入向量，并将其存储在带有 [`vector`类型](/docs/foundry/object-link-types/property-metadata/#property-base-types-with-limited-support)的对象类型中。然后，您可以在 [Workshop](/docs/foundry/workshop/overview/)中设置语义搜索工作流、构建 [AIP Chatbot Workshop 小组件](/docs/foundry/workshop-widgets/aip-chatbot/)解决方案，或者创建自定义语义搜索函数，以供 [Workshop](/docs/foundry/workshop/overview/)和 [AIP Logic](/docs/foundry/logic/overview/)使用。

前置条件：

* [生成嵌入向量并创建对象类型](#generate-embeddings-and-create-object-type)]

可选方案：

* [在 Workshop 中使用 KNN 对象集创建简单的语义搜索工作流（无代码）](#create-a-simple-semantic-search-workflow-within-workshop-using-a-knn-object-set-no-code)]
* [启用 AIP Chatbot 以对对象进行语义搜索（无代码）](#use-aip-chatbot-no-code)]
* [创建用于在 Workshop 和/或 AIP Logic 中跨对象进行语义搜索的函数](#create-a-function-to-semantically-search-across-objects-for-use-in-workshop-andor-aip-logic)]

## 生成嵌入向量并创建对象类型

我们将使用 [Pipeline Builder](/docs/foundry/pipeline-builder/overview/)，通过 [**文本嵌入向量表达式](/docs/foundry/pipeline-builder/pipeline-builder-aip/#text-to-embeddings)]将数据集中的文本嵌入为向量。该表达式接受一个字符串，并使用 Palantir 提供的模型之一将其转换为向量；在本例中，该模型是 `text-embedding-ada-002`嵌入模型。


随后，可以将这些嵌入向量作为向量属性添加到本体中。


如果您希望对使用 Palantir 提供模型生成嵌入向量的过程进行更多控制，请参阅 [Python 转换中的语言模型](/docs/foundry/transforms-python-spark/palantir-provided-models/#embeddings)]。

## 在 Workshop 中使用 KNN 对象集创建简单的语义搜索工作流（无代码）

:::callout{theme="neutral"}
KNN 对象集无法按相关性排序。如果您需要有序结果，请使用 TypeScript v1 或 TypeScript v2 的[函数方案](#create-a-function-to-semantically-search-across-objects-for-use-in-workshop-andor-aip-logic)。两个版本均支持按相关性排序。
:::

在 [Workshop](/docs/foundry/workshop/overview/)中配置 [KNN 对象集（TSv1）](/docs/foundry/functions/api-object-sets/#k-nearest-neighbors-knn)]是一种无需编写代码即可构建语义搜索工作流的简单方式。

1. 创建一个对象集[变量](/docs/foundry/workshop/concepts-variables/)]，并选择包含嵌入向量属性的对象类型。
2. 选择“过滤”`+ On a property`选项，然后从菜单中的属性列表中选择您的嵌入向量属性。
3. 选择后，应显示 K 近邻配置。如果未显示此配置，请验证您选择的属性是否为嵌入向量属性。


在此面板中，你可以配置：

* **K 值：** 一个介于 1 到 100 之间的数字，用于指定语义搜索返回的对象数量。
* **查询：** 执行语义搜索时用作查询的字符串变量。

4. 接下来，创建一个[文本输入](/docs/foundry/workshop-widgets/text-input/)]小组件，并将其输出变量添加到上面看到的 KNN 查询选项中。
5. 最后，添加一个[对象表](/docs/foundry/workshop-widgets/object-table/)]小组件，并将其输入变量配置为新创建的 [KNN 对象集](/docs/foundry/functions/api-object-sets/#k-nearest-neighbors-knn)]。


如需了解更多自定义的语义搜索逻辑，请参阅[有关函数的章节](#create-a-function-to-semantically-search-across-objects-for-use-in-workshop-andor-aip-logic)]。

## 使用 AIP 聊天机器人（无代码）

在 [AIP Chatbot Studio](/docs/foundry/chatbot-studio/overview/)]中创建的 AIP 聊天机器人（以前称为 AIP 智能体）适合用于开始对对象进行语义搜索，因为它们不需要任何代码。详细了解[如何通过更精细地控制功能来集成语义搜索](#create-a-function-to-semantically-search-across-objects-for-use-in-workshop-andor-aip-logic)]。

按照[入门](/docs/foundry/chatbot-studio/getting-started/)]指南中的说明创建 AIP 聊天机器人，并添加[本体上下文](/docs/foundry/chatbot-studio/retrieval-context/#ontology-context)]或一个**本体语义搜索**[工具](/docs/foundry/chatbot-studio/tools/#types-of-tools)]。完成这一初始设置后，你就可以要求 AIP 聊天机器人在对象中执行语义搜索。

## 创建函数，以跨对象执行语义搜索并用于 Workshop 和/或 AIP 逻辑

创建一个[函数仓库](/docs/foundry/functions/getting-started/)]，并创建一项用于查询对象类型的函数。其目标是获取用户输入，并在该对象类型上执行 [KNN 搜索](/docs/foundry/functions/api-object-sets/#k-nearest-neighbors-knn)]。在 TypeScript v1 中，首先使用之前使用的同一款 Palantir 提供的模型生成向量。要了解如何将 Palantir 提供的模型导入 TypeScript v1 函数，请参阅 [TypeScript v1 函数中的语言模型](/docs/foundry/functions/language-models/#embeddings)]。TypeScript v2 和 Python 接受文本形式的查询，具体如下所述。

:::callout{theme="warning" title="为函数启用向量属性"}
继续操作前，请确保 Functions 代码仓库中的 `functions.json` 文件中存在 `"enableVectorProperties": true` 条目。如果不存在该条目，请将其添加到 `functions.json` 中并提交更改，然后继续操作。如需进一步协助，请联系你的 Palantir 代表。<br><br>
`functions.json`配置文件是 TypeScript v1 仓库的构件。对于 TypeScript v2 或 Python 仓库，没有关于等效向量属性设置的文档，因此不要假设该条目也适用于它们。如果在 TypeScript v2 或 Python 仓库中 KNN 搜索失败，请联系你的 Palantir 代表。
:::

### 语义搜索函数示例

本节中的代码示例提供 [TypeScript v1](/docs/foundry/functions/typescript-v1-getting-started/)、[TypeScript v2](/docs/foundry/functions/typescript-v2-getting-started/) 和 Python 函数版本；请选择与您的函数版本对应的选项卡。TypeScript v1 将每个函数定义为导出类上的方法，对该方法应用 `@Function()` 装饰器（来自 `@foundry/functions-api`），并通过 `Objects.search()` 查询 Palantir 本体（Ontology）。TypeScript v2 使用 `export default` 定义函数，从 `@osdk/functions` 导入类型，并通过作为参数传入的[本体 SDK](/docs/foundry/ontology-sdk/typescript-osdk/)客户端查询本体。Python 使用 `@function` 装饰器，并在函数体中构造一个本体 SDK 客户端。有关完整对比，请参阅 [TypeScript v1 与 TypeScript v2 对比](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)。

这三种版本的区别在于查询嵌入向量的生成位置，以及函数的定义位置：

* **TypeScript v1** 使用 Palantir 提供的嵌入模型直接嵌入查询本身，然后将生成的向量传递给 `nearestNeighbors`。该函数是导出类上的方法，通常定义在 `functions-typescript/src/index.ts` 中。
* **TypeScript v2** 将用户的文本直接传递给 `nearestNeighbors`，该参数接受查询向量或查询文本。无需单独调用嵌入模型，因此两步工作流可简化为一步。该函数必须是 `typescript-functions/src/functions` 目录中某个文件的默认导出，并且文件名必须与函数名匹配；完整要求请参阅[编写函数](/docs/foundry/functions/typescript-v2-getting-started/#write-a-function)]。
* **Python** 同样通过 [`nearest_neighbors`](/docs/foundry/ontology-sdk/python-osdk-migration/#nearest-neighbor-object-set-filtering) 接受文本形式的查询。该方法仍是一项测试版功能，因此函数使用 `@function(beta=True)` 声明。

如 TypeScript v1 示例通过 `TextEmbeddingAda_002.createEmbeddings` 所做的那样，将嵌入向量生成作为单独的步骤，目前没有提供有文档说明的 TypeScript v2 等效方案。此工作流也不需要等效方案，因为查询文本会在 KNN 搜索期间生成嵌入向量。如需在 TypeScript v2 或 Python 函数中出于其他用途直接调用 Palantir 提供的模型，请参阅 [TypeScript v2 和 Python 函数中的语言模型](/docs/foundry/functions/language-models-python-tsv2/)。

两个 TypeScript 版本的邻居数量上限不同。TypeScript v1 将 k 值限制在 `0 < K <= 100` 范围内，而 TypeScript v2 的 `numNeighbors` 参数接受 `1` 到 `500` 之间的值。

TypeScript v1 在选取前 k 个结果之前，会通过单独的 `.orderByRelevance()` 调用对匹配项进行排序。TypeScript v2 通过向 `fetchPage()` 传入 `$orderBy: "relevance"` 来请求按相关性排序。Python 没有提供有文档说明的等效方案；传递给搜索的邻居数量将限制结果数量。Python [`nearest_neighbors`](/docs/foundry/ontology-sdk/python-osdk-migration/#nearest-neighbor-object-set-filtering) 方法返回的对象还包含一个 `_score` 字段。

下面的 TypeScript v2 和 Python 示例接受与 TypeScript v1 示例相同的查询文本和邻居数量，并返回最近的对象。TypeScript v2 函数还会将一个本体 SDK 客户端作为其第一个参数接收。

在下面的每个代码片段中，请将所有 `ObjectApiName` 替换为您唯一的对象类型。该标识符有时可能以 `objectApiName` 的形式出现，首字母为小写。

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";
import { Objects, ObjectApiName } from "@foundry/ontology-api";
import { TextEmbeddingAda_002 } from "@foundry/models-api/language-models"

export class MyFunctions {
    @Function()
    public async findRelevantObjects(
        query: string,
        kValue: Integer,
    ): Promise<ObjectApiName[]> {
        if (query.length < 1) {
            return []
        }
        const embedding = await TextEmbeddingAda_002.createEmbeddings({inputs: [query]}).then(r => r.embeddings[0]);

        return Objects.search()
                    .objectApiName()
                    .nearestNeighbors(obj => obj.embeddings.near(embedding, {kValue: kValue}))
                    .orderByRelevance()
                    .take(kValue);
    }
}
```

```typescript tab="TypeScript v2"
import { Client, Osdk } from "@osdk/client";
import { Integer } from "@osdk/functions";
import { ObjectApiName } from "@ontology/sdk";

export default async function findRelevantObjects(
    client: Client,
    query: string,
    kValue: Integer,
): Promise<Osdk.Instance<ObjectApiName>[]> {
    if (query.length < 1) {
        return [];
    }

    // nearestNeighbors embeds the query text, so no separate embedding call is needed.
    const page = await client(ObjectApiName)
        .nearestNeighbors(query, kValue, "embeddings")
        .fetchPage({ $pageSize: kValue, $orderBy: "relevance" });

    return page.data;
}
```

```python tab="Python"
from functions.api import function, Integer
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import ObjectApiName


@function(beta=True)
def find_relevant_objects(query: str, k_value: Integer) -> list[ObjectApiName]:
    if len(query) < 1:
        return []

    client = FoundryClient()
    # nearest_neighbors embeds the query text, so no separate embedding call is needed.
    return list(
        client.ontology.objects.ObjectApiName.nearest_neighbors(
            query=query,
            num_neighbors=k_value,
            vector_property=ObjectApiName.object_type.embeddings,
        )
    )
```

现在，我们已经拥有了一个可以通过语义搜索使用自然语言查询对象的函数。请记得[发布该函数](/docs/foundry/functions/getting-started/#publish-your-functions)，以便在 Foundry 的任何位置使用该函数。

### 在 Workshop 中使用语义搜索函数

1. 首先[创建 Workshop 应用](/docs/foundry/workshop/getting-started/)。
2. 添加一个[文本输入组件](/docs/foundry/workshop-widgets/text-input/)]，用作已发布的 KNN 文档获取函数的输入。
3. 添加一个[对象列表组件](/docs/foundry/workshop-widgets/object-list/)]，其输入为[由该函数生成的对象集](/docs/foundry/workshop/functions-use/#function-backed-variables-in-workshop)]和所选输入项，如下所示：


4. 将近邻数量（TypeScript 中为 `kValue`，Python 中为 `k_value`）设置为您希望返回的结果数量，但不得超过上述限制。TypeScript v1 还受到[指定限制](/docs/foundry/functions/api-object-sets/#k-nearest-neighbors-knn)]的约束。

### 在 AIP Logic 中使用语义搜索函数

将已发布的函数作为 AIP Logic 中的[工具](/docs/foundry/logic/getting-started/#use-a-logic-function)]添加。使用类似于以下内容的提示词，指示语言模型使用该工具：

> 使用 findRelevantObjects 工具，将 `kValue` 设置为 5，以查找最相关的对象。请记得在使用该工具时为查询内容添加引号。
