<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/ontology-augmented-generation/
  原文标题: Documentation | Semantic search > Ontology augmented generation
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# 本体增强的生成

当大语言模型（LLM）应用于业务特定上下文时，其能力非常强大。当面临某项任务时，第一步几乎总是找到应提供给 LLM 的相关上下文。在设计检索增强生成系统时，寻找相关上下文往往是最具挑战性的环节。本节概述了几种常见的上下文检索方法。请注意，并不存在唯一的「最佳方法」，因为最佳方案在很大程度上取决于数据的具体特征。不过，这里概述的几个方向是一个不错的起点，可以根据实际情况进行修改和组合。

随着新一代模型的上下文长度不断增加，你可能根本不需要使用语义搜索，而是直接在提示词中传入完整的上下文。例如，一个 128,000 token 的上下文窗口相当于 300 多页文本。如果你的应用完整上下文在此限制之内，我们建议你先不使用搜索，直接从这种方式开始。

## 基础语义搜索

要创建基础语义搜索，请执行以下操作：

1. 遵循[分块](/docs/foundry/ontology/document-processing/#chunking)策略。
2. 创建带有[媒体引用](/docs/foundry/data-integration/media-sets/)属性的块对象。
3. 将块搜索作为[语义搜索工作流](/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/)的一部分。
4. 使用 Workshop 中的 [PDF Viewer 组件](/docs/foundry/workshop-widgets/pdf-viewer/)，并注意其配置选项。

## 嵌入向量

有关嵌入向量的更多信息，请[查阅有关使用 Palantir 提供的模型创建语义搜索工作流的文档。](/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/#generate-embeddings-and-create-object-type)

## 检索

有关检索的更多信息，请[查阅有关使用 Palantir 提供的模型创建语义搜索工作流的文档。](/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/#create-a-function-to-semantically-search-across-objects-for-use-in-workshop-andor-aip-logic)

## 高级检索

如果你发现与 AIP 关联的工具无法回答文档语料库中本应包含答案的问题，应首先排查相关上下文是否已被检索并传入提示词。问题往往出在检索环节未能找出最相关的上下文，导致后续步骤中的 LLM 无法作出恰当回应。

有多种方法可以改进检索效果，具体取决于数据和查询的内容，其中一些方法概述如下：

* **HyDE（假设性文档嵌入）**
* **基于关键词的排序搜索**
* **查询增强**
* **混合搜索**

### 技术考量

最终采用哪种方法，取决于你的具体用例需求以及你愿意投入多少时间。根据你的用例，最初的简单配置可能已经足够有效。否则，你或许只需添加 HyDE 和语义分块，其余部分保持不变。我们的建议是从基础实现开始，然后根据需要逐步添加。

### HyDE（假设性文档嵌入）

提升检索性能的一种方法是 HyDE，也称为假设性文档嵌入。其基本思路是：不直接对查询进行嵌入，而是先让 LLM 生成一个回答该问题的假设性文本块，然后再对该文本块进行嵌入。从直觉上看，这有助于平衡查询与其答案之间的不对称性。你也可以查阅相关学术期刊，标题为["零样本精确稠密检索，无需相关性标签" ↗](https://arxiv.org/abs/2212.10496)

在某些特定场景下，如果分块采用特定格式来编码[来源文档和章节](/docs/foundry/ontology/document-processing/#chunking)，这一点会尤其有帮助。

例如，可以将以下分块视为对问题“如何处理动物碰撞？”的合适回答：

```
Claim Management - Motor: Animal Collision:
Animal collision claims are generally covered in type A, B, D policies. However,
exclusions apply...
```

我们首先会提示大语言模型（LLM）生成一个类似下面的假设性分块：

```
You are an insurance specialist assistant tasked to assist your colleagues with
finding relevant documents for their queries.

Given the following user query:
{query}

Produce a hypothetical paragraph answering it. Give your response in the following
format:
{Document Name}: {Chapter name}: {Section} > ...
{Content}

where {Document Name} is the name of the document that contains the passage,
{Chapter name} is the name of the chapter, {Section} is the name of the section
and {Content} is the content of the section.
```

该提示词会返回如下响应：

```
Animal Claims Management: General Terms:
Animal collision is commonly insured in fully comprehensive packages...
```

由于 LLM 的响应在结构上已经更接近真实答案，因此它的嵌入向量也会更接近包含真实答案的分块。接下来，函数中的语义搜索将如下所示：

```TypeScript
async searchChunksByEmbedding(query: string, k: Integer): Promise<Chunk[]> {
   // create the full prompt for the hypothetical
   const prompt = `...`

   // generate hypothetical chunk
   const hypothetical = await GPT_4o.createChatCompletion({messages: [{"role": "user", "contents": [{"text": prompt}]}]})
   // embed the result
   const embedding = await TextEmbeddingAda_002.createEmbeddings({inputs: [hypothetical]})
   // use the embedding in the nearest neighbor search
   const docs = Objects.search()
                    .chunks()
                    .nearestNeighbors(chunk => chunk.vectorProperty.near(embedding, {kValue: k})
                    .orderByRelevance()
                    .takeAsync(k)
   return docs
```

### 基于关键词的排序搜索

OpenAI Ada 等通用嵌入模型基于包含多种数据的大型语料库进行训练。如果你的使用场景需要对特定领域语料库（例如制造业）进行搜索，可能会发现检索效果不如预期。这是因为通用嵌入模型在处理特定领域时，只会利用嵌入向量空间的一小部分。

微调自定义模型是改善这类场景中检索效果的一种方法；不过，一种更简单且开箱即用的解决方案是使用基于关键词的排序搜索，并结合大语言模型（LLM）进行可能的预处理。

这是因为 Object Storage v2 所使用的索引在收到查询时，本身就具备“相关性”的概念。这种相关性是相对于其他分块而言的，也就是说，它会自动考虑分块所处的特定领域上下文。

Objects 上的 Functions 支持按上述相关性对对象查询结果进行排序，因此你可以编写如下函数：

```TypeScript
async searchChunksByKeywords(query: string, k: Integer): Promise<Chunk[]> {
    const chunks = Objects.search()
                    .chunks()
                    .filter(chunk => chunk.text.matchAnyToken(query))
                    .orderByRelevance()
                    .takeAsync(k)
    return chunks
}

```

不过，这种方法抽象掉了语义搜索中的语义要素。例如，如果用户询问“如何处理与**鹿**的碰撞？”，而我们直接将问题输入函数，就不会找到讨论**动物**碰撞的一般性分块。LLM 可以通过[查询增强](#query-augmentation)重新引入语义要素，相关内容将在下文介绍。

### 查询增强

查询预处理是提高返回结果相关性的重要一步。归根结底，你需要根据搜索类型，将用户查询提炼为其核心组成部分。你可以将此过程视为[查询丰富化](#query-enriching)，另一种则是[查询提取](#query-extraction)。

#### 查询丰富化

在用户查询与传递给关键词搜索的内容之间插入一个 LLM 步骤，可以将查询进行提炼，从而使其更具相关性：你可以通过提示词让 LLM 删除停用词和无关的填充短语（“帮我查找……”），并添加其他相关词语或同义词。

你可以设置如下提示词：

```
You are an insurance AI assistant tasked to help users find relevant documents.
To do so, you can use keyword-search in the company's internal database.

Given the following user query: {query}

Give a list of search terms that would find relevant results. Be sure to remove stop words,
and add synonyms and related terms to the most important terms.
Give your answer as a list of comma-separated values.
```

对于示例问题“How do we deal with animal collisions?”，LLM 的响应如下：

```
deer, animal, collision, claims, wildlife, accidents, vehicle, damage, car, insurance, policy, coverage, comprehensive, reimbursement
```

这样一来，用户不仅能找到明确提到“deer collisions”的文档，也能找到泛泛讨论“animal”、“wildlife”和“accidents”的文档。

在代码中：

```TypeScript
async searchChunksByAugmentedKeywords(query: string, k: Integer): Promise<Chunk[]> {
    // create the full prompt for the query augmentation
    const prompt = `...`

    const augmentedQuery = await GPT_4o.createChatCompletion({messages: [{"role": "user", "contents": [{"text": prompt}]}]})

    const chunks = Objects.search()
                    .chunks()
                    .filter(chunk => chunk.text.matchAnyToken(augmentedQuery))
                    .orderByRelevance()
                    .takeAsync(k)
    return chunks
}
```

#### 查询提取

查询增强非常适合按相关性排序的关键词搜索。然而，对于语义搜索，你需要提取用户查询的核心诉求，并在此过程中删除停用词等不提供任何语义信息的额外词语，还可以对查询词进行[词形还原或词干化 ↗](https://keremkargin.medium.com/nlp-tokenization-stemming-lemmatization-and-part-of-speech-tagging-9088ac068768)。

为此，执行查询提取，将问题转换为用户的关键诉求。

示例提示词如下：

```
You are preparing a user-given query in order to perform a semantic search.
Extract the key user actions from the given query, removing unnecessary stop words
in the process.

Given the following user query: {query}

Return concatenated actions delimited by full stops.
```

对于示例问题“How do we deal with animal collisions?”，LLM 将返回：

```
Deal with animal collisions.
```

该响应最大程度地保留了查询中的语义内容，并提高了运行语义搜索后在下游获得更佳匹配的可能性。上述示例也可以仅通过删除停用词来解决。

```TypeScript
async searchChunksByExtractedQuery(query: string, k: Integer): Promise<Chunk[]> {
    // create the full prompt for the query augmentation
    const prompt = `...`

    const augmentedQuery = await GPT_4o.createChatCompletion({messages: [{"role": "user", "contents": [{"text": prompt}]}]})
    const embedding = await TextEmbeddingAda_002.createEmbeddings({inputs: [augmentedQuery]})

    const chunks = Objects.search()
                    .chunks()
                    .nearestNeighbors(obj =>obj.embeddingProperty
                    .near(embedding, { kValue: k }))
                    .allAsync()
    return chunks
}
```

#### 混合搜索：使用倒数排名融合（RRF）结合语义搜索和关键词搜索

倒数排名融合（RRF）是一种将多种搜索类型的结果合并为单一列表的简单算法。其本质是：文档在给定列表中的排名越高，其得分就越高。总得分是各列表中得分的总和。

`k`充当正则化项——`k` 越大，文档在列表中的*具体位置*就越不重要，重要的只是它是否出现在该列表中。

```
`RRFscore(d ∈ D) = Σ [1 / (k + r(d))]`

`# k is a constant that helps to balance between high and low ranking.`
`# r(d)is the rank/position of the document`
```

```TypeScript
public combineResultsWithRRF(vectorSearchResults: Chunk[], keywordSearchResults: Chunk[], k: Integer = 60): Chunk[] {

    // define the RRF scoring function
    const RRF = (r: number, k: number) => 1 / (r + k);

    // initialize a map to keep track of the scores of each chunk
    // note we assume later that each Chunk has a string primary key property "id"
    const resultMap: Map<string, {chunk: Chunk, score: number}> = new Map();
    const combinedResults: Chunk[] = [];

    const searchResultsList = [vectorSearchResults, keywordSearchResults];

    searchResultsList.forEach((searchResults) => {
        searchResults.forEach((chunk, rank) => {
            // calculate the score for each Chunk in the list
            // and add it to the Chunk's total in the map
            const rrfScore = RRF(rank, k);
            const chunkData = resultMap.get(chunk.id) || {chunk: chunk, score: 0};

            chunkData.score += rrfScore;
            resultMap.set(chunk.id, chunkData);
        });
    });

    // get all Chunks into a list
    resultMap.forEach((chunkData) => {
        combinedResults.push(chunkData.chunk);
    });

    // sort them by their score in the resultMap, in descending order
    combinedResults.sort((a, b) => resultMap.get(b.id).score - resultMap.get(a.id).score);

    return combinedResults;
}
```

完整的混合搜索实现如下所示：

```TypeScript
async hybridSearch(query: string, k: Integer, n1: Integer, n2: Integer): Promise<Chunk[]> {

    // Start the keyword and vector searches in parallel
    const keywordSearchResultsPromise = searchChunksByKeywords(query, n1)
    const vectorSearchResultsPromise = searchChunksByEmbedding(query, n2)

    const [keywordSearchResults, vectorSearchResults] = await Promise.all([keywordSearchResultsPromise, vectorSearchResultsPromise])

    const rerankedResults = combineResultsWithRRF(vectorSearchResults, keywordSearchResults)

    return rerankedResults.slice(0, k)
```
