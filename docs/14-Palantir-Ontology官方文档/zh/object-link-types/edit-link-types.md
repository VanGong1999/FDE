<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/edit-link-types/
  原文标题: Documentation | Link types > Edit link types
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 编辑链接类型

:::callout{theme="warning"}
编辑链接类型可能会带来**破坏应用程序的后果**，从而中断用户工作流。在进行任何链接类型编辑**之前**，请务必阅读下方关于[潜在破坏性变更](#potential-breaking-changes)的内容。
:::

## 潜在破坏性变更

### 不启用回写的链接类型

如果某项更改需要 Object Storage v1 (Phonograph) 取消注册并重新注册链接类型的底层数据源，则该类型的链接在重新索引期间将在用户应用程序中**不可用**；此类更改如下所述。

保存以下更改时，将取消注册并重新注册（或删除）链接类型的底层数据源：

* 更改多对多链接类型的底层数据源。
* 更改链接类型的基数。
* 更改链接类型的外键。
* 删除链接类型。

尝试保存其中任何一项更改时，系统都会警告您其对用户应用程序的潜在影响。


例如，如果某个链接类型用于 Workshop（低代码应用构建器）应用程序中的 search around，该 Workshop 应用程序在重新索引完成前将无法正常运行。您可以在该链接类型的 **Datasources** 页面的 **Phonograph** 窗格中跟踪重新索引进度。


[进一步了解 Object Storage v1 (Phonograph)。](/docs/foundry/object-databases/object-storage-v1/)

### 启用回写的链接类型

如果链接类型启用了回写，在编辑该链接类型时应格外谨慎。对链接类型所做的编辑历史存储在 Object Storage v1 (Phonograph) 中。每次构建回写数据集时，都会重新应用编辑历史，以获取回写数据集中已编辑链接的最终状态。当从 Object Storage v1 (Phonograph) 中取消注册链接类型的底层数据源时，Object Storage v1 (Phonograph) 中的编辑历史会被删除，未来对回写数据集的构建也将失败。

除[上一节](#link-type-without-writeback)中列出的需要取消注册的情况外，对于启用了回写且**曾经**接收过编辑的链接类型，只要其底层数据源的**任意**列发生架构更改，也必须取消注册，即使该链接类型当前未接收编辑。架构更改包括对列的名称和基础类型进行更改。

:::callout{theme="warning" title="架构更改不会触发自动取消注册"}
Object Storage v1 (Phonograph) 不会因其中某项架构更改而自动取消注册链接类型的底层数据源。相反，重新索引将失败；只有撤销已保存的架构更改，或在链接类型的 Datasources 页面的 Phonograph 窗格中手动取消注册并重新注册该链接类型的底层数据源，重新索引才会成功。
:::

尝试保存任何可能抹除编辑历史的更改时，系统都会警告您其对编辑的潜在影响。


现在，您已经了解编辑现有链接类型时需要考虑的事项，可以放心进行更改。

## 编辑现有链接类型

* [导航至现有链接类型](#navigate-to-an-existing-link-type)
* [删除链接类型](#delete-a-link-type)
* [更改底层数据源](#change-a-backing-datasource)
* [编辑链接类型的元数据](#edit-a-link-types-metadata)

### 导航至现有链接类型

您可以随时更改当前正在处理的链接类型：从主页侧边栏选择链接类型页面，然后从列表中选择其他链接类型。您也可以随时在应用程序页眉的搜索栏中搜索新的链接类型。有关更多信息，请参阅[导航](/docs/foundry/ontology-manager/navigation/)。

### 删除链接类型

您可以选中链接类型视图侧边栏右上角的 （三个点）图标，然后从下拉菜单中选择**删除**，以删除对象类型。随后会弹出一个对话框，要求您确认是否要将该链接类型暂存以供删除。

* 只有在保存更改后，链接类型的删除才会生效，并且会导致任何引用该对象类型的视图或应用程序无法使用。
* 状态为 `active` 的链接类型无法删除。有关更多信息，请参阅[状态](/docs/foundry/object-link-types/metadata-statuses/)。


### 更改底层数据源

您可以更改底层数据源：

1. 前往链接类型视图的**数据源**页面。
2. 选择现有数据源旁的  **选择**图标。这样便可以浏览并选择 Foundry 中可用的数据源。

:::callout{theme="warning" title="仅当模式匹配时，键才会自动重新映射"}
更改链接类型的底层数据源会移除旧数据源中的列与定义链接类型的键之间的所有关联。**仅当**您选择的新数据源与旧数据源具有**相同模式**时，系统才会自动为您重新映射键。否则，您需要将键重新映射到新数据源。
:::


### 编辑链接类型的元数据


1. **状态：** 在链接类型面板顶部选择当前状态，以打开可用状态的下拉列表。从 `deprecated`、`experimental` 和 `active` 状态中选择。
   * 有关更多信息，请参阅[状态](/docs/foundry/object-link-types/metadata-statuses/)。
2. **键：** 从下拉列表中选择，以更改外键，或更改多对多链接类型中的列映射。
   * 对于具有多对多基数的链接类型，底层数据源中的列必须映射到对象类型的主键。如果对象类型主键属性的类型与链接类型底层数据源中与其映射的列类型不一致，将出现错误，导致您无法保存。
   * 对于具有其他基数的链接类型，应用程序要求对象类型之一的键必须映射到该对象类型的主键，以确保基数的“一”端唯一。
3. **API 名称：** 选中现有 API 名称字段，即可修改其值。
   * 无法更改状态为 `active` 的链接类型的 API 名称。
     * 有关更多信息，请参阅[状态](/docs/foundry/object-link-types/metadata-statuses/)。
     * 有关更多信息，请参阅[有效的 API 名称](/docs/foundry/object-link-types/create-object-type/#configure-api-names)。
4. **可见性：** 从链接可见性列表中选择可见性。`prominent` 链接类型会提示应用程序优先向用户显示该链接类型。`hidden` 链接类型不会出现在用户应用程序中。
5. **类型类：** 应用类型类，将其作为可由应用程序解释的附加元数据。
   * 有关更多信息，请参阅[可用类型类列表](/docs/foundry/object-link-types/metadata-typeclasses/)。
