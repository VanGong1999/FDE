<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontologies/compute-usage/
  原文标题: Documentation | Usage > Ontology indexing compute
  所属栏目: ontologies
  抓取时间: 2026-12-02
-->
# 计算用量：本体索引

Foundry 的本体（Ontology）将对象存储在本体索引中。这是一种针对快速访问而优化的存储格式。Foundry 数据集中的数据可以是任意大小或格式，因此需要执行数据转换，才能准备数据集数据并将其存储到本体索引中。此过程称为*本体索引*，可用于任意大小的数据集和对象。本体索引的处理成本以计算秒数衡量。本文档介绍本体索引如何使用计算资源，以及如何管理计算用量。

## 衡量本体索引的计算用量

本体索引使用并行化的 Spark 后端读取任意规模的数据集，并将其转换为本体格式。运行索引作业所使用的计算资源取决于计算资源量（driver 和 executor）以及索引作业本身的实际总运行时长。

有关 Spark 用量如何换算为计算秒数的更多信息，请参阅主[使用类型](/docs/foundry/resource-management/usage-types/)文档]。下文提供了[本体索引所使用计算秒数的计算示例](#example-indexing-compute-calculation)。

## 排查本体索引的用量

本体索引作业会显示在 Foundry 的 Builds 应用中，并附加到正在建立索引的对象上。本体索引作业属于 Spark 作业，因此被归类为并行化批处理计算；因此，可以采用与同一后端上的其他作业相同的方式衡量本体索引作业，例如代码仓库转换和 Contour 查询。

索引作业可根据触发方式分类。

* *本体索引作业*将数据集索引到本体后端。此类计算用于从数据集生成已建立索引的对象。
* *本体导出作业*将直接在本体中进行的编辑持久化到 Foundry 转换框架中的数据集。由于本体导出作业通常仅处理编辑内容，而编辑内容是完整对象集合的严格子集，因此这类作业往往小于完整的索引作业。

## 影响本体索引用量的因素

本体索引作业必须读取所有需要建立索引的数据，并将其转换为本体后端能够快速存储、搜索和编辑的格式。

读取和索引数据时的计算用量受以下因素影响：

* **每个对象的记录数**
  * 随着待索引数据集中的记录数增加，对象数量也会增加。每个对象都需要执行一定数量的计算操作才能建立索引，因此对象数量增加会提高索引所需的计算用量。
* **每个对象的属性数**
  * 索引作业必须逐个分析每个对象的每项属性，然后将其写入对象索引。需要分析和索引的属性越多，使用的计算资源就越多。
* **每项属性的大小**
  * 某些属性远大于其他属性。例如，与简单的数值属性相比，包含大量内容的文本属性需要更多空间和计算资源才能完成分析。属性类型越大、越复杂，对相应对象建立索引所需的计算资源就越多。

索引频率也会显著影响本体更新所使用的计算资源。上游数据集上设置的调度会触发对象的自动重新索引。在评估保持对象最新状态对用量的影响时，应考虑该对象及其上游数据集的更新调度。

## 管理本体索引计算用量

可以对本体索引作业进行优化，以减少计算用量。首要且最简单的优化方法是减小索引输入数据的规模，从而减少完成作业所需的工作量。应尽可能采取以下措施：

* 管理输入记录的数量
* 管理每个对象的属性数量
* 管理每个对象中单个属性的大小

另一种优化方法是配置本体索引作业，使其在索引时使用 changelog 策略。Changelog 索引会在执行作业前将作业与现有对象进行比较，从而显著减少每次索引作业需要创建或更新的对象数量。Changelog 索引需要更多配置，并遵循更新策略，但可以带来数量级级别的性能和效率提升。

## 索引计算资源用量示例

索引作业以并行化 Spark 作业的形式运行，可以在 Builds 应用中查看。以下是一个索引作业的示例。本体索引作业会根据作业规模自动选择驱动程序和执行程序的大小。

```
Driver:
    num_vcpu: 1
    GiB_RAM: 6
Executors:
    num_vcpu: 1
    GiB_RAM: 4
    num_executors: 2
Total Runtime: 10 seconds

Calculation:

driver_compute_seconds = max(num_vcpu, GiB_RAM / 7.5) * runtime_in_seconds
                       = max(1vcpu, 6GiB / 7.5) * 10sec
                       = 1 * 10 = 10 compute-seconds

executor_compute_seconds = max(num_vcpu, GiB_RAM / 7.5) * num_executors * runtime_in_seconds
                         = max(1vcpu, 4GiB / 7.5) * 2executors * 10sec
                         = 1 * 2 * 10 = 20 compute-seconds

total_compute_seconds = driver_commpute_seconds + exeucutor_compute_seconds
                      = 10 compute-seconds + 20 compute-seconds
                      = 30 compute-seconds

```
