<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/overview-semantic-search/
  原文标题: Documentation | Semantic search > Overview
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# 语义搜索

语义搜索是一种基于文本内在含义或上下文进行搜索的方式，而非仅依赖关键词或其他传统搜索方法。

语义搜索通过 AI 模型将文本转换为向量（即数字数组）来实现，这些向量称为“嵌入向量”。如果模型能够有效发挥作用，那么在 N 维空间中彼此接近的向量（每个向量的大小为 N）便具有相似的潜在含义或语义含义。例如，“口罩”的嵌入向量会更接近“面部遮挡物”的嵌入向量，而不是“呼吸器”的嵌入向量。


如果随后将嵌入后的文本与[本体](/docs/foundry/ontology/overview/)中的特定对象关联起来，那么由搜索驱动的运营工作流就会变得更加实用。查找相关实体或与特定搜索查询相关的实体，本质上就是在 N 维空间中查找最近的向量。

请查阅以下文档页面，了解与语义搜索相关的主题：

* [了解如何使用 Palantir 提供的模型创建语义搜索工作流](/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/)
* [了解如何使用自定义模型创建语义搜索工作流](/docs/foundry/ontology/using-custom-models-to-create-a-semantic-search-workflow/)
* [了解如何将分块纳入语义搜索工作流](/docs/foundry/ontology/document-processing/#chunking)
* [了解如何在语义搜索工作流中使用 PDF](/docs/foundry/ontology/ontology-augmented-generation/)
* 如需更多学习材料，请观看我们的 [YouTube 视频“使用 Palantir AIP 构建：语义搜索” ↗](https://youtu.be/7rRLOTXe60Q)，并阅读 [博客文章“使用 Palantir AIP 构建：语义搜索” ↗](https://blog.palantir.com/building-with-palantir-aip-semantic-search-dc3adf40f6a6)。
