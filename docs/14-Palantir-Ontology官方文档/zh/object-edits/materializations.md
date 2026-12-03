<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-edits/materializations/
  原文标题: Documentation | Object edits and materializations > Materializations
  所属栏目: object-edits
  抓取时间: 2026-12-02
-->
# 物化

最新数据对于许多 Foundry 工作流至关重要。本体用户可以对来自本体的已索引数据进行**物化**，将输入数据源中的数据与用户编辑结合起来，生成包含每个对象最新状态的数据。

## 物化的使用场景

物化的两个主要使用场景是：

* 构建下游 Foundry 数据管道，其中需要包含每个对象最新状态（包括用户编辑）的数据。
* 支持下载某个对象类型下所有对象最新状态的本体数据。

:::callout{theme="success"}
我们建议在 Foundry 中通过创建物化数据集来编排批量下载，并通过其他 Foundry 数据集现有的下载工作流发起下载，例如[数据导出](/docs/foundry/analytics/exporting-outputs/#data-export)以及通过 [Foundry 转换](/docs/foundry/code-repositories/prepare-datasets-download/#prepare-datasets-for-download) 导出。
:::

## 创建物化数据集

在本体管理器的**数据源**选项卡中切换[**编辑**配置](/docs/foundry/object-edits/how-edits-applied/)]，即可进入**物化**选项卡。在**物化**选项卡中，您可以根据[输入数据源类型](/docs/foundry/object-permissioning/managing-object-security/#object-input-data-sources)，使用各种配置创建物化对象数据集或对象受限视图。物化数据集会自动更新，且无法在数据集预览中手动构建。


## 回写数据集与物化数据集的比较

在 Object Storage v1 (OSv1)（也称为 phonograph）中，[回写数据集](/docs/foundry/slate/references-writeback/)相当于物化数据集。在 OSv1 中，必须使用回写数据集才能对对象类型或带连接表的多对多链接类型启用用户编辑。

Object Storage v2 (OSv2) 不要求使用物化数据集即可启用用户编辑。相反，用户可以在本体管理器的**数据源**选项卡中切换**编辑**配置，为对象类型启用用户编辑。因此，在 OSv2 中，物化数据集是可选的；只有在上述两个主要使用场景需要时，用户才需要创建物化数据集。OSv2 还允许创建多个物化数据集，以便用户只物化对象类型中的部分属性。

OSv1 回写数据集和 OSv2 物化数据集在其他行为上的差异如下所述。

### 回写数据集和物化数据集中的构建计划

OSv1 (Phonograph) 回写数据集和 OSv2 物化数据集处理构建计划的方式不同。

* 在 OSv1 中，当用户产生新的编辑时，没有相应的机制触发回写数据集的构建。用户可以自行创建[调度](/docs/foundry/building-pipelines/create-schedule/)]，按所需频率构建回写数据集。如果没有新数据，这些构建会自动中止，以避免消耗额外的计算资源。如果未设置调度且未构建回写数据集，则回写数据集中的数据可能无法准确反映本体。
* OSv2 针对两个不同的使用场景采用了不同的处理方式。
  * 如果希望用户编辑在[应用后](/docs/foundry/object-edits/how-edits-applied/)]尽快反映到物化数据集中，用户可以启用用户编辑的**自动**传播。此模式会自动将用户编辑传播到已配置的物化数据集（延迟为几分钟）。这可能会产生额外成本，因为构建频率可能会随着新用户编辑频率的提高而增加。
  * 如果用户编辑传播到物化数据集的延迟并不关键，用户可以配置**定期**构建以降低成本。在此模式下，只要输入数据源出现新数据或每间隔 6 小时，物化数据集就会重新构建。



### 回写和物化数据集的保留策略

回写和物化数据集的保留机制并不相同。

* 在 OSv1 中，回写数据集类似于普通数据集，可以应用平台内指定的特定[保留策略](/docs/foundry/retention/overview/)]。如果定期构建回写数据集，用户便可以回溯对象类型状态的历史快照。

* 在 OSv2 中，物化数据集采用不可自定义的保留机制。历史事务会被持续删除，系统仅保证最新快照可用。在这种情况下，如果必须保留对象类型状态的历史快照，用户就需要在下游设置转换。对于删除对象类型的情况，也适用相同的保留策略；此时，同样需要在下游设置转换，才能保留已删除对象类型的物化数据集。

### 回写和物化数据集的数据集架构

OSv1（Phonograph）回写数据集和 OSv2 物化数据集与输入数据源架构的关系有所不同。

* 在 OSv1 中，输入数据源的架构会被复制，并用作回写数据集的架构。
* OSv2 改变了这一行为，以提高 Foundry 本体的清晰度。由于用户从本体物化数据，因此物化数据集所使用的架构会从本体定义中复制，而不再依赖后端数据源配置。具体而言，每个属性的 [API Name](/docs/foundry/object-link-types/property-metadata/#metadata-reference)] 元数据将用作物化数据集的架构。如果希望在[从 OSv1 迁移到 OSv2](/docs/foundry/object-backend/osv1-osv2-migration/)]时继续使用输入数据源的架构（例如，为现有回写数据集保证向后兼容性），请联系您的 Palantir 代表。

:::callout{theme="warning"}
物化数据集中以 `__` 为前缀的列（例如 `__is_deleted`、`__patch_offset`）是 Foundry 用于去重的元数据列，不包含任何有关对象类型状态的信息。未来版本可能会重命名或移除这些列，且不会事先通知，因此不应在生产工作流中使用这些列。
:::

### 受限视图物化选项

OSv1（Phonograph）不允许针对使用受限视图作为输入数据源并采用细粒度权限控制的对象类型物化[受限视图](/docs/foundry/security/restricted-views/)。用户只能物化回写数据集，且这些数据集必须包含受限视图输入数据源的底层数据集中的所有行。随后，用户需要负责根据其访问限制，正确保护对回写数据集的访问。

在 OSv2 中，对于使用受限视图作为输入数据源并采用[细粒度权限控制](/docs/foundry/object-permissioning/configuring-rv-access-controls/#use-restricted-views-to-back-object-types)的对象类型，用户可以将常规数据集或受限视图配置为物化资源，如下所示。


如果对象类型具有[多个输入数据源](/docs/foundry/object-permissioning/multi-datasource-objects/)，用户可以通过选择希望从中物化数据的输入数据源来配置其物化数据集。如果某个输入数据源未被选中，则从该输入数据源映射的对象类型属性不会反映在物化数据集中。如果部分输入数据源是受限视图，用户有两种选择：

* 用户可以选择其中一个受限视图资源，将其物化为[受限视图](/docs/foundry/security/restricted-views/#restricted-views)。配置示例如下所示。 <br><br>
   <br><br>
* 用户可以选择多个输入数据源，但此时只能将本体数据物化为 [Foundry 数据集](/docs/foundry/data-integration/datasets/)。之所以存在此限制，是因为不同受限视图输入数据源可能采用[不同的策略配置](/docs/foundry/security/restricted-views/#restricted-view-policies)，并且受限视图目前不支持设置列级策略。配置示例如下所示。


### 从受限视图物化数据集

如上所述，OSv1 和 OSv2 均允许将使用受限视图作为输入数据源的对象类型物化为常规数据集。这是平台中唯一可以将受限视图转换为数据集的地方，因为[受限视图不能用作转换输入](/docs/foundry/security/restricted-views/)。物化数据集不会继承受限视图的策略，因此创建和可视化物化数据集需要较高权限。

为便于说明，我们将使用以下术语：

* **对象类型：** 当前讨论的对象类型。
* **受限视图：** 为该对象类型提供数据支撑的受限视图。
* **底层数据集：** 受限视图的底层数据集。

下图展示了底层数据集、受限视图和对象类型之间的关系。


基于上述定义，下面将说明用户创建新的物化数据集并查看其事务所需满足的要求。这是两个相互独立的步骤。

要创建新的物化数据集，用户需要具备从底层数据集向新数据集执行恒等转换的权限。从安全角度来看，这意味着用户需要同时满足底层数据集和受限视图上的自主访问控制与强制访问控制要求。

如果满足这些条件，用户将可以选择创建新的物化数据集，如下方示例所示。


如果不满足这些条件，用户将无法选择此选项。在以下示例中，用户不具备必要的自主控制权限，因此无法创建物化数据集。


要查看物化数据集的事务，用户必须能够查看底层数据集的事务。换言之，用户还必须满足底层数据集事务的强制控制要求。

下图对此进行了说明，其中展示了底层数据集、受限视图、对象类型和物化数据集。在受限视图中被剥离的底层数据集标记会传播到物化数据集。这意味着，用户必须满足该标记要求，才能查看事务。


对于 OSv2 对象类型，如果对象类型包含类型为[强制控制](/docs/foundry/object-link-types/mandatory-control-properties/)的属性，物化数据集还要求用户满足 `Allowed markings`、`Allowed organizations` 和 `Max classification` 上的所有强制控制要求。如上所述，溯源信息会从底层数据集继承；对于包含强制控制类型属性的对象类型，在对象类型中定义的强制控制要求也会强制执行。

下图展示了一个仅含一个标记的底层数据集、一个包含来自底层数据集的两个标记的物化数据集，以及一个在对象类型中配置的标记。


底层数据集包含以下标记：


在对象类型配置中，可以为一个强制控制类型的属性配置另一个标记，如下所示。


由于此配置，物化数据集将同时继承底层数据集和对象类型的溯源信息；该对象类型包含一个强制控制类型的属性。


### 从受限视图限制中物化数据集

如果 OSv2 中的受限视图包含以下任一策略，则无法配置物化数据集：

1. 如果受限视图包含一项引用用户强制控件且应用于字符串属性的条件。相反，您必须将本体中的字符串属性转换为 [强制控件属性](/docs/foundry/object-link-types/mandatory-control-properties/)，从而确保您最多可以配置一组 [基于分类的访问控制](/docs/foundry/security/classification-based-access-controls/) 或 [强制标记](/docs/foundry/security/markings/)。
2. 如果受限视图具有授权组 ID 条件。
3. 如果受限视图数据源包含直接引用 [组织](/docs/foundry/security/orgs-and-spaces/#organizations) 或标记作为静态值的条件。相反，您必须确保组织和标记的细粒度条件引用强制控件属性，而不是字符串属性或静态值。

### 分支化

物化可以与 Global Branches 配合使用，但存在以下限制：

* 无法在分支上创建物化。
* 无法在分支上编辑物化。

对与物化关联的对象类型所做的更改将在分支中建立索引。来自该分支的任何更新都将写入物化数据集或受限视图。删除对象类型或将其从分支中移除，也会在物化数据集中删除该分支。由于受限视图存在限制，物化受限视图的分支不会被删除。目前正在开发针对这一限制的解决方案。

## 故障排查

### `Catalog:TransactionDataDeleted` 读取物化数据集时出现错误

如果读取 OSv2 物化数据集时失败，并出现一个引用了物化数据集之外数据集的 `Catalog:TransactionDataDeleted` 错误，则可能是保留策略删除了物化仍在读取的内部数据。这是一项已知限制，可能会影响数据长时间未发生变化的对象类型。待该对象类型的 [Funnel 数据管道](/docs/foundry/object-indexing/funnel-batch-pipelines/#live-pipelines) 随其数据发生变更而再次运行后，读取即可恢复成功。

为防止此错误再次发生，请联系 Palantir Support，并提供对象类型 RID 和完整的错误消息。Palantir Support 可以为该对象类型启用增量空操作事务。启用此配置会增加该对象类型的 [本体索引计算用量](/docs/foundry/ontologies/compute-usage/)。
