<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/document-processing/
  原文标题: Documentation | Semantic search > Document processing
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# 文档处理

本页将讨论从 PDF 文档或图像中提取数据时需要考虑的一些实用事项。

## 数据提取

本页提供使用 [Pipeline Builder](/docs/foundry/pipeline-builder/overview/) 解析 PDF 以进行语义搜索的基础指南，并建议在仅包含文本内容时，将信息呈现在 [Workshop（低代码应用构建器）](/docs/foundry/workshop/overview/) 应用中。

语义搜索是处理 PDF 的一种强大工具，尤其适合将内容拆分为较小的“分块”并分别生成嵌入向量，从而帮助用户和工作流找到可能难以访问的重要信息。鉴于 PDF 中往往包含大量未被发现的结构化知识，这一点尤其有用。

使用时，只需将 PDF 上传到 Foundry，提取文本，对同一文本进行分块，搜索这些分块，并在旁边呈现对应的 PDF，以便用户根据权威来源对搜索结果进行交叉验证。

请按照以下步骤导入 PDF 并从中提取文本：

1. [将 PDF 导入为媒体集](/docs/foundry/data-integration/media-sets/)]。
2. [将媒体集添加到 Pipeline Builder](/docs/foundry/pipeline-builder/datasets-add/#add-data-from-foundry-to-pipeline-builder)]。
3. 使用 **Get Media References** 看板。 <br><br>
    <br><br>
4. 使用 **Text Extraction** 看板。


## 分块

本页概述如何将基础分块策略纳入您的[语义搜索](/docs/foundry/ontology/overview-semantic-search/)工作流。在此语境下，分块是指将较大的文本片段拆分为较小的文本片段。这样做具有优势，因为嵌入模型对文本的最大输入长度有限；更关键的是，在搜索过程中，较小的文本片段在语义上会呈现出更明显的差异。解析 PDF 等大型文档时，通常会使用分块。

其主要目标是将长文本拆分为较小的“分块”，每个分块都关联一个回[链接](/docs/foundry/object-link-types/create-link-type/)]至原始对象的主本体对象。

分块通过 [Pipeline Builder](/docs/foundry/pipeline-builder/overview/)] 中的 **Chunk string** 看板执行。从转换菜单中添加该看板，然后配置以下参数：

* **Expression：** 要拆分为分块的文本列。
* **Chunk size：** 每个分块中大致的字符数。
* **Chunk overlap：** 每个分块与前一个分块共享的字符数，有助于在分块边界之间保留上下文。
* **Separators：** 该看板用于拆分文本的有序分隔符列表，并按优先级排列。看板会先使用优先级最高的分隔符进行拆分，只有当分块大小仍超过分块大小时，才会使用下一个分隔符。

有关完整的参数参考信息，请参阅 [Chunk string](/docs/foundry/pb-functions-expression/chunkStringV1/) 函数文档。

## 分块示例

作为起点，我们将展示如何在 [Pipeline Builder](/docs/foundry/pipeline-builder/overview/)] 中不使用代码来实现基础分块策略。对于更高级的策略，我们建议在数据管道中使用[代码仓库](/docs/foundry/code-repositories/overview/)]。

为便于说明，我们将使用一个包含两列的简单双行数据集：`object_id` 和 `object_text`。为了便于理解，下方 `object_text` 示例特意采用了较短的内容。

|object\_id|object\_text|
|---------|--------|
|abc|金戒指丢失|
|xyz|快车飞驰|

我们首先使用 **Chunk String** 板启动此流程，该板会新增一列，其中包含由 `object_text` 分段成更小片段的数组。该板支持多种分块方式，例如重叠和分隔符，以确保每个语义概念都保持连贯且独立。

下面的 **Chunk String** 板截图展示了一种简单策略，您可以根据自己的使用场景对其进行修改。以下配置会尝试返回大小约为 256 个字符的分块。实际上，该板会按优先级最高的分隔符拆分文本，直到每个分块的大小等于或小于分块大小。如果优先级最高的分隔符已全部用完，但某些分块仍然过大，该板就会继续使用下一个分隔符，直到所有分块的大小都等于或小于分块大小，或者所有分隔符均已用完。最后，该板会确保对于识别出的每个分块，后续分块与前一个分块的重叠部分覆盖前一个分块的最后 20 个字符。


|object\_id|object\_text|chunks|
|---------|--------|-------|
|abc|丢失的金戒指|\[金,戒指,丢失]|
|xyz|飞驰的汽车迅速掠过|\[飞驰,汽车,迅速,掠过]|

接下来，我们希望数组中的每个元素都独占一行。我们将使用 **Explode Array with Position** 板把数据集转换为包含六行的数据集。每一行中的新列（如下所示）都是一个包含两个键值对的结构体（映射），分别是元素在数组中的位置以及数组中的元素。


|object\_id|object\_text|chunks|chunks\_with\_position|
|---------|--------|-------|----------------------------------|
|abc|丢失的金戒指|\[金,戒指,丢失]|{position:0, element:金}|
|abc|丢失的金戒指|\[金,戒指,丢失]|{position:1, element:戒指}|
|abc|丢失的金戒指|\[金,戒指,丢失]|{position:2, element:丢失}|
|xyz|飞驰的汽车迅速掠过|\[飞驰,汽车,迅速,掠过]|{position:0, element:飞驰}|
|xyz|飞驰的汽车迅速掠过|\[飞驰,汽车,迅速,掠过]|{position:1, element:汽车}|
|xyz|飞驰的汽车迅速掠过|\[飞驰,汽车,迅速,掠过]|{position:2, element:迅速}|
|xyz|飞驰的汽车迅速掠过|\[飞驰,汽车,迅速,掠过]|{position:3, element:掠过}|

随后，我们将把位置和元素提取到各自的列中。


|object\_id|object\_text|chunks|chunks\_with\_position|position|chunk|
|---------|--------|-------|----------------------------------|--|--|
|abc|丢失的金戒指|\[金,戒指,丢失]|{position:0, element:金}|0|金|
|abc|丢失的金戒指|\[金,戒指,丢失]|{position:1, element:戒指}|1|戒指|
|abc|丢失的金戒指|\[金,戒指,丢失]|{position:2, element:丢失}|2|丢失|
|xyz|飞驰的汽车迅速掠过|\[飞驰,汽车,迅速,掠过]|{position:0, element:飞驰}|0|飞驰|
|xyz|飞驰的汽车迅速掠过|\[飞驰,汽车,迅速,掠过]|{position:1, element:汽车}|1|汽车|
|xyz|飞驰的汽车迅速掠过|\[飞驰,汽车,迅速,掠过]|{position:2, element:迅速}|2|迅速|
|xyz|飞驰的汽车迅速掠过|\[飞驰,汽车,迅速,掠过]|{position:3, element:掠过}|3|掠过|

为了为每个分块创建唯一标识符，我们将把分块在其数组中的位置转换为字符串，然后将其与原始对象 ID 拼接。我们还会删除不需要的列。




|object\_id|chunk|chunk\_id|
|---------|-----|--|
|abc|金|abc\_0|
|abc|戒指|abc\_1|
|abc|丢失|abc\_2|
|xyz|飞驰|xyz\_0|
|xyz|汽车|xyz\_1|
|xyz|迅速|xyz\_2|
|xyz|掠过|xyz\_3|

现在，我们有六行，分别代表六个不同的文本块，每行都包含 `object_id`（用于链接）、新的 `chunk_id`（作为新的主键），以及按照[语义搜索工作流](/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/#generate-embeddings-and-create-object-type)所述进行嵌入的 `chunk`。结果如下表所示：

|object\_id|chunk|chunk\_id|embedding|
|---------|-----|--|--|
|abc|gold|abc\_0|\[-0.7,...,0.4]
|abc|ring|abc\_1|\[0.6,...,-0.2]
|abc|lost|abc\_2|\[-0.8,...,0.9]
|xyz|fast|xyz\_0|\[0.3,...,-0.5]
|xyz|cars|xyz\_1|\[-0.1,...,0.8]
|xyz|zoom|xyz\_2|\[0.2,...,-0.3]
