<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/manage-functions/
  原文标题: Documentation | Function management > Manage published functions
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 管理已发布的函数

一旦发布，所有类型的函数均可使用 **本体管理器** 查看和管理。

## 搜索函数

要搜索函数，请进入 **本体管理器**，然后选择 **函数** 选项卡。
您可以按函数上的大多数元数据搜索函数，包括但不限于函数名称、描述、API 名称和 RID。


## 函数概览页

在本体管理器中，选择一个函数以查看其输入、输出、使用历史记录和[函数指标](/docs/foundry/functions/function-metrics/)，其中包括成功和失败次数以及 P95 执行时长。


## 函数配置页面

某些类型的函数允许您配置超时时间或内存限制等资源。
如果您的函数支持任何配置选项，您可以在 **配置** 选项卡中查看和编辑这些选项。
如果未显示此选项卡，则该函数不支持任何配置选项。

:::callout{theme="warning"}
配置覆盖按函数版本分别应用。根据您发布函数所使用的应用程序，新版本可能采用默认配置，您可能需要重新应用所有配置覆盖。
:::

例如，您可以为 TypeScript 函数配置超时时间，如下图所示。


### 配置继承

函数原生支持在发布新版本时继承配置覆盖。根据语义版本规范，配置从上一个稳定版本继承。如果发布的是非稳定版本，则无论上一个版本是否为稳定发行版本，配置都将从上一个版本继承。

配置继承要求您的存储库包含更新后的模板配置。您可以检查隐藏的 `templateConfiguration.json` 文件，以确认您的存储库当前对应的版本。

* 对于 TypeScript v1 函数存储库，您必须拥有 `parentTemplateVersion >= 3.512.0`
* 对于 Python 函数存储库，您必须拥有 `parentTemplateVersion >= 0.423.0`

## 一致性快照

对于由函数支持的操作，快照行为取决于[操作类型的隔离级别](/docs/foundry/action-types/consistency-guarantees/#isolation-levels)以及函数的快照配置。

一致性快照具有以下特性：

* **数据一致性：** 如果底层数据在请求之间发生变化，函数内的连续本体查询在没有快照的情况下可能返回不同版本的数据。使用快照时，您的函数将基于本体的一致视图运行，类似于数据库事务中的快照隔离。
* **性能提升：** 在所有本体请求中复用同一个快照，可显著提升本体读取性能。使用[快照隔离模式](/docs/foundry/action-types/consistency-guarantees/#snapshot-isolation)的函数支持的操作类型也能获得这一优势。

### 快照配置

如果您需要为高级用例显式管理快照，可以使用以下选项在[函数配置页面](#function-configuration-page)上配置快照行为：

* **默认（推荐）：** 除非遇到与快照有关的错误，否则请保持选中此选项。
* **禁用快照：** 在运行期间，每次查询都需要获取最新数据时，或长时间运行的工作负载导致快照错误时使用。采用读已提交隔离模式的操作类型会禁用快照。
* **启用快照：** 当您需要所有读取操作呈现一致的时间点视图、希望获得更好的读取性能，并且函数能够容忍数据在运行期间不更新时使用。对于大多数用例，不建议采用此选项。

:::callout{theme="success"}
默认情况下，带有数据源的函数不使用快照，而是针对实时数据运行。不建议强制启用快照，因为函数可能执行写入操作或调用外部系统。
:::

## 强制限制

为防止函数在执行时消耗过多资源，系统设置了以下限制。

### 时间限制

默认情况下，函数的运行时长上限为 **60 秒**。可在[函数配置页面](#function-configuration-page)上修改这些限制。

在实时预览中运行时，函数最多可运行 **280 秒**，即使在函数配置页面上修改过限制也是如此。

通过 [Automate](/docs/foundry/automate/overview/)执行的函数最长可异步运行 **4 小时**，其运行时长将超出标准执行限制。

:::callout{theme="warning"}
TypeScript v1 函数还会受到 **30 秒** CPU 时间的限制，且此限制无法配置。函数超出此阈值时，原因通常是数据加载逻辑效率低下。有关如何避免 CPU 超时的建议，请参阅[优化性能](/docs/foundry/functions/optimize-performance/)一节。
:::

### 内存限制

TypeScript v1、TypeScript v2 和 Python 函数的内存限制有所不同。

#### TypeScript v1

函数执行的内存使用量上限为 **128 Megabytes**。很少会达到此限制；通常函数会先遇到时间限制或对象加载限制。

#### 已部署的 Python 函数

已部署的 Python 函数默认内存使用量为 **2 Gigabytes**。目前，无法在函数配置页面上配置已部署 Python 函数的内存使用量。

#### 无服务器 Python 和 TypeScript v2 函数

无服务器函数默认内存使用量为 **1024 Mebibytes**。可在[函数配置页面](#function-configuration-page)上将其配置为 **512 Mebibytes** 至 **5120 Mebibytes**。

### 多线程

对于 TypeScript v1，函数在单个线程上执行，任一时刻仅允许进行一项计算。但是，可以并行加载对象集或链接。有关更多信息，请参阅[优化性能](/docs/foundry/functions/optimize-performance/)。

对于 TypeScript v2 和 Python 函数，可以使用内置的 Node.js `worker_threads` 和 Python `threading` 库实现多线程。

### TypeScript v1 的对象集限制

使用[对象集](/docs/foundry/functions/api-object-sets/)时，如果出现以下情况，调用 `.all()` 或 `.allAsync()` 将抛出错误：

* 一次从对象集中加载超过 **100,000 个对象**。通常，即使仅加载数万个对象，也会触及时间限制或内存限制。对于达到此限制的用例，可考虑通过[聚合](/docs/foundry/functions/api-object-sets/#computing-aggregations)获取汇总数据，或通过[排序和限制](/docs/foundry/functions/api-object-sets/#ordering-and-limiting)获取对象子集。
* 同时执行超过 **3 次[邻域搜索](/docs/foundry/functions/api-object-sets/#search-around)**。

某些聚合和分桶操作也存在限制。有关详细信息，请参阅[聚合](/docs/foundry/functions/api-object-sets/#computing-aggregations)一节。
