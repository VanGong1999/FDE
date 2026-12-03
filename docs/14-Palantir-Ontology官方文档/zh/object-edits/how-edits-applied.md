<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-edits/how-edits-applied/
  原文标题: Documentation | Object edits and materializations > How user edits are applied
  所属栏目: object-edits
  抓取时间: 2026-12-02
-->
# 用户编辑的应用方式

可以在本体管理器的**数据源**选项卡中使用 **编辑**开关启用或禁用用户编辑，如下方截图所示。


## 通过操作编辑对象

本节介绍本体如何使用操作管理对象编辑。

当操作应用于对象、链接或对象集时，数据修改逻辑会立即应用到对象数据库中的索引，并定期以由 Funnel 拥有和管理的 Foundry 数据集形式刷新至持久存储。有关更多信息，请参阅[用户编辑的持久存储](#persistent-storage-of-user-edits)相关文档。

### 对实时数据的用户编辑

触发操作时，Actions 服务会向 Funnel 服务发送修改指令。该指令存储在由 Funnel 管理的队列中；该队列跟踪偏移量，以支持同时发生的用户编辑。对于任何对象类型以及任何带连接表的多对多链接类型，Object Storage v2 都会跟踪这些偏移量。这些偏移量会应用到对象数据库中的实时索引数据；如果本体查询过程中发生的对象读取晚于用户修改的发送，则保证该对象读取包含这些用户编辑。

### 如何丢弃、清除或删除现有用户编辑

已经包含用户编辑的数据只能通过进一步的用户编辑来更新。除非进行额外的用户编辑（例如对象操作）来更新对象或重新创建对象，否则没有任何机制可以直接撤销单次用户编辑或删除。

在某些情况下，你可能需要丢弃所有现有用户编辑，将所有对象的状态重置为与输入数据源中的状态一致。例如，你可能希望删除测试对象类型期间应用的所有用户编辑，然后再在生产环境中发布该对象类型。

Object Storage v2 提供了用于迁移用户编辑的[模式迁移框架](/docs/foundry/object-edits/schema-migrations/)。可以使用["丢弃所有编辑"](/docs/foundry/object-edits/schema-migrations/#list-of-supported-schema-migrations-in-osv2)指令丢弃对象类型上的所有现有用户编辑。在本体管理器的**数据源**选项卡中，点击**编辑**部分的**删除编辑**按钮，即可应用此迁移指令。


Object Storage v1 (Phonograph) 不支持模式迁移，但从对象类型中移除回写数据集配置会删除所有现有用户编辑，可以将其用作变通方案。

## 本体实体版本控制

在应用操作的过程中，系统会出于各种目的加载对象类型定义和对象实例，例如用于操作校验、[函数](/docs/foundry/action-types/function-actions-overview/)以及操作[副作用](/docs/foundry/action-types/side-effects-overview/)。对象实例可能会在应用操作期间发生变化，因此保证事务性非常重要，以避免潜在的数据正确性问题（例如将操作应用到对象的错误版本）。

本体包含用于检查对象类型和对象实例版本一致性的机制；Object Storage v1 (Phonograph) 与 Object Storage v2 的行为有所不同。

### 前端使用方与 Actions 服务端之间的实体版本控制

请考虑以下场景：用户在[操作表单](/docs/foundry/action-types/getting-started/#edit-parameters)]中加载版本 `{V1, V2, V3, ...}` 下的对象属性值。前端消费应用程序调用 Actions 服务器的 `/apply` 端点并传入这些对象属性值，但请求中未包含版本信息。收到该请求后，Actions 服务器在 `/apply` 端点中加载版本 `{V1', V2', V3', ...}` 下的对象。无法保证前端加载的版本 `{V1, V2, V3, ...}` 与 Actions 服务器加载的版本 `{V1', V2', V3', ...}` 始终一致。

### Actions 服务器中的实体版本控制

#### Object Storage v1 (Phonograph) \[计划弃用\]

:::callout{theme="warning" title="计划弃用"}
Object Storage v1 (Phonograph) 目前处于[计划弃用](/docs/foundry/platform-overview/development-life-cycle/)]开发阶段，并将在 June 30, 2026 后不可用。请将您的对象类型和链接类型迁移到 Object Storage v2。有关更多信息，请参阅 [Upgrade Assistant](/docs/foundry/upgrade-assistant/overview/)] 中的 `Migrate object types and many-to-many link types from Object Storage v1 to v2` 干预项。
如果您对工作流中的 OSv1 到 OSv2 迁移有任何疑问，请联系 Palantir Support。
:::

使用 Object Storage v1 (Phonograph) 时，Actions 服务器会跟踪已加载对象的版本，并在整个操作执行期间从缓存中加载相同版本。应用用户编辑时，对象版本会包含在请求中。随后，Object Storage v1 (Phonograph) 会检查是否有任何对象版本发生变化；如果检测到变化，则会抛出 `StaleObject` 错误。

这些检查确保 Actions 服务器内的整体一致性。例如，Object Storage v1 保证一项操作生成同步 [Webhook](/docs/foundry/action-types/webhooks/)]、执行和验证时，均基于对象的同一版本，并在此版本上应用编辑。不过，系统不会检查属性层面的对象变更，因此，对对象无关属性的用户编辑仍可能触发 `StaleObject` 冲突。

#### Object Storage v2

使用 Object Storage v2 时，Actions 服务器在将用户编辑提交给 Funnel 服务之前，会执行自身的对象版本检查。不过，与 Object Storage v1 (Phonograph) 相比，检查范围仅限于服务器所收集版本的一个有限子集。

Actions 服务器仅检查直接用于生成编辑的对象版本。例如，如果对象 `A` 的某个属性被复制到对象 `B` 上，则会检查对象 `A` 的版本；而且，仅会将这些版本与已编辑对象的版本进行核对。

这种行为降低了 `StaleObject` 冲突的发生频率，但相应地削弱了 OSv2 提供的保证。在 Object Storage v2 中，Actions 服务在整个操作 `/apply` 执行期间始终加载处于相同版本的对象，但不保证在编辑生成之外读取的对象在操作过程中未发生变化。

#### 跨后端操作

如果操作类型同时修改 OSv1 和 OSv2 中的对象，则该操作类型被视为“跨后端”。在此情况下，Actions 服务会对以下对象执行检查：

* OSv1 中所有已读取和/或已编辑的对象，以及
* OSv2 中所有已编辑的对象。

## 用户编辑的持久化存储

对象数据库中的所有索引数据都被视为临时数据，因此必须通过其他方式对所有本体数据进行持久化存储。同样，通过 Actions 应用的用户编辑也必须进行持久化存储。为对象类型提供数据支持的 Foundry 数据源，已经以 Foundry 数据集、受限视图等形式进行持久化存储。

如 [Funnel 数据管道文档](/docs/foundry/object-indexing/funnel-batch-pipelines/) 所述，Funnel 服务拥有并管理多个 Foundry 数据集，其中包括一个合并数据集，用于合并来自数据源和用户编辑的数据。合并数据集会自动构建；这样可以确保队列中存储的用户编辑被持久存储在 Foundry 中，并清空队列，以防队列过大。默认情况下，此构建作业会在以下情况下触发：

* 每当对象类型数据源中发生新的数据事务时，或
* 如果数据源中没有新数据，且检测到任意对象存在编辑，则每 6 小时触发一次。

## 解决用户编辑与数据源更新之间的冲突

Foundry 本体（Ontology）中的对象既可由输入数据源创建和修改，也可通过用户编辑进行创建和修改。当单个对象（即具有特定主键值的行或对象）同时从输入数据源和用户编辑接收数据时，必须使用 *冲突解决策略* 透明地解决这些接收到的值之间的冲突。

:::callout{theme="warning"}
删除操作不视为编辑。删除操作一旦应用，无论数据源处于何种状态，该对象都不再可见。如果随后重新创建该对象，它不会继承之前的编辑。
:::

解决冲突有两种策略：

* [策略 1：应用用户编辑（默认）](#strategy-1-apply-user-edits-default)
* [策略 2：应用最新值](#strategy-2-apply-most-recent-value)

### 策略 1：应用用户编辑（默认）

采用此策略时，对象的最终状态始终由应用于该对象的用户编辑决定，无论同一对象中已编辑属性之后是否发生数据源更新。

请参阅下方流程图，根据用户编辑和数据源更新确定对象的最新状态。


下表展示了采用“用户编辑始终优先”的冲突解决策略时，特定对象在接收用户编辑和输入数据源更新后，其状态将如何更新。

| 时间 | 当前数据源行状态 | 用户编辑 | 最终对象状态 | 说明 |
| --- | --- | --- | --- | --- |
| T0 | `columns = {pk_column = pk1, col1 = val1, col2 = val2}` |  | `properties = {pk_column = pk1, col1 = val1, col2 = val2}, deleted = false` |  |
| T1 | `columns = {}` |  | `properties = {}, deleted = true` | 该行从数据源中消失，且对象不再存在于 Palantir 本体（Ontology）中 |
| T2 | `columns = {pk_column = pk1, col1 = val1, col2 = val2}` |  | `properties = {pk_column = pk1, col1 = val1, col2 = val2}, deleted = false` | 同一行重新出现在数据源中 |
| T3 | `columns = {pk_column = pk1, col1 = val1, col2 = val2}` | 修改对象：`properties = {pk_column = pk1, col2 = newVal2}` | `properties = {pk_column = pk1, col1 = val1, col2 = newVal2}, deleted = false` | 用户运行 `Modify object` 操作 |
| T4 | `columns = {}` |  | `properties = {}, deleted = true` | 该行再次从数据源中消失，且对象不再存在于本体中 |
| T5 | `columns = {pk_column = pk1, col1 = val1, col2 = val2}` |  | `properties = {pk_column = pk1, col1 = val1, col2 = newVal2}, deleted = false` | 同一行重新出现在数据源中，且该行重新出现时，先前的用户编辑仍应用于对象 |
| T6 | `columns = {pk_column = pk1, col1 = newVal1, col2 = val2}` |  | `properties = {pk_column = pk1, col1 = newVal1, col2 = newVal2}, deleted = false` | 未经编辑的属性（`col1`）从输入数据源接收到数据更新，并将该更新应用于对象 |
| T7 | `columns = {pk_column = pk1, col1 = newVal1, col2 = val2}` | 删除对象 | `properties = {}, deleted = true` | 用户运行 `Delete object` 操作，且对象不再存在于本体中 |
| T8 | `columns = {pk_column = pk1, col1 = newVal1, col2 = val2, col3 = null}` |  | `properties = {}, deleted = true` |  |
| T9 | `columns = {pk_column = pk1, col1 = newVal1, col2 = val2, col3 = null}` | 创建对象：`properties = {pk_column = pk1, col3 = val3}` | `properties = {pk_column = pk1, col1 = null, col2 = null, col3 = val3}, deleted = false` | 用户运行 `Create object` 操作 |
| T10 | `columns = {pk_column = pk1, col1 = newVal1, col2 = newVal2, col3 = newVal3}` |  | `properties = {pk_column = pk1, col1 = null, col2 = null, col3 = val3}, deleted = false` | 由于先前执行了 `Create object` 操作，`col3` 虽在输入数据源中更新，但不再纳入对象的最终状态 |
| T11 | `columns = {pk_column = pk1, col1 = newVal1, col2 = newVal2, col3 = newVal3}` | 修改对象：`properties = {pk_column = pk1, col2 = newVal22}` | `properties = {pk_column = pk1, col1 = null, col2 = newVal22, col3 = val3}, deleted = false` | 用户运行 `Modify object` 操作 |
| T12 | `columns = {}` |  | `properties = {pk_column = pk1, col1 = null, col2 = newVal22, col3 = val3}, deleted = false` | 该行从数据源中消失，但对象仍存在于本体中，其状态与上次由用户编辑创建时一致 |
| T13 | `columns = {pk_column = pk1, col1 = newVal1, col2 = newVal2, col3 = newVal3}` | 删除对象 | `properties = {}, deleted = true` | 该行重新出现，但用户运行 `Delete object` 操作后，对象被删除 |
| T14 | `columns = {pk_column = pk1, col1 = newVal1, col2 = newVal2, col3 = newVal3}` | 修改对象：`properties = {pk_column = pk1, col2 = newVal2, col3 = val3}` | `properties = {}, deleted = true` | 用户对已删除的对象运行 `Modify object` 操作；任何 `Modify object` 操作调用都将失败 |

### 策略 2：应用最近值

采用此策略时，用户编辑会有条件地应用；也就是说，只有当用户编辑的时间戳晚于给定对象来自数据源的时间戳值时，才会应用该用户编辑。由于每次编辑的时间戳都会与数据源中未经编辑的时间戳值进行比较，因此，同一对象上较新的用户编辑可能会应用，而较旧的用户编辑可能不会应用。

#### 配置

冲突解决策略按对象类型配置，并且仅 OSv2 对象类型支持此策略。

用户可以在 Ontology Manager 的 **数据源** 部分配置此选项。对象类型的每个数据源可以采用不同的解决策略。例如，对于由两个数据源支持的对象类型，一个数据源可以使用 `Apply user edits (default)`，而另一个数据源可以使用 `Apply most recent value`。`Apply most recent value` 选项要求数据源包含时间戳类型的属性；日期属性类型不适用于此选项。该时间戳属性用于进行比较，以判定是否应应用用户编辑。该时间戳属性必须采用协调世界时（UTC）。


#### 行为

一旦为某个数据源保存 `Apply most recent value` 冲突解决策略，所有针对以该数据源为底层数据源的属性的用户编辑都将有条件地应用。

对于每次有条件应用的编辑，解决过程会将底层数据源中的时间戳值与该编辑所关联的时间戳进行比较。对于在更改冲突解决策略*之后*应用到这些属性的用户编辑，将根据最终产生该编辑的操作提交时间戳，有条件地应用这些编辑；而对这些属性的任何*现有*编辑，则根据更改冲突解决策略时的时间戳，有条件地应用。

如果底层数据源中时间戳属性的值早于与用户编辑关联的时间戳，则应用该用户编辑；否则忽略该编辑。

如果一次编辑更新了多个数据源中的属性，则这些编辑是有条件地应用还是始终应用，将取决于为相应属性提供支持的数据源所采用的解决策略。

请参考下方更新后的流程图，以根据用户编辑和数据源更新确定对象的最新状态。


以下示例说明了这一行为。假设 `Ticket` 对象类型有两个对象，其底层数据源中包含以下数据，并且已启用 `Apply most recent value` 选项。

| 工单 ID | 标题      | 时间戳                    | 优先级 | 类型            |
|-----------|------------|------------------------------|----------|-----------------|
| 101       | 工单一 | January 1, 2010, 9:00 AM UTC |P1        | 产品缺陷     |
| 102       | 工单二 |                              |P2        | 功能请求 |

假设已对这些工单运行了以下三项操作：

* 这两个工单的标题均在 January 1, 2010 8:30 AM 设置为 "工单"。
* 这两个工单的优先级均在 January 1, 2010 9:30 AM 设置为 "P0"。
* 这两个工单的类型均在 January 1, 2010 10:30 AM 设置为 "未知"。

那么，这两个对象在本体中的观测状态如下：

| 工单 ID | 标题      | 时间戳                    | 优先级 | 类型    |
|-----------|------------|------------------------------|----------|---------|
| 101       | 工单一 | January 1, 2010, 9:00 AM UTC | P0       | 未知 |
| 102       | 工单     |                              | P0       | 未知 |

对于工单 ID 为 101 的工单，标题属性的编辑未生效，因为该编辑是在底层数据源中的 9:00 AM 时间戳之前创建的。然而，对另外两个属性的编辑发生在 9:00 AM 之后，因此已反映在解析后的对象中。

对于工单 ID 为 102 的工单，底层数据源中的时间戳属性没有值，因此无论三个条件编辑各自关联的时间戳为何，它们都会生效。

#### 仅可编辑属性

对于[仅可编辑属性](/docs/foundry/object-link-types/edit-only-properties/)，无论输入数据源上的时间戳为何，用户编辑始终会生效。

回到工单示例[上文](#behavior)，请考虑下表：

|工单 ID| 标题      | 时间戳                    | 优先级 | 团队（仅可编辑属性） |
|---------|------------|------------------------------|----------|---------------------------|
|102      | 工单二 | January 1, 2050, 9:00 AM UTC | P2       | 销售                     |

假设使用操作类型 `Change team` 将 `Team` 属性修改为 `Recruiting`。如果将 `Change team` 操作应用于 `Ticket Two`，团队将设置为 `Recruiting`。无论采用哪种冲突解决策略，由于 `Team` 是仅可编辑属性，编辑都会生效。

当操作同时修改仅可编辑属性和普通属性时，行为保持不变。普通属性编辑会根据条件生效，而仅可编辑属性编辑始终会生效。

#### 仅考虑输入数据源中的值

本体仅将编辑时间戳与输入数据源中的时间戳值进行比较。即使用户通过编辑更改时间戳属性，条件比较也只会在输入数据源中的时间戳与用户应用编辑的时间之间进行。

因此，时间戳属性必须由输入数据源中的时间戳列提供支持。如果源系统未提供用于指示数据馈送更新时间的时间戳值，则可以在数据管道中修改输入数据源的时间戳列。

回到工单示例[上文](#behavior)，请考虑下表：

| 工单 ID | 标题       | 时间戳                    | 优先级 |
|-----------|-------------|------------------------------|----------|
| 101       | 工单一  | January 1, 2010, 9:00 AM UTC | P1       |

假设使用操作类型 `Change Timestamp` 将上述工单的时间戳修改为 `January 1, 2050, 9:00 AM UTC`。

| 工单 ID | 标题       | 时间戳                                                     | 优先级 |
|-----------|-------------|---------------------------------------------------------------|----------|
| 101       | 工单一  | ~~January 1, 2010, 9:00 AM UTC~~ January 1, 2050, 9:00 AM UTC | P1       |

如果现在将 `Change Priority` 操作应用于工单一，优先级仍会设置为 `P0`。
尽管对象中显示的时间戳如此，比较仍只会在输入数据源中的时间戳与用户应用编辑的时间之间进行。
