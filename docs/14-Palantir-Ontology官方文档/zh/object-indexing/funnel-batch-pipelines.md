<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-indexing/funnel-batch-pipelines/
  原文标题: Documentation | Indexing > Funnel batch pipelines
  所属栏目: object-indexing
  抓取时间: 2026-12-02
-->
# Funnel 批处理数据管道

Funnel 批处理数据管道是内部作业管道，负责以批处理方式编排将数据（包括来自 Foundry 数据源的数据和用户编辑）高效索引到 OSv2 中，从而确保 Palantir 本体（Ontology）中的数据和元数据保持最新。

## Funnel 批处理数据管道的组成

Funnel 批处理数据管道由一系列 [Foundry 构建作业](/docs/foundry/data-integration/datasets/)组成：

* [变更日志](#changelog)
* [合并变更](#merge-changes)
* [索引](#indexing)
* [索引加载](#hydration)

下面的截图展示了一个 Funnel 批处理数据管道示例。


### 变更日志

在变更日志作业中，当数据源接收到新数据或事务时，Funnel 会自动计算所有数据源的数据差异，然后在 Funnel 管道中创建中间变更日志数据集。变更日志数据集接收 [APPEND 事务](/docs/foundry/data-integration/datasets/#transaction-types)，其中包含每个事务中的数据差异，从而提供[增量计算语义](/docs/foundry/data-integration/datasets/#transaction-types)。这些变更日志数据集归 Funnel 所有并由其控制，因此用户无法访问。

### 合并变更

在合并变更作业中，变更日志步骤生成的所有变更日志数据集，以及来自操作（Actions）的所有近期用户编辑，都会依据对象类型的主键进行连接，从而合并所有变更，并将其存储在一个单独的数据集中。这些合并后的数据集归 Funnel 所有并由其控制，因此用户无法访问。

### 索引

变更合并完成后，Funnel 会为每个对象数据库启动一个索引作业，将包含所有合并变更的最终数据集中的所有行转换为与该对象类型所配置的对象数据库兼容的格式。例如，对于标准 OSv2 数据库，上一步合并变更数据集中的所有行都会转换为索引文件；这些文件存储在一个单独的索引数据集中。这些索引数据集归 Funnel 所有并由其控制，因此用户无法访问。

### 索引加载

索引作业完成后，对象数据库必须为查询准备好索引数据。以 OSv2 为例，此准备步骤包括将索引文件从数据集下载到 OSv2 数据库搜索节点的磁盘中。这一称为*索引加载*的过程，是示例 Funnel 批处理数据管道中用于更新对象类型数据的最后一步。

索引加载作业的进度会在本体管理器应用中报告，如下面的截图所示。


这些步骤完成后，对象类型即可使用，并可供外部服务或 Foundry 中的其他服务查询。

## 实时和替换 Funnel 管道

当对象类型发生数据更新或架构更新时，会涉及两条独立的 Funnel 管道。下面的截图展示了这两条 Funnel 管道：


### 实时管道

Funnel *实时管道* 使用来自 Foundry 数据源的新数据更新生产环境中的对象类型。每当相应的数据源更新时，实时管道就会运行。此外，如果检测到用户对对象的编辑，无论基础数据集是否明确发生更新，实时管道都会每六小时运行一次；这可确保在索引的合并变更步骤中，将用户编辑持久写入 Funnel 所拥有的数据集。

用户编辑会立即应用到对象数据库中的索引；每六小时一次的常规作业周期使内置控制机制能够将此数据持久存储在 Foundry 中。

### 替换管道

当对象类型的模式发生变化，且先前数据管道的模式不再是最新的时，必须预配一个新的*替代数据管道*，用于编排对象类型更新。模式变更可能包括：向对象类型添加新的属性类型、更改现有的属性类型，或将对象类型的输入数据源替换为另一个数据源。

在线上数据管道按常规节奏继续运行的同时，Funnel 会在后台编排一条替代数据管道，而不会影响向用户提供的线上数据。替代数据管道首次成功运行后，线上数据管道将被弃用，并由替代数据管道取代；对象类型的模式和数据也将相应更新。

虽然模式变更是 Funnel 预配替代数据管道最常见的原因，但 Funnel 有时也会基于多种启发式方法，出于性能方面的考虑自动预配替代数据管道。

## 增量重建索引与全量重建索引

以下文档专适用于标准 Object Storage v2 数据存储。有关 Object Storage v1（Phonograph）的索引行为，请参阅 [OSv1 文档](/docs/foundry/object-databases/object-storage-v1/#incremental-and-batch-reindexing)。

### 增量索引（默认）

标准 Object Storage v2 数据存储会自动计算数据源中每个新事务的数据差异，并且仅对新的数据更新进行增量索引。Funnel 数据管道默认对所有对象类型使用增量索引。相比必须重新索引全部数据，增量索引能够让 Funnel 数据管道运行得更快。

例如，假设您有一个包含 100 个对象的对象类型，其对应的数据源有 100 行。如果在一次新的数据更新中有 10 行发生变化，那么无论输入数据源中的[事务类型](/docs/foundry/data-integration/datasets/#transaction-types)为何，[Funnel 批处理数据管道](/docs/foundry/object-indexing/funnel-batch-pipelines/)都不会重新索引全部 100 个对象，而是会在变更日志数据集中创建一个新的 `APPEND` 事务，其中仅包含修改过的 10 行。

#### 增量数据集的增量索引

[Object Storage v2](/docs/foundry/object-backend/overview/#object-storage-v2-architecture)在同步由增量数据集支持的对象类型时采用“最新事务优先”策略。如果数据集中同一主键对应多行，则最新事务中那一行的数据将保留在本体中。单个事务内不能存在重复的主键。这一行为与[用户编辑和数据源更新冲突](/docs/foundry/object-edits/how-edits-applied/#resolve-conflicting-user-edits-and-datasource-updates)的处理方式无关。

假设某个增量数据集通过 `APPEND` 事务接收行更新，这通常称为变更日志数据集。同一数据的新版本表示为一行新记录，其值已更新但主键保持不变，并在一个事务中追加到数据集中。默认情况下，名为 `is_deleted` 的列不会被视为删除列。若要使用删除列，数据源模式必须包含用于标识该列的旧版 Object Storage v1 变更日志元数据。

Object Storage v2 按如下方式同步变更日志数据集：

* 如果一个主键出现在多个事务中，将保留最新事务中的那一行。
* 每个事务中，每个主键最多只能包含一行。
* 仅当旧版 Object Storage v1 变更日志元数据中声明了删除列时，才会识别该删除列。

您很可能需要在变更日志数据集上执行增量窗口转换，以确保每个事务中每个主键最多包含一行。

```python
from pyspark.sql.window import Window
from pyspark.sql import functions as F

ordering_window = Window().partitionBy('primary_key').orderBy(F.col('ordering').desc())
df = df.withColumn('rank', F.row_number().over(ordering_window))
df = df.filter((F.col('rank') == 1) & ~F.col('is_deleted'))
```

#### Iceberg 表数据源

用作 OSv2 对象类型数据源的 [Iceberg 表](/docs/foundry/iceberg/overview/)]，其当前内容中每个对象主键最多只能包含一行。Iceberg 在追加行时不会强制执行此要求。

在数据集和 Iceberg 表中，追加行都会保留原有行。对于[增量数据集](#incremental-indexing-of-incremental-datasets)，OSv2 会使用每个主键最近一次事务中的行来填充已索引对象。Iceberg 表数据源不支持通过追加重复主键的行来更新对象。

:::callout{theme="warning"}
以 Iceberg 表为后端的对象类型不支持重复主键。存在重复项时，增量索引可能看似成功，但只要仍有重复主键，完整重新索引就会失败。此外，如果删除某个重复行，即使表中仍有另一行具有相同主键，对象也可能从索引中移除。
:::

为确保主键唯一，请仅追加具有新主键的行，并使用 [`UPDATE` 或 `MERGE INTO`](/docs/foundry/iceberg/advanced-apis/#row-edits-in-pyspark) 修改现有行。

在将数据集数据源迁移到 Iceberg 表之前，请确保数据管道使主键在该表当前的全部内容中保持唯一。如果数据管道通过追加包含现有主键的行来更新对象，请继续使用数据集数据源，直到数据管道能够在该表当前的全部内容中维持主键唯一。

#### 视图的增量索引

[数据集视图](/docs/foundry/data-integration/views/)在增量索引方面存在限制。由于视图对底层数据结构进行了抽象，Funnel 会尝试使用增量构建来节省成本。不过，存在以下限制：

* **带删除列的视图**始终会进行完整重新索引，因为 Funnel 无法确定哪些行已被删除。
* 当去重列中的值与事务顺序发生冲突时，**增量构建可能会产生不一致的结果**。Funnel 采用“最后编辑优先”策略：如果某些行位于增量窗口之外，则会忽略这些行，即使它们的去重列值更大。为避免这种情况，可以添加删除列以触发完整重新索引，也可以确保去重列的值随每次事务递增。
* 对底层数据集采用[**从最新视图中删除数据的保留策略**](/docs/foundry/retention/manage-retention-policies/#latest-view-transaction-deletion)时，如果旧数据被删除，可能会产生意外结果。在这种情况下，完整重新索引将产生正确结果。

### 完整重新索引（特殊情况）

在以下情况下，Funnel 数据管道将使用批处理索引（重新索引所有对象）：

* 如果输入数据源中超过一定比例的行在同一事务中被修改，与计算变更日志并执行增量索引相比，重新索引的计算成本可能更低，速度也可能更快。默认阈值设为同一事务中发生更改的行数达到 80%。
* 当对象类型的模式发生某些更改而需要 [Funnel 替换数据管道](/docs/foundry/object-indexing/funnel-batch-pipelines/#replacement-pipelines) 时，该管道会在后台创建一个全新的 Funnel 数据管道（包括 OSv2 索引）。
* 当用户通过本体管理器触发完整重新索引时。


## 监控 Funnel 数据管道

Funnel 数据管道由多个构建作业组成；[监控视图](/docs/foundry/monitoring-views/overview/)允许用户通过创建一组[监控规则](/docs/foundry/monitoring-views/overview/#add-a-monitoring-rule)来跟踪 Funnel 数据管道中特定作业的运行状况。

用户可以在本体管理器中选择 **监控此对象类型的运行状况**，以创建监控视图。这会将用户带至 Data Health 应用的[监控视图](/docs/foundry/monitoring-views/overview/)选项卡，如下方截图所示。


在监控视图选项卡中，用户可以为实时数据管道和替换数据管道中的作业创建监控规则。用户还可以添加 **同步传播延迟** 规则，以便在对象数据库中已索引数据的新鲜度超过规则中定义的阈值时收到通知。

相比之下，Object Storage v1 (Phonograph) 使用[健康检查](/docs/foundry/maintaining-pipelines/recommended-health-checks/#optional-checks)来监控本体实体的同步；OSv1 中针对对象类型只有一个同步作业，用户可以直接在同步作业上定义这些健康检查。

## 调试数据管道

Foundry 构建作业可能因多种原因而失败。对对象类型的底层数据源拥有 `View` 权限的用户，可以通过对象类型 **数据源** 选项卡中的 **实时数据管道** 仪表板查看数据管道错误。在数据管道图中选择失败的作业，然后选择 **失败作业**，如下方截图所示。


或者，用户可以进入 [Builds 应用](/docs/foundry/data-integration/application-reference/#builds)，通过左侧面板中的搜索过滤器按对象类型筛选，以列出给定对象类型的所有构建作业。
