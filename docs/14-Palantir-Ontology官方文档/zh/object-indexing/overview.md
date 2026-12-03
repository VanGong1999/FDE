<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-indexing/overview/
  原文标题: Documentation | Indexing > Overview
  所属栏目: object-indexing
  抓取时间: 2026-12-02
-->
# 索引

在本体中，**索引**是指通过专用数据库，使 Foundry 数据源中的表格数据或其他形式的数据能够用于更快速的数据检索操作的过程。

本节文档介绍 Object Storage v2 的索引过程，其中索引工作由 Object Data Funnel 服务（“Funnel”）负责管理。Funnel 服务负责编排 Funnel 数据管道，以创建和修改本体中的对象实例，并确保数据和元数据保持最新。

Funnel 数据管道主要分为两种类型：**Funnel 批处理数据管道**和 **Funnel 流式数据管道**。用户可根据数据源环境、延迟和工作流要求以及成本考量，选择采用其中一种索引机制。

[进一步了解 Funnel 批处理数据管道。](/docs/foundry/object-indexing/funnel-batch-pipelines/)

[进一步了解 Funnel 流式数据管道。](/docs/foundry/object-indexing/funnel-streaming-pipelines/)

如需以低延迟方式向本体写入数据或编辑数据，也可以使用[直接数据源](/docs/foundry/object-indexing/direct-datasources/)。

有关 Object Storage v1（Phonograph）索引的信息，请参阅[旧版文档](/docs/foundry/object-databases/object-storage-v1/)。
