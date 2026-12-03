<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/aip-multimodal-and-embedding-models/
  原文标题: Documentation | Semantic search > Choose multimodal and embedding models
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# 选择多模态模型和嵌入模型

本页提供指导，帮助您为文档（包括包含图示、图表或表格的文档）选择适用于[语义搜索](/docs/foundry/ontology/overview-semantic-search/)的模型。可用模型会随时间变化，并且不同租户（Palantir 实例）之间也有所差异。要查看支持的模型列表，请参阅[支持的大语言模型（LLM）和嵌入模型](/docs/foundry/aip/supported-llms/)。

## 多模态模型

纯文本 LLM 无法读取图像。要回答与图示、图表或其他图像有关的问题，请使用具备视觉能力的模型。要查找这些模型，请按 **Type** 筛选[模型目录主页](/docs/foundry/model-catalog/overview/#model-catalog-homepage)，然后选择 **Vision model**。

您可以通过以下方式使用视觉模型：

* **从 PDF 文档中提取文本：** 使用 [AIP Document Intelligence](/docs/foundry/document-intelligence/overview/)，在部署某种提取策略之前，对比光学字符识别（OCR）和视觉语言模型（VLM）提取策略。
* **在数据管道中处理图像：** 在 Pipeline Builder 中，将媒体引用列传递给 [**Use LLM** 节点](/docs/foundry/pipeline-builder/pipeline-builder-llm/#vision)，然后选择带有 **Vision** 标签的模型。

您也可以使用提取的文本进行语义搜索，再将匹配的页面图像和问题发送给视觉模型。为此，请在每个分块对象上存储页码和指向该页图像的[媒体引用](/docs/foundry/media-sets-advanced-formats/media-overview/#media-references)。Python 转换可以将 [PDF 页面转换为图像](/docs/foundry/transforms-python/media-set-transforms-api/#convert_document_to_images)。

## 嵌入模型

我们建议使用 Palantir 提供的嵌入模型。要查找这些模型，请按 **Type** 筛选[模型目录主页](/docs/foundry/model-catalog/overview/#model-catalog-homepage)，然后选择 **Embedding model**，或者参阅[支持的文本嵌入模型](/docs/foundry/aip/supported-llms/#available-text-embedding-models)。如果无法使用 Palantir 提供的模型，您可以[注册自己的模型](/docs/foundry/aip/bring-your-own-model/)，并在 [**Text to embeddings**](/docs/foundry/pipeline-builder/pipeline-builder-aip/#text-to-embeddings) 中选择该模型。

选择嵌入模型时，请遵循以下准则：

* **对分块和查询使用同一个模型：** 使用与分块相同的模型来嵌入查询。如果切换模型，请重新嵌入所有分块。
* **确保分块不超过模型的输入限制：** 在模型的[模型目录实体页面](/docs/foundry/model-catalog/overview/#model-entity-page)上查找其 token 上限。[**Chunk string**](/docs/foundry/ontology/document-processing/#chunking)面板以字符数设置分块大小。在英文文本中，一个 [token](/docs/foundry/aip/aip-compute-usage/#tokens-in-aip)平均约包含四个字符；其他语言中每个 token 通常对应的字符数更少，因此应预留额外余量。
* **帮助简短查询匹配较长段落：** 简短问题和回答该问题的段落属于不同类型的文本，因此它们的嵌入向量可能相距较远。要缩小这种差距，请尝试使用[假设性文档嵌入（HyDE）](/docs/foundry/ontology/ontology-augmented-generation/#hyde-hypothetical-document-embeddings)。
* **在您自己的数据上进行测试：** 在嵌入所有文档之前，请使用一组候选模型，对用户搜索所用的每种语言分别抽取一组文档和问题进行比较。您可以使用 [AIP Evals](/docs/foundry/aip-evals/overview/)测试语义搜索函数。

如果要为图像而非文本生成嵌入向量，请在 Pipeline Builder 中使用 [**Image to embeddings**](/docs/foundry/pb-functions-expression/imageToEmbeddingsV1/)表达式，并选择支持视觉能力的嵌入模型。
