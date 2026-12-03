<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-indexing/funnel-streaming-pipelines/
  原文标题: Documentation | Indexing > Funnel streaming pipelines
  所属栏目: object-indexing
  抓取时间: 2026-12-02
-->
# Funnel 流式数据管道

除了[批处理本体数据索引](/docs/foundry/object-indexing/funnel-batch-pipelines/)之外，Object Storage v2 还支持将 [Foundry 流](/docs/foundry/data-integration/streams/)用作[输入数据源](/docs/foundry/object-permissioning/managing-object-security/#object-input-data-sources)，以低延迟方式将流式数据索引到本体中。与非流式 Foundry 数据集所用的批处理基础设施不同，流支持在数秒或数分钟内将数据索引到 Foundry 本体中，从而满足对延迟敏感的运营工作流需求。

:::callout{theme="neutral"}
如果对本体流式行为还有更多疑问，请查阅我们的[常见问题](/docs/foundry/object-indexing/faq/#can-i-backfill-large-scale-historical-data-for-object-types-with-streaming-datasources)文档。 <br><br>
有关流式数据管道的性能和延迟，请查阅我们的[流式性能注意事项](/docs/foundry/building-pipelines/streaming-performance-considerations/)文档。
:::

## 流式对象类型当前的产品限制

Object Storage v2 中的流式处理采用“最新更新优先”策略，将每个流都视为变更日志流。如果事件从源端到达时顺序错乱，本体中的数据将不正确。如果能够保证输入流中的顺序，Object Storage v2 流式处理将按相同顺序处理更新。

本体的流式行为及其功能仍在持续开发中；使用本体流式处理之前，请考虑以下当前的产品限制：

* 流式对象类型不支持用户编辑。变通方案包括：将用户编辑作为数据变更推送到输入流中；或者配置一个带有非流式输入数据源的额外对象类型，让用户在该辅助对象类型上进行编辑。此外，也可以将该对象改为由[直接数据源](/docs/foundry/object-indexing/direct-datasources/)支持，从而启用对流支持对象类型的编辑。
* 流式对象类型不支持[多数据源对象类型（MDOs）](/docs/foundry/object-permissioning/multi-datasource-objects/)]。
* 除 Workshop 外，其他 Foundry 前端应用均不支持实时数据刷新，因为从历史上看，它们并非为接收流式更新而设计。尽管流式对象类型的底层本体数据一直在变化，但在 Workshop 之外，每当你需要新数据时，都必须执行刷新。
* 在本体管理器中对象类型的 **数据源** 选项卡下，用户可以为 Funnel 批处理数据管道失败和无效记录配置[监控器](/docs/foundry/object-indexing/funnel-batch-pipelines/#monitor-funnel-pipelines)]。目前，尚不支持为使用流式数据源的对象类型配置监控器或指标（例如，数据管道延迟）。
* 记录大小不得超过 1MB，对象类型包含的属性不得超过 250 个。如果需要将更大的记录流式传入本体，应考虑采用包含更小对象类型的其他本体模型。

## 配置流式对象类型

带有流式输入数据源的对象类型可直接在 [Pipeline Builder](/docs/foundry/pipeline-builder/outputs-add-ontology-output/) 或 [本体管理器](/docs/foundry/ontology-manager/overview/) 中进行配置，方式与其他任何 Foundry 本体对象类型相同。

也可以为[多对多链接类型](/docs/foundry/object-link-types/create-link-type/)配置流式数据源。

如果您尚未配置输入流，可以通过[在 Data Connection 应用程序中集成现有流](/docs/foundry/data-connection/set-up-streaming-sync/)，也可以通过[在 Pipeline Builder 中构建流式数据管道](/docs/foundry/building-pipelines/create-stream-pipeline-pb/)来创建一个。
\:::

创建新对象类型（或使用现有对象类型）后，在本体管理器中导航至**数据源**选项卡，在**底层数据源**部分中选择流输入数据源（如下所示），并将更改保存到 Foundry 本体中。


如需进一步配置输入数据源流，请选择省略号按钮以查看更多选项，如下所示。


**流配置**部分提供了用于优化对象类型流式处理作业的选项。

* **流计算配置文件：** 默认情况下，对象类型的流式处理作业使用适用于大多数输入流的计算配置文件。但是，以超高吞吐量流为数据源的对象类型可能需要更多资源，以免数据管道出现滞后。相反，以低吞吐量流为数据源的对象类型可以使用较小的配置文件，从而节省计算资源成本。如果所有可用选项均不适合，请联系您的 Palantir 代表。
* **流一致性保证：** 默认情况下，对象类型的流式处理作业采用“恰好一次”一致性保证。与“至少一次”相比，这会增加延迟，但可确保 Foundry 应用程序恰好接收一次对象集更新。启用“至少一次”一致性保证可以降低延迟；但在极少数情况下，当对象集发生变化时，Foundry 应用程序可能会收到重复更新。例如，基于对象集的自动化可能会多次触发。对于对延迟敏感的对象类型，请考虑启用“至少一次”一致性保证。


:::callout{theme="warning"}
修改对象类型的流配置会重启其关联的流式处理作业，导致新流式记录的处理出现短暂延迟。
:::

## 调试流式数据管道

流与本体之间的接口在概念上可以视为类似于[变更日志数据集](/docs/foundry/object-indexing/funnel-batch-pipelines/#changelog)。输入流中的每条记录都会包含要写入本体的各个属性的数据。每条记录都会更新指定对象的所有属性，该对象由主键标识。可以通过在输入流上设置元数据，在输入记录中指定删除操作。

Funnel 将按照记录写入数据源流的顺序对这些记录建立索引，因此应对这些流按主键进行分区，并按事件时间戳进行排序；这可以在上游的 [Pipeline Builder](/docs/foundry/pipeline-builder/core-concepts/#pipeline-outputs) 数据管道中完成。

如果您在流式数据管道方面遇到问题，请参阅[调试失败的流](/docs/foundry/optimizing-pipelines/debug-stream/)文档。

要查看对象类型流式处理作业的详细信息和指标，请选择数据管道图中的**流**气泡。
