<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-backend/osv1-osv2-migration/
  原文标题: Documentation | Overview and getting started > Migrate from OSv1 to OSv2
  所属栏目: object-backend
  抓取时间: 2026-12-02
-->
# 从 Object Storage v1（Phonograph）迁移到 Object Storage v2

要实现 [Object Storage v2（OSv2）](/docs/foundry/object-backend/overview/) 中的改进，需要调整架构，将 Object Storage v1（Phonograph）中使用连接表的对象类型和多对多链接类型迁移到 Object Storage v2（OSv2）。

:::callout{theme="warning"}
所有对象类型都必须从 Object Storage v1 迁移到 v2。[本体管理器](/docs/foundry/ontology-manager/overview/)]为迁移对象类型和多对多链接类型提供了一体化框架。
:::

Foundry 本体（Ontology）不要求一次性迁移所有对象类型和多对多链接类型。在部分对象类型仍位于 Object Storage v1（Phonograph）、另一些位于 Object Storage v2（OSv2）的情况下，它仍可正常运行。Foundry 的[本体管理器](/docs/foundry/ontology-manager/overview/)]还支持[批量迁移本体类型](#bulk-migrations)]。

## 运行迁移前的注意事项

### 迁移行为

* 对对象类型上的本体定义进行任何更改，若会导致 [Funnel 替换数据管道](/docs/foundry/object-indexing/funnel-batch-pipelines/)，则将中止所有正在进行的迁移。为避免这种情况，请确保对象类型架构在整个迁移期间（包括浸泡期）保持稳定，并在启动迁移*之前*进行任何架构变更。
* Object Storage v1 (Phonograph) 的注册信息会针对在本体管理器中保存的任何更改同步更新。然而，Funnel 会异步记录本体定义的更改，因此从本体管理器中保存本体更改到 Funnel 检测到该更改之间会存在延迟。因此，在本体保存后数秒内，`start` 或 `abort` 等迁移事件可能才会出现在本体管理器中。
* Object Storage v1 (Phonograph) 支持直接通过 Object Storage v1 (Phonograph) 编辑 API 编辑对象类型和链接类型。此交互方式已弃用，且与 OSv2 不兼容。在发起存在用户编辑的对象类型的迁移之前，请确保您的[使用方式兼容](#incompatible-usage)。然后，在本体管理器中找到该对象类型，并转到 **数据源** 选项卡。开启 `Only allow edits via actions`，以解除对该对象类型迁移的阻止。
* 从定义迁移的那一刻起，用户编辑将在整个迁移期间（包括浸泡期）自动禁用。迁移过程中无法提交新的用户编辑，但对象读取仍可正常访问，不受干扰。
* 迁移可以选择是否保留对象类型的编辑历史和归属信息。
  * 启用此选项后，迁移过程将包含编辑历史，从而产生用于处理和存储的额外计算成本。
  * 如果未启用保留编辑历史选项，迁移期间将不会保留对象类型的编辑历史和归属信息，而是将 Object Storage v1 (Phonograph) 中每个对象实例的最新状态迁移到 Object Storage v2。迁移完成后，将无法再从 Object Storage v1 (Phonograph) 恢复完整的编辑历史。用户必须确认，迁移到 Object Storage v2 时，用户编辑历史（操作）将不予保留，Action Logs 除外。
* 迁移包含十进制属性的对象类型时，可能需要执行额外操作来设置十进制属性的 Precision 或 Scale 值。如果对象包含十进制属性，或者需要为该属性设置十进制的 Precision 或 Scale，则可能出现以下错误：
  * 错误：在配置迁移到 Object Storage v2 时出现 `The current version of the object type has an invalid definition which Object Storage v2 is unable to index. ObjectsDataFunnel:DecimalPropertyTypeMissingPrecisionOrScale`
  * 错误：`Precision does not match backing column.`
  * 错误：`Scale does not match backing column.`
* 要解决这些与包含十进制属性的对象类型有关的错误，请执行以下步骤：
  1. 在本体管理器中转到 **属性** 选项卡。
  2. 选择出现错误的属性。
  3. 为该属性设置所需的 Precision 和 Scale 值。点击 **修复** 按钮，将根据底层数据自动设置 Precision 和 Scale 值。

### 不兼容的使用方式

Object Storage v2 中的某些交互被视为[破坏性变更](/docs/foundry/object-backend/object-storage-v2-breaking-changes/)，且它们与 Object Storage v2 不兼容。此类不兼容的使用情况会在[本体管理器](/docs/foundry/ontology-manager/overview/)中进行跟踪和报告。选择 **不兼容的使用方式** 告警项后，将以可视化形式展示过去 30 天内的所有不兼容使用情况，以帮助解决问题。如果无法访问 **不兼容的使用方式** 视图，请联系您的 Palantir 代表咨询如何启用此功能。


#### 非阻塞的不兼容用法

某些不兼容用法（例如直接调用 Object Storage v1（Phonograph）端点的 API）不会阻碍启动向 OSv2 的迁移，但会在对象类型迁移到 OSv2 之后失败。


您应当排查不兼容用法，并判断是否需要采取相应措施，例如将直接调用 Object Storage v1（Phonograph）改为通过 [Object Set Service](/docs/foundry/object-backend/overview/#object-set-service-oss)] 进行对象查询/读取、通过 [操作（Actions）](/docs/foundry/object-backend/overview/#actions)] 进行对象编辑，以及通过 [Ontology Metadata Service](/docs/foundry/object-backend/overview/#ontology-metadata-service-oms)] 获取对象类型的元数据信息。如果这些不兼容用法已不再适用，或者中断后不会造成后果，您可以直接启动迁移，无需先做整改。

#### 阻塞的不兼容用法

OSv1 与 OSv2 之间的其他变更（例如未启用仅通过操作进行编辑）会主动阻止在本体管理器中完成迁移。


在这种情况下，您必须先移除所有不兼容用法，然后才能开始迁移。

#### 无不兼容用法

不存在任何不兼容用法或破坏性变更的对象类型，会在横幅中显示绿色对勾图标，表示该对象类型已准备好迁移。


## 迁移实体

### 启动迁移

要启动迁移，请前往对象类型的 **数据源** 选项卡（或带有连接表的多对多链接类型的 **数据源** 选项卡），找到 **索引元数据** 部分。如果该对象类型符合迁移条件，您可以选择 Object Storage v2 单选按钮，它会打开一个用于选择迁移参数的向导。如果未显示该部分，则很可能您所使用的本体已对所有对象类型和连接表链接类型强制启用了 Object Storage v2。

Ontology Metadata Service 会跟踪由 Object Storage v1（Phonograph）支撑的对象类型的不兼容用法。当您尝试迁移存在不兼容用法的对象类型时，它会触发告警。您还必须确保对象类型 schema 中不包含任何破坏性变更。


### 过渡窗口

**过渡窗口** 选项允许您设置偏好的时间窗口，以便安全地完成迁移；例如，您可以指定一周中的某一天和某个时间点，在该时段内对象类型的使用场景活动最少。请注意，迁移流程开始后，启动首个 Funnel 数据管道最多可能需要 30 分钟。只有在对 OSv2 的首次同步成功完成后，才会计算过渡窗口；如果该同步完成时某个窗口已在进行中，则该窗口不予计入。如果无法在第一个过渡窗口内完成迁移，Object Set Service 将等待下一个窗口，才会开始从 OSv2 读取数据。

如果未设置过渡窗口，迁移将在首个 Funnel 数据管道成功后立即开始。


### 已禁用的操作类型

在迁移期间，用户将无法应用编辑——从定义迁移的那一刻起，这些编辑在整个迁移期（包括浸泡期）内都会被自动禁用。对象读取仍可正常访问，不受中断影响。

### 浸泡期

如果需要在迁移过程中回退到对象存储 v1（Phonograph），则可以在**稳定观察期**内完成此操作，而无需重新为数据建立索引。在稳定观察期结束之前，迁移框架将持续更新对象存储 v1（Phonograph）索引和对象存储 v2（OSv2）索引。稳定观察期可以按天设置，最长为 14 天（也可指定小时），并且只有在迁移通过过渡窗口后才会开始。将稳定观察期设置为 0 天后，一旦 OSv2 索引准备就绪且过渡窗口启用，系统就会删除该对象类型的 OSv1 索引。

在稳定观察期内，Foundry 本体后端会自动将所有查询路由至 OSv2，并拒绝任何发往 OSv1 的请求。您可以利用这段时间验证读取对象类型的工作流在迁移后是否按预期运行。如果在稳定观察期内遇到任何问题，可以[中止迁移](#aborting-the-migration)，立即切换回使用 OSv1 索引。

稳定观察期结束后，将无法再回滚至 OSv1。如有任何疑问，请联系 Palantir 支持团队。

:::callout{theme="success"}
在稳定观察期内，对象类型将同时在 OSv1 和 OSv2 中建立双重索引；这会消耗额外的计算和存储资源。如果希望避免额外的资源消耗，可以在配置迁移时将稳定观察期设置为 0 天。
:::


### 迁移回写数据集

在对象存储 v1（Phonograph）中，需要使用[回写数据集](/docs/foundry/slate/references-writeback/)才能在对象类型或带连接表的多对多链接类型上启用用户编辑。对象存储 v2 使用[物化数据集](/docs/foundry/object-edits/materializations/#comparison-of-writeback-datasets-and-materialized-datasets)取代回写数据集。对象存储 v2 无需物化数据集即可启用用户编辑。在 OSv2 中使用可选的物化数据集时，只有下游使用需要执行物化，才需要创建相应的物化数据集。

对象类型和链接类型的回写数据集可以在 OSv2 中作为物化数据集进行迁移。物化数据集将保留相同的列，从而继续兼容现有的下游数据管道。仅当您在其他应用中使用现有的回写数据集时，此开关才适用。如果选择不迁移回写数据集，数据集本身不会被删除，而是会转为静态，并保留上次构建时的数据。用户编辑仍会迁移至 OSv2。

:::callout{theme="warning"}
如果回写数据集包含未映射到任何对象类型属性的列，这些列将作为迁移的一部分被丢弃。
:::


### 中止迁移

如果切换到对象存储 v2 后出现性能回退或遇到错误，您可以在稳定观察期内安全地中止正在进行的迁移，并回退至 OSv1。在整个迁移过程中，迁移框架会确保 OSv1 索引随任何新数据同步保持最新。

如果被迁移的对象类型已有用户编辑，那么在迁移完成之前将禁用任何新的用户编辑。

### 同步失败

您的对象类型可能会在迁移过程中同步失败。如果出现这种情况，您会在对象类型的**数据源**选项卡的**索引元数据**部分看到一个 `PIPELINE_FAILED` 错误。此时，请按照[调试 Funnel 批处理数据管道](/docs/foundry/object-indexing/funnel-batch-pipelines/#debug-a-pipeline)中的说明调查并解决问题。


### 批量迁移

您可以导航至左侧导航栏中的 **对象类型** 部分，同时选择多个对象类型，使用相同的过渡窗口和浸泡时间配置批量运行迁移。该流程和设置向导与迁移单个对象类型时相同。我们建议逐步进行迁移，每次批量迁移少于 100 个实体，以避免意外复杂性或错误。

对于仅启用 OSv2 的本体，此向导不会出现在界面中。
