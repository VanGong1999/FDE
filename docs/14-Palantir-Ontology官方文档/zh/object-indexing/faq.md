<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-indexing/faq/
  原文标题: Documentation | Indexing > FAQ
  所属栏目: object-indexing
  抓取时间: 2026-12-02
-->
# 常见问题

## 我如何知道对象类型何时已完成 OSv2 索引？

本体管理器应用提供了一张专用的数据管道图，用于显示 Funnel 数据管道中各种作业的状态。如果图中的 Object Storage v2 节点上出现绿色勾号，则表示索引已完成，该对象类型可以通过 OSv2 查询。


## 为什么索引作业即使之前已成功注册到 Object Storage v1（Phonograph），仍可能失败？

OSv1 和 OSv2 的数据验证略有不同。

OSv1 的行为通常由底层数据存储的行为决定，因为它与底层的分布式文档存储和搜索引擎紧密耦合。OSv2 采用更严格的验证，以确保进入本体的数据质量，同时让整个系统相较 OSv1 具备更确定的行为和更高的透明度。

因此，一些索引管道在使用 OSv2 时可能会遇到验证错误，而 OSv1 此前会接受这些数据。有关此类破坏性变更的详细列表，请参阅 [OSv1 与 OSv2 之间的本体破坏性变更](/docs/foundry/object-backend/object-storage-v2-breaking-changes/)相关文档。

## 其中一个作业失败，但重试后可能成功。如何触发重建？

OSv2 管理作业的所有方面，包括作业重试。如果作业因暂时性错误而失败，并且通过重建作业即可解决，OSv2 会在大约五分钟后自动重试该作业。如果 OSv2 检测到作业发生了永久性失败（例如数据格式无效），则仅在有新数据可用时自动重试。对于以受限视图数据源为后端的对象类型，当数据或策略发生变化时，会触发作业。

## 可索引的数据大小是否有限制？

索引大小主要受对象类型被索引到的对象数据库的存储空间限制。例如，在 OSv2 数据存储中，索引大小取决于搜索节点的磁盘空间。

如果磁盘空间不足，索引作业将无法成功，并会在本体管理器应用的数据管道图中报告底层问题。如果遇到磁盘空间错误，请联系您的 Palantir 代表。

## 我能否为[以流式数据源为后端的对象类型](/docs/foundry/object-indexing/funnel-streaming-pipelines/)回填大规模历史数据？

同步以流式数据源为后端的对象类型时分为两个阶段：内部流创建和索引。流式索引作业的索引延迟与[Funnel 批处理数据管道](/docs/foundry/object-indexing/funnel-batch-pipelines/)相当；它们使用 Spark 对历史流式数据的初始处理进行高度并行化。这种索引延迟与[实时本体数据上的用户编辑](/docs/foundry/object-edits/how-edits-applied/#user-edits-on-live-data)相当。内部流创建通常是限制因素；它使用我们的流式基础设施逐条处理数据源中的记录。

## 流式写入本体的预期延迟是多少？

[Funnel 流式数据管道](/docs/foundry/object-indexing/funnel-streaming-pipelines/)中最耗时的部分是 Flink 检查点机制，它用于实现“恰好一次”的流式一致性。默认检查点频率为每秒一次，因此，从数据到达输入流到被索引到本体之间的时间主要由这一环节决定。我们持续开展实验，通过降低检查点频率、甚至完全取消检查点，来评估成本、性能和延迟之间的权衡。

如需配置相关行为，请联系 Palantir Support。

## 流式写入本体的预期吞吐量是多少？

每个对象类型写入 [Object Storage v2 对象数据库](/docs/foundry/object-backend/overview/#object-storage-v2-architecture) 时的索引吞吐量限制为 2 MB/s。如果需要更高的索引吞吐量，请联系 Palantir Support。

## 在 Palantir 本体（Ontology）中使用流式数据源时，能否指定一个时间戳，以便按该时间戳对我的对象进行去重？

不能。[Funnel 流式数据管道](/docs/foundry/object-indexing/funnel-streaming-pipelines/)在建立索引时会保留输入流的顺序。数据应按顺序写入流中。可以在上游流式数据管道中按事件时间戳对数据进行窗口划分，并指定主键，使数据按哈希进行分区。

## 本体流式处理是否支持变更数据捕获（CDC）工作流？

[Funnel 流式数据管道](/docs/foundry/object-indexing/funnel-streaming-pipelines/)支持创建、更新和删除工作流。有关如何设置删除元数据，请参阅[变更数据捕获](/docs/foundry/data-integration/change-data-capture/)文档。

## 使用流式数据源时，能否向本体写入部分行？能否每次只更新几个属性，而不提供完整对象？

目前不能。完整对象的解析应在上游管道中完成。如果由于规模问题，[有状态流式处理](/docs/foundry/building-pipelines/stream-vs-batch/#state-management)无法为您解决此问题，请联系 Palantir Support。

## 本体流式处理是否支持[多对多链接类型](/docs/foundry/object-link-types/create-link-type/)？

支持。有关如何使用流式数据源配置本体类型的更多信息，请参阅[我们的文档](/docs/foundry/object-indexing/funnel-streaming-pipelines/#configuring-streaming-object-types)。

## [对象数据库](../object-databases/)（[Object Storage v2](/docs/foundry/object-backend/overview/#object-storage-v2-architecture)除外，例如[物化](/docs/foundry/object-edits/materializations/)或 [Automate](/docs/foundry/automate/overview/)）是否支持流式处理？

目前，只有 Object Storage v2 对象数据库支持本体流式处理。如果需要在其他对象数据库中使用此功能，请联系 Palantir Support。

## 使用流式数据源的对象类型是否支持[物化](/docs/foundry/object-edits/materializations/)？

不支持；由于使用流式数据源的对象类型不支持用户进行编辑，因此物化数据集与流中的归档数据集将没有任何区别。在当前架构下，无法提供数据集中的去重视图。

## 我的 [Funnel 流式数据管道](funnel-streaming-pipelines.md)始终在运行。如何取消它？

用户无法取消 Funnel 流式数据管道。由于生产对象类型需要高可用性，Funnel 会始终保持流处于活动状态。在原型开发期间，此设置可能会产生非预期成本。如果这种情况对您的用例造成严重阻碍，请联系 Palantir Support。您也可以选择在原型开发阶段将对象类型切换为批处理对象类型。

## 如何在不停机的情况下，将我的流式数据源从一个流切换到另一个流？

[Funnel 流式数据管道](/docs/foundry/object-indexing/funnel-streaming-pipelines/)会在切换到新流之前，采用启发式方法判断其管道与替代流是否已“同步至最新状态”。您可以按照以下步骤更改数据源，使其指向其他流或当前流的另一个分支：

1. 在单独的流（或另一个分支）上运行新的逻辑。
2. 等待新流完成重放，例如等待所有历史记录处理完毕。
3. 将对象类型的输入数据源更改为新流。
4. 在新流上的替代数据管道完成完整索引之前，Funnel 流式数据管道会继续在原始流上运行实时数据管道。
5. Funnel 完成切换后，您可以关闭原始流。

## 哪些常见错误可能导致意外后果？

1. 如果您的数据与预期不一致，请确保输入流按预期顺序排列。
2. [Funnel 流式数据管道](/docs/foundry/object-indexing/funnel-streaming-pipelines/)执行与[Funnel 批处理数据管道](/docs/foundry/object-indexing/funnel-batch-pipelines/#)]相同的验证。但是，对于流式数据管道，用户转换中不存在抛出错误的机制，因为流处理无法暂停，因此无效记录会被丢弃。

## 本体流式处理的开销是多少？

[Funnel 流式数据管道](/docs/foundry/object-indexing/funnel-streaming-pipelines/)]的计算资源计费方式与常规流式资源相同。有关流式资源成本的更多信息，请参阅我们的[流式计算使用量](/docs/foundry/building-pipelines/streaming-compute-usage/#calculating-usage)]文档。

## 保留窗口如何工作？

保留窗口最初是在 beta 版本中作为一种限制数据规模的机制而开发的。因此，它仅以尽力而为的方式实现。这意味着保留窗口内的对象可供查询，但窗口外的对象最终会被删除。例如，如果保留窗口设置为两周，而流式数据源中的某个对象最后一次由输入流更新是在三周前，则该对象可能会从该对象类型中删除。不过，该对象也可能在本体中保留更多天数，并且不保证会在任何特定时限内被移除。

目前，从本体中“清理”旧数据的机制是[数据管道替换](/docs/foundry/object-indexing/funnel-batch-pipelines/#replacement-pipelines)，默认每两周运行一次。执行替换时，Funnel 流式数据管道会从保留窗口的起点开始重放流，从而从本体中移除较早的对象。如果您需要以更高频率删除旧对象，请联系 Palantir Support。

如果未设置保留窗口，则输入流源中的所有数据都会被摄取到本体中。

## 为什么我的流源会按批处理方式建立索引，或因重复项错误而失败？

在[本体管理器](/docs/foundry/ontology-manager/overview/)]中，您必须始终明确将输入数据源指定为流；这既适用于使用流式数据源的对象类型，也适用于由流支持的[受限视图](/docs/foundry/object-permissioning/configuring-rv-access-controls/)]。否则，您的数据源将回退为使用标准 [Funnel 批处理数据管道](/docs/foundry/object-indexing/funnel-batch-pipelines/)]建立索引。有关更多详细信息，请参阅我们的[配置流式对象类型](/docs/foundry/object-indexing/funnel-streaming-pipelines/#configuring-streaming-object-types)]文档。

## 我可以通过[本体函数](/docs/foundry/functions/functions-on-objects/)]查询使用流式数据源的对象类型吗？

可以，[查询本体](/docs/foundry/object-backend/overview/#object-set-service-oss)]的方式对于流式对象类型和批处理对象类型完全相同。
