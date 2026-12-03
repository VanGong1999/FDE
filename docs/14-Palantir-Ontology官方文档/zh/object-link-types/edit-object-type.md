<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/edit-object-type/
  原文标题: Documentation | Object types > Edit object types
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 编辑对象类型

:::callout{theme="warning" title="对象类型编辑可能会破坏用户应用程序"}
编辑对象类型及其属性可能会产生**破坏应用程序并扰乱用户工作流的后果**。在继续进行任何对象类型或属性编辑**之前**，请阅读下方关于[潜在破坏性变更](#potential-breaking-changes)的章节。
:::

## 潜在破坏性变更

**回写**是将用户对本体对象的编辑持久化到 Foundry 持久型数据集的过程。该数据集称为回写数据集。在 Object Storage v1 (Phonograph) 中，您必须为对象类型配置回写数据集；如果使用带连接表的多对多链接类型，也必须为其配置回写数据集。必须先完成此配置，对象类型或链接类型才能接收用户编辑。详细了解回写数据集与 Object Storage v2 中[物化数据集](/docs/foundry/object-edits/materializations/#comparison-of-writeback-datasets-and-materialized-datasets)的比较。

### 无回写的对象类型

需要 Object Storage v1 (Phonograph) 取消注册并重新注册对象类型底层数据源的变更，会在该类型的对象重新索引期间使其在用户应用程序中**不可用**；这些变更包括以下几种。

以下变更在保存时会取消注册并重新注册（或删除）对象类型的底层数据源：

* 更改对象类型的底层数据源。
* 更改对象类型的主键。
* 删除对象类型。

尝试保存其中任何变更时，系统都会警告您其对用户应用程序的潜在影响。


例如，如果在 Workshop（低代码应用构建器）应用中使用某个对象类型，那么在重新索引完成之前，该 Workshop 应用将无法正常工作。您可以在该对象类型的**数据源**页面的 **Phonograph** 窗格中跟踪重新索引的进度。


[详细了解 Object Storage v1 (Phonograph)。](/docs/foundry/object-databases/object-storage-v1/)

### 启用回写的对象类型

如果对象类型启用了回写，在编辑该对象类型时应格外谨慎。对该对象类型所做编辑的历史记录存储在 Object Storage v1 (Phonograph) 中。每次构建回写数据集时，都会重新应用编辑历史，以在回写数据集中得到已编辑对象的最终状态。当对象类型的底层数据源从 Object Storage v1 (Phonograph) 中取消注册时，Object Storage v1 (Phonograph) 中的编辑历史也会被删除，此后构建回写数据集将会失败。

除[上一节](#object-type-without-writeback)中列出的需要取消注册的变更外，对于启用了回写的对象类型，如果对某个对象类型中**曾经**接受过编辑的**任何**属性进行架构更改，即使该属性当前不接受编辑，也必须取消注册。架构更改包括对属性 ID 和基础类型的更改。

以下变更***不需要***取消注册，因此也不存在丢失编辑历史的风险：

* 更改已接受过编辑的属性的显示名称、标题键、渲染提示、类型类别和可见性，***不需要***取消注册该对象类型。
* 删除字段或对从未接受过编辑的字段进行架构更改，***不需要***取消注册该对象类型，因此也不会清除或撤销其他正在接受编辑的字段上的编辑。

:::callout{theme="warning" title="在撤销更改或手动重新注册数据源之前，重新索引将失败"}
当发生其中任一模式更改时，Object Storage v1 (Phonograph) **不会**自动注销对象类型的底层数据源。相反，重新索引将失败；只有撤销已保存的模式更改，或在对象类型的 **数据源** 页面中的 **Phonograph** 窗格内手动注销并重新注册该对象类型的底层数据源后，重新索引才会成功。
:::

属性编辑器中的属性窗格会突出显示字段是否曾被编辑过。


此外，如果尝试保存任何可能抹除编辑历史记录的更改，系统会警告你对编辑记录可能造成的影响。


现在，你已经了解了编辑现有对象类型和属性时的注意事项，可以放心进行更改。

## 编辑现有对象类型

* [导航到现有对象类型](#navigate-to-an-existing-object-type)
* [删除对象类型](#delete-an-object-type)
* [添加或移除底层数据源](#add-or-remove-a-backing-datasource)
* [更改底层数据源](#change-a-backing-datasource)
* [编辑对象类型的元数据](#edit-an-object-types-metadata)

### 导航到现有对象类型

如需更改当前处理的对象类型，只需从主页侧边栏进入对象类型页面，再从列表中选择另一个对象类型。你也可以随时在应用程序顶部的搜索栏中搜索新的对象类型。[详细了解导航。](/docs/foundry/ontology-manager/navigation/)

### 删除对象类型

在对象类型视图侧边栏的右上角选择 （三个点）图标（见下图），然后从下拉菜单中选择 **删除** 选项，即可删除对象类型。随后会弹出对话框，确认是否要暂存该对象类型及其所有关联的链接类型以供删除。

* 删除对象类型只有在保存更改后才会生效，并且会导致引用该对象类型的任何视图或应用程序失效。
* 状态为 `active` 的对象类型无法删除。[详细了解状态。](/docs/foundry/object-link-types/metadata-statuses/)


### 添加或移除底层数据源

请按照以下说明，为[创建时未设置底层数据源的对象类型](/docs/foundry/object-link-types/create-object-type/#create-an-object-type-without-a-backing-datasource)添加底层数据源：

1. 在对象类型的 **属性** 页面顶部选择 **编辑属性映射**，进入属性编辑器。
2. 在 **数据源** 窗格中选择 **添加底层数据源**，然后选择一个可用的数据源。
3. 将数据源列映射到现有的对象类型属性。
4. 审阅对象类型的[安全配置](/docs/foundry/object-permissioning/managing-object-security/)，然后保存更改。

要移除底层数据源，请进入同一属性编辑器，并从 **数据源** 窗格中移除该数据源。配置所需的[对象安全策略](/docs/foundry/object-permissioning/object-security-policies/)，然后保存更改。

仅当对象类型保存在项目中时，才可以移除支撑数据源。这样可以确保对象类型使用[基于项目的权限模型](/docs/foundry/object-permissioning/ontology-permissions/)，而不是继承自支撑数据源的权限。映射到已移除数据源列的每个属性都会变成[仅编辑属性](/docs/foundry/object-link-types/edit-only-properties/)]，因此其值通过[操作](/docs/foundry/action-types/overview/)]填充，而不是从数据源列中获取。

### 更改支撑数据源

你可以按照以下步骤更改支撑数据源：

1. 在对象类型的**属性**页面顶部选择**编辑属性映射**，进入属性编辑器。
2. 在**数据源**窗格顶部选择  **替换**按钮。这样可以浏览并选择 Foundry 中可用的数据源。

:::callout{theme="warning" title="仅当模式匹配时，属性才会自动重新映射"}
更改对象类型的支撑数据源将移除旧数据源中的列与对象类型属性之间的所有连接。仅当你要更改为与旧数据源具有**相同模式**的新数据源时，系统才会为你自动重新映射属性。否则，你需要将对象类型的属性重新映射到新数据源。
:::


### 编辑对象类型的元数据


1. **图标：**选择默认图标，以自定义用户应用程序中显示该类型对象时对象类型的图标和颜色。
2. **显示名称和描述：**选择现有显示名称或描述，进入编辑状态以修改文本。
3. **状态：**选择现有状态，打开可用状态的下拉列表。你可以从 `deprecated`、`experimental` 和 `active` 状态中选择。
   * 详细了解[状态](/docs/foundry/object-link-types/metadata-statuses/)。
4. **可见性：**选择现有可见性，打开可用可见性的下拉列表。`prominent` 对象类型会使应用程序首先向用户显示该对象类型。`hidden` 对象类型不会出现在用户应用程序中。
5. **API 名称：**选择现有 API 名称，进入编辑状态以更改其值。
   * 你无法更改状态为 `active` 的对象类型的 API 名称。
     * 详细了解[状态](/docs/foundry/object-link-types/metadata-statuses/)。
     * 详细了解[有效的 API 名称](/docs/foundry/object-link-types/create-object-type/#api-name)。

:::callout{theme="warning"}
创建对象类型的初始流程完成后，无法再编辑其对象 ID。
:::

## 故障排除

#### 错误：`Phonograph2:FoundryColumnNameNotFound`

如果收到错误 `Phonograph2:FoundryColumnNameNotFound`，说明你尝试保存的对象类型所对应的数据源中有一列已被移除，并且某个属性尚未映射。需要为该属性建立映射或将其删除。

#### 错误：`Phonograph2:InvalidColumnRemoval`

如果收到错误 `Phonograph2:InvalidColumnRemoval`，说明某个已接收过编辑的属性所对应的列已被移除。你需要将该列重新添加到数据源中，或者注销并重新注册该对象类型。

有关更多信息，请参阅上文关于[潜在破坏性更改](#potential-breaking-changes)]的章节。

#### 错误：`Phonograph2:InvalidColumnFieldSchemaChange`

如果收到错误 `Phonograph2:InvalidColumnFieldSchemaChange`，说明某个已接收过编辑的属性的 ID 或键已更改。你需要撤销该更改，或者注销并重新注册该对象类型。

请参阅上文关于[潜在破坏性变更](#potential-breaking-changes)]的章节，了解更多信息。

#### 错误：`OntologyMetadata:IncompatibleFoundryFieldSchemaForPropertyType`

如果收到错误 `OntologyMetadata:IncompatibleFoundryFieldSchemaForPropertyType`，说明你正在保存一个属性，其基础类型与作为底层支持的列类型不兼容。例如，列 X 的类型可能已更改为“字符串”，但它映射到基础类型为“整数”的属性 X。

#### 错误：`Phonograph2:SchemaMismatch`

如果收到错误 `Phonograph2:SchemaMismatch`，你可能有意为对象所依赖的模式（schema）做了更改，但尚未在 Ontology Manager 中更新该对象的属性类型。请在本体中编辑该属性的数据类型，使其接受新类型。发布更改并重建数据集，然后启动对象的重新索引。

#### 错误：`FieldTypeIncompatibleWithOntologyPropertyType`

如果收到错误 `FieldTypeIncompatibleWithOntologyPropertyType`，或收到消息“在 Phonograph 中更新对象类型失败”，说明作为对象底层支持的数据集中的数据类型与本体所期望的数据类型之间存在不匹配。你必须确保任何模式更新都同时反映在数据集和本体中。

如果你确实有意更改了本体或数据集，请与该对象及其底层数据源的负责人沟通，以了解近期的变更情况。
