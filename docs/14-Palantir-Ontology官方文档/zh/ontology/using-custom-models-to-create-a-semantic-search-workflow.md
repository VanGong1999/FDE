<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow/
  原文标题: Documentation | Semantic search > Use custom models to create a semantic search workflow
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# 使用自定义模型创建语义搜索工作流

:::callout{theme="warning"}
本教程适用于使用非 Palantir 提供的嵌入模型的用户，但该工作流已不再推荐。请参阅 [Palantir 提供的模型](/docs/foundry/aip/supported-llms/)]列表以及 [Palantir 提供的模型语义搜索教程](/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/)。
:::

本页将介绍如何构建一个概念性的端到端文档搜索服务：在给定提示词时，该服务能够检索相关文档。该服务将使用 [Foundry 建模目标](/docs/foundry/model-integration/objectives/)]对文档进行嵌入，并将其特征提取为向量。这些文档及其嵌入向量将存储在一个带有向量属性的对象类型中。

在本示例中，我们首先在 Foundry 中设置一个模型，并创建一个用于生成嵌入向量的数据管道。随后，我们将创建一个新的对象类型和一个函数，通过自然语言查询该对象类型。

我们从一个当前包含已解析文档及元数据的数据集开始，例如 `Document_Content` 和 `Link`。接下来，我们将从 `Document_Content` 生成嵌入向量，以便通过语义搜索对其进行查询。


如需了解 KNN 功能的详细信息，请查阅 Foundry 文档中的 [对象上的 KNN 函数（TSv1）](/docs/foundry/functions/api-object-sets/#k-nearest-neighbors-knn)]部分。

:::callout{theme="success" title="值替换"}
在此工作流的各个步骤中，您都可以替换为自己选择的值，只要每个实例中的取值保持一致即可。例如，`ObjectApiName` 的每个实例始终替换为 `Document`。<br><br>
您必须替换的值为：

* `ObjectApiName`：唯一 ObjectType 的标识符，在本例中为 `Document`。*注意：*该标识符有时会显示为 `objectApiName`，其首字母采用小写形式。
* `ModelApiName`：包装模型的函数的标识符。*注意：*该标识符有时会显示为 `modelApiName`，其首字母采用小写形式。
* `OutputDatasetRid`：[嵌入转换](#1-create-embeddings-using-models-in-foundry)]输出数据集的标识符。
* `InputDatasetRid`：[嵌入转换](#1-create-embeddings-using-models-in-foundry)]输入数据集的标识符。
* `ModelRid`：用于 [嵌入转换](#1-create-embeddings-using-models-in-foundry)]以及[创建实时建模部署](#3-create-a-live-modeling-deployment)]的模型的标识符。
:::

## 1. 使用 Foundry 中的模型创建嵌入向量

在 Foundry 中创建模型嵌入向量有多种方式。在本示例中，我们将创建一个转换，用于与[导入的开源模型](/docs/foundry/integrate-models/import-huggingface-models/)]进行交互。我们将使用 `all-MiniLM-L6-v2` 模型，这是一种通用的文本嵌入模型，将创建维度（大小）为 384 的向量。可以将此模型替换为任何其他现有模型，只要其输出的向量与 [Foundry 本体（Ontology） `vector`]类型](/docs/foundry/object-link-types/property-metadata/#property-base-types-with-limited-support)兼容即可。如需导入新的开源模型，请参阅我们的 [Hugging Face 模型文档](/docs/foundry/integrate-models/import-huggingface-models/)]。

以下代码要求该模型公开一个 API，其表格输入包含一个 `text` 字符串列，表格输出则包含一个由 `embedding` 浮点数列表构成的列。有关定义模型 API 的更多详细信息，请参阅[模型适配器 API 文档](/docs/foundry/integrate-models/model-adapter-api/)]。

```python
import palantir_models as pm


class EmbeddingModelAdapter(pm.ModelAdapter):
    ...

    @classmethod
    def api(cls):
        inputs = {
            "inference_data": pm.Pandas(columns=[("text", str)])
        }
        outputs = {
            "output_data": pm.Pandas(columns=[("text", str), ("embedding", list[float])])
        }
        return inputs, outputs
```

下面的转换会将数据传入模型以返回 `embedding`，然后将 `embedding` 值（双精度数组）转换为浮点数，以匹配向量嵌入所需的类型。

需要考虑以下几点：

* `schema` 变量中的每个 `StructField` 都对应于已处理输入数据集中的一个列（`InputDatasetRid`），以及模型添加的 `embedding` 列。
* 处理大规模数据时，如果使用的 Pandas dataframe 过大，转换可能会失败。在这种情况下，必须在 Spark 中执行转换。
* 可以利用图形处理单元（GPU）来提高转换生成嵌入向量的速度。为转换添加 `@configure` 装饰器即可使用 GPU。如果您希望在您的环境中启用此功能，请联系 Palantir 代表。

下面展示了转换示例：

```python
from transforms.api import configure, transform, Input, Output
from palantir_models.transforms import ModelInput
from pyspark.sql.functions import pandas_udf, PandasUDFType
from pyspark.sql.types import StructType, StructField, IntegerType, StringType, FloatType, ArrayType
import numpy as np


@configure(profile=["DRIVER_GPU_ENABLED"]) # Remove this line if GPUs have not been enabled in your environment
@transform(
    dataset_out=Output("OutputDatasetRid"),
    dataset_in=Input("InputDatasetRid"),
    embedding_model=ModelInput("ModelRid")
)
def compute(ctx, dataset_out, dataset_in, embedding_model):
    # Match input column of model
    spark_df = dataset_in.dataframe().withColumnRenamed("Document_Content", "text")

    def embed_df(df):
        # Create embeddings
        output_df = embedding_model.transform(df).output_data
        # Cast to float array
        output_df["embedding"] = output_df["embedding"].apply(lambda x: np.array(x).astype(float).tolist())
        # drop unnecessary column
        return output_df.drop('inference_device', axis=1)

    # Updated schema
    schema = StructType([
        StructField("UID", IntegerType(), True),
        StructField("Category", StringType(), True),
        StructField("text", StringType(), True),
        StructField("Link", StringType(), True),
        StructField("embedding", ArrayType(FloatType()), True)
    ])

    udf = pandas_udf(embed_df, returnType=schema, functionType=PandasUDFType.GROUPED_MAP)
    output_df = spark_df.groupBy('UID').apply(udf)

    # Write the output DataFrame
    dataset_out.write_dataframe(output_df)
```

接下来，我们需要使用实时建模部署，基于用户查询创建嵌入向量，以便针对现有向量进行搜索。此部分使用的模型应与当前步骤中用于生成初始嵌入向量的模型相同。

## 2. 创建对象类型

至此，我们应该已获得一个新的数据集，其中包含一列使用批处理建模部署生成的浮点向量嵌入向量［来自我们的第一个步骤和上一步骤](#1-create-embeddings-using-models-in-foundry)。接下来，我们将创建对象类型。

我们将对象类型命名为 `Document`，并将 `embedding` 属性设置为 `Vector` 属性类型。这需要配置两个值：

1. **维度：** 即 `embedding` 列中生成的数组长度。
2. **相似性函数：** 用于计算来自不同对象的两个 `embedding` 值之间距离的方法。


一旦创建此对象类型，我们将拥有一个属性（`embedding`），可用于在 `Documentation` 对象中执行语义搜索。

`ObjectApiName` 的值将在对象类型保存后可用，并且可以在已创建对象类型的配置页面中找到。有关更多信息，请参阅文档的[创建对象类型](/docs/foundry/object-link-types/create-object-type/#add-metadata-for-a-new-object-type)部分。

## 3. 创建实时建模部署

现在我们的对象已将嵌入向量作为属性，因此需要以低延迟为用户查询生成嵌入向量。这些嵌入向量将用于查找嵌入向量值相似的对象。为此，请创建一个实时模型部署，以便通过 Functions 快速、低延迟地进行访问。

请查看[在 Modeling Objectives 中配置实时部署的说明](/docs/foundry/manage-models/set-up-live/)]或[直接从模型创建实时部署的说明](/docs/foundry/manage-models/create-a-model-deployment/)]。随后，需要为该模型[发布一个 Function](/docs/foundry/model-integration/model-functions-guide/)]。

## 4. 使用 Functions 在模型上创建嵌入向量

:::callout{theme="warning" title="为 Functions 启用向量属性"}
继续之前，请确保 `"enableVectorProperties": true`、`"enableResourceGeneration": true` 和 `"useDeploymentApiNames": true` 这三个条目*全部*存在于 Functions 代码仓库的 `functions.json` 文件中。如果这些条目不存在，请将其添加到 `functions.json` 中并提交更改，然后再继续操作。如需进一步协助，请联系您的 Palantir 代表。<br><br>
`functions.json` 配置文件是 TypeScript v1 仓库的产物。TypeScript v2 仓库并未记录任何等效的向量属性、资源生成或部署 API 名称设置，因此不要假定这些条目也适用于 TypeScript v2 仓库。如果在 TypeScript v2 仓库中 KNN 搜索失败，请联系您的 Palantir 代表。
:::

本节中的代码示例同时适用于 [TypeScript v1](/docs/foundry/functions/typescript-v1-getting-started/) 和 [TypeScript v2](/docs/foundry/functions/typescript-v2-getting-started/) Functions，配套文字会标明仅存在于其中一个版本的构造。请选择与您的 Function 版本相对应的选项卡。TypeScript v1 将每个 Function 定义为导出类上的一个方法，该方法使用来自 `@foundry/functions-api` 的 `@Function()` 装饰器，并通过 `Objects.search()` 查询本体。TypeScript v2 在各自的文件中使用 `export default` 定义每个 Function，从 `@osdk/functions` 导入类型，并通过[本体 SDK](/docs/foundry/ontology-sdk/typescript-osdk/)]客户端查询本体，该客户端作为第一个参数传入。如需完整比较，请查看 [TypeScript v1 与 TypeScript v2 的比较](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)]。

Python Functions 也支持[模型 Functions](/docs/foundry/functions/functions-on-models/)]和语义搜索，但本教程不包含 Python 示例。

最后一步是创建一个查询此对象类型的 Function。该 Function 接收用户输入，并使用[先前创建的](#3-create-a-live-modeling-deployment)实时建模部署生成向量。随后，它会在该对象类型上执行 [KNN 搜索（TSv1）](/docs/foundry/functions/api-object-sets/#k-nearest-neighbors-knn)]。TSv2 的差异（包括邻居数量边界）将在下方的示例旁进行说明。
下面给出了适用于此用例的示例 Function 及其文件结构。

向量属性的编辑可以通过操作和 Functions 应用。

有关如何在 Function 中使用模型的更多信息，请参阅 [Functions on models 文档](/docs/foundry/functions/functions-on-models/)]。

### 文件结构

下面的文件结构适用于 TypeScript v1 仓库。

```text
|-- functions-typescript
|   |-- src
|   |   |-- tests
|   |   |   |-- index.ts
|   |   |-- index.ts
|   |   |-- semanticSearch.ts
|   |   |-- service.ts
|   |   |-- tsconfig.json
|   |   |-- types.ts
|   |-- functions.json
|   |-- jest.config.js
|   |-- package-lock.json
|   |-- package.json
|-- version.properties
```

TypeScript v2 存储库的布局有所不同。每个函数都必须是 `typescript-functions/src/functions` 中各自文件的默认导出，并且文件名必须与函数名匹配，因此下面的两个搜索函数分别变为 `typescript-functions/src/functions/fetchSuggestedDocuments.ts` 和 `typescript-functions/src/functions/fetchSuggestedDocumentsWithThreshold.ts`。共享的 `types.ts` 和 `service.ts` 模块与 `functions` 目录相邻，位于 `typescript-functions/src` 中。有关完整的 requirements，请参阅[使用 TypeScript v2 函数入门](/docs/foundry/functions/typescript-v2-getting-started/)]。

### functions-typescript/src/types.ts

这些接口是纯 TypeScript 接口，除 `Double` 导入项外，移植到 TypeScript v2 时无需更改；该导入项从 `@foundry/functions-api` 移至 `@osdk/functions`。

```typescript tab="TypeScript v1"
import { Double } from "@foundry/functions-api";

export interface IEmbeddingModel {
    embed: (content: string) => Promise<IEmbeddingResponse>;
}

export interface IEmbeddingResponse {
    text: string
    embedding: Double[]
    inference_device?: string
}

export interface IEmbeddingRequest {
    text: string
}
```

```typescript tab="TypeScript v2"
import { Double } from "@osdk/functions";

export interface IEmbeddingModel {
    embed: (content: string) => Promise<IEmbeddingResponse>;
}

export interface IEmbeddingResponse {
    text: string
    embedding: Double[]
    inference_device?: string
}

export interface IEmbeddingRequest {
    text: string
}
```

### functions-typescript/src/service.ts

TypeScript v1 会直接调用导入的模型函数。TypeScript v2 要求使用[绑定本体的模型函数](/docs/foundry/functions/functions-on-models/#ontology-or-space-bound-functions)]，该函数从生成的本体 SDK 中导入，并通过 `client(ModelApiName).executeFunction()` 调用。`inference_data` 和 `output_data` 键与[第 1 步](#1-create-embeddings-using-models-in-foundry)]中声明的模型 API 相匹配。本体 SDK 客户端在 TypeScript v2 中不会自动注入到环境中，因此下面的服务会通过构造函数接收该客户端，而 `IEmbeddingModel` 接口保持不变。

```typescript tab="TypeScript v1"
// View the Model in the repository's Resource imports sidebar to know which namespace to import it from
import { ModelApiName } from "@{YOUR_NAMESPACE_HERE}/models";
import { IEmbeddingRequest, IEmbeddingResponse } from "./types";

// service to hit model
export class EmbeddingService {
    public async embed(content: string): Promise<IEmbeddingResponse> {
        const request: IEmbeddingRequest = {
                                "text": content,
                            };
        return await ModelApiName([request])
                                 .then((output: any) => output[0]) as IEmbeddingResponse;
    }
}
```

```typescript tab="TypeScript v2"
import { Client } from "@osdk/client";
import { ModelApiName } from "@ontology/sdk";
import { IEmbeddingRequest, IEmbeddingResponse } from "./types";

// service to hit model
export class EmbeddingService {
    constructor(private readonly client: Client) {}

    public async embed(content: string): Promise<IEmbeddingResponse> {
        const request: IEmbeddingRequest = {
            "text": content,
        };
        const modelOutput = await this.client(ModelApiName).executeFunction({
            "inference_data": [request],
        });
        return modelOutput.output_data[0] as IEmbeddingResponse;
    }
}
```

### functions-typescript/src/semanticSearch.ts

TypeScript v1 将两个搜索函数都作为单个导出类的方法，并共享一个 `private static dotProduct` 辅助函数。TypeScript v2 没有类：每个函数都是各自文件的默认导出，辅助函数则变为使用它的文件中的模块级函数。

k 近邻调用也有所不同。TypeScript v1 传入一个回调，并从选项对象中读取 k 值，然后链接 `.orderByRelevance()` 和 `.take()`。TypeScript v2 将查询向量、近邻数量和向量属性键作为三个位置参数传递给 `nearestNeighbors`，然后使用 `fetchPage` 对结果进行实例化；TypeScript v2 没有 `.take()` 方法。这两个版本还施加了不同的边界限制：TypeScript v1 将 k 值限制在 `0 < K <= 100` 范围内，而 TypeScript v2 的 `nearestNeighbors` 方法接受 1 到 500 个近邻。TypeScript v2 示例中省略了相关性排序，因为没有关于如何将其与 `nearestNeighbors` 组合的文档说明。

下方的 TypeScript v2 标签页是 `typescript-functions/src/functions/fetchSuggestedDocuments.ts` 的内容。

```typescript tab="TypeScript v1"
import { Function, Integer, Double } from "@foundry/functions-api";
import { Objects, ObjectApiName } from "@foundry/ontology-api";

import { EmbeddingService } from "./service";
import { IEmbeddingResponse, IEmbeddingModel } from './types';

export class SuggestedDocs {
    embeddingService: IEmbeddingModel = new EmbeddingService;

    @Function()
    public async fetchSuggestedDocuments(userQuery: string, kValue: Integer, category: string): Promise<ObjectApiName[]> {
        const embedding: IEmbeddingResponse = await this.embeddingService.embed(userQuery);
        const vector: Double[] = embedding.embedding;

        return Objects.search()
                      .objectApiName()
                      .filter(obj => obj.category.exactMatch(category))
                      .nearestNeighbors(obj => obj.embedding.near(vector, {kValue: kValue}))
                      .orderByRelevance()
                      .take(kValue);
    }

    /**
     * The following is an alternative to fetchSuggestedDocuments which applies a threshold similarity.
     * Otherwise, kValue number of documents are always returned, no matter how similar.
     * The computation of the distance function depends on the distance function defined for the embedding
     * property. Here we assume it's cosine similarity, which can be computed with a simple vector dot
     * product if the embedding model produces normalized vectors.
     */
    @Function()
    public async fetchSuggestedDocumentsWithThreshold(userQuery: string, kValue: Integer, category: string, thresholdSimilarity: Double): Promise<ObjectApiName[]> {
        const embedding: IEmbeddingResponse = await this.embeddingService.embed(userQuery);
        const vector: Double[] = embedding.embedding;

        return Objects.search()
                      .objectApiName()
                      .filter(obj => obj.category.exactMatch(category))
                      .nearestNeighbors(obj => obj.embedding.near(vector, {kValue: kValue}))
                      .orderByRelevance()
                      .take(kValue)
                      .filter(obj => SuggestedDocs.dotProduct(vector, obj.embedding! as number[]) >= thresholdSimilarity);
    }

    private static dotProduct<K extends number>(arr1: K[], arr2: K[]): number {
        if (arr1.length !== arr2.length) {
            throw EvalError("Two vectors must be of the same dimensions");
        }
        return arr1.map((_, i) => arr1[i] * arr2[i]).reduce((m, n) => m + n);
    }
}
```

```typescript tab="TypeScript v2"
import { Client, Osdk } from "@osdk/client";
import { Integer, Double } from "@osdk/functions";
import { ObjectApiName } from "@ontology/sdk";

import { EmbeddingService } from "../service";
import { IEmbeddingResponse, IEmbeddingModel } from "../types";

export default async function fetchSuggestedDocuments(
    client: Client,
    userQuery: string,
    kValue: Integer,
    category: string,
): Promise<Osdk.Instance<ObjectApiName>[]> {
    const embeddingService: IEmbeddingModel = new EmbeddingService(client);
    const embedding: IEmbeddingResponse = await embeddingService.embed(userQuery);
    const vector: Double[] = embedding.embedding;

    const page = await client(ObjectApiName)
        .where({ category: { $eq: category } })
        .nearestNeighbors(vector, kValue, "embedding")
        .fetchPage({ $pageSize: kValue, $orderBy: "relevance" });

    return page.data;
}
```

在 TypeScript v2 中，阈值变体会成为第二个文件：`typescript-functions/src/functions/fetchSuggestedDocumentsWithThreshold.ts`。TypeScript v1 通过在 `.take()` 之后链接一个 JavaScript `.filter()` 来应用阈值。TypeScript v2 则会过滤 `fetchPage` 返回的 `data` 数组。此示例不会使用 `$select` 缩小 fetch 范围，因此所有基础属性都可用于阈值过滤，包括 `embedding`。如果添加 `$select` 以减少加载的数据量，请在列表中包含 `embedding`。

```typescript tab="TypeScript v2"
import { Client, Osdk } from "@osdk/client";
import { Integer, Double } from "@osdk/functions";
import { ObjectApiName } from "@ontology/sdk";

import { EmbeddingService } from "../service";
import { IEmbeddingResponse, IEmbeddingModel } from "../types";

/**
 * The following is an alternative to fetchSuggestedDocuments which applies a threshold similarity.
 * Otherwise, kValue number of documents are always returned, no matter how similar.
 * The computation of the distance function depends on the distance function defined for the embedding
 * property. Here we assume cosine similarity, which can be computed with a simple vector dot
 * product if the embedding model produces normalized vectors.
 */
export default async function fetchSuggestedDocumentsWithThreshold(
    client: Client,
    userQuery: string,
    kValue: Integer,
    category: string,
    thresholdSimilarity: Double,
): Promise<Osdk.Instance<ObjectApiName>[]> {
    const embeddingService: IEmbeddingModel = new EmbeddingService(client);
    const embedding: IEmbeddingResponse = await embeddingService.embed(userQuery);
    const vector: Double[] = embedding.embedding;

    const page = await client(ObjectApiName)
        .where({ category: { $eq: category } })
        .nearestNeighbors(vector, kValue, "embedding")
        .fetchPage({ $pageSize: kValue, $orderBy: "relevance" });

    return page.data.filter(
        obj => dotProduct(vector, obj.embedding! as number[]) >= thresholdSimilarity,
    );
}

function dotProduct<K extends number>(arr1: K[], arr2: K[]): number {
    if (arr1.length !== arr2.length) {
        throw EvalError("Two vectors must be of the same dimensions");
    }
    return arr1.map((_, i) => arr1[i] * arr2[i]).reduce((m, n) => m + n);
}
```

### functions-typescript/src/index.ts

这种重新导出是 TypeScript v1 用来注册函数类的机制，因此它没有对应的 TypeScript v2 实现，下面仅显示 TypeScript v1 标签页。TypeScript v2 会从 `typescript-functions/src/functions` 中各文件自身的默认导出发现每个函数，不涉及索引文件。

```typescript tab="TypeScript v1"
export { SuggestedDocs } from "./semanticSearch";
```

## 5. 发布函数并在示例中使用

此时，我们已经拥有了一个可通过自然语言查询对象并执行语义搜索的函数。最后一步是[发布该函数](/docs/foundry/functions/getting-started/#publish-your-functions)，并在工作流中调用它。为了继续构建文档搜索示例，我们将创建一个 Workshop 应用，通过文本输入调用此函数，并向用户返回匹配度最高的两篇文档。

示例中，为文档服务创建语义搜索的过程如下：

1. 首先，[创建 Workshop 应用](/docs/foundry/workshop/getting-started/)。
2. 添加一个[文本输入框](/docs/foundry/workshop-widgets/text-input/)和一个[字符串选择器](/docs/foundry/workshop-widgets/string-selector/)。字符串选择器用于选择文档类别以进行过滤。文本输入框和字符串选择器将作为已发布的 KNN 文档获取函数的输入。
3. 最后，添加一个[对象列表组件](/docs/foundry/workshop-widgets/object-list/)，其输入对象集由该函数和所选输入生成，如下所示：


从这一刻起，将使用这些输入在对象类型中的文档里进行语义搜索，并返回最相关的两篇文档。这只是向量属性和语义搜索的一个简单用例。生成的 Workshop 应用示例见下方截图：
