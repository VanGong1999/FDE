<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/edit-properties/
  原文标题: Documentation | Properties > Edit object type properties
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 编辑对象类型属性

### 删除属性

在属性编辑器中，在属性窗格内，将鼠标悬停在要删除的属性上，然后选择**删除属性**。

* 删除属性仅在保存更改后才会生效，并且会导致引用该属性的视图或应用中断。
* 状态为 `active` 的属性**无法**删除。
  * 详细了解[状态](/docs/foundry/object-link-types/metadata-statuses/)。

### 更改属性所基于的列

在属性编辑器中，在属性窗格内，将鼠标悬停在要取消映射的属性上，然后选择**取消链接属性**。要将该属性链接到新列，请将鼠标悬停在该属性上，然后选择**映射到列**。


### 编辑属性类型的元数据

选择属性类型即可编辑其元数据，如下图所示。


可用于编辑属性元数据的选项分为四个不同的选项卡，通过这些选项卡可以访问以下配置：

1. **显示名称和说明：**选中现有显示名称或说明即可编辑文本。
2. **状态：**选中现有状态，打开可用状态下拉列表。可从 `deprecated`、`experimental` 和 `active` 状态中选择。
   * 详细了解[状态](/docs/foundry/object-link-types/metadata-statuses/)。
3. **API 名称：**选中现有 API 名称即可更改其值。
   * 状态为 `active` 的属性**无法**更改 API 名称。
     * 详细了解[状态](/docs/foundry/object-link-types/metadata-statuses/)。
     * 详细了解[有效的 API 名称](/docs/foundry/object-link-types/create-object-type/#api-name)。
4. **键：**指定属性是否为对象类型的标题键或主键。
   * 如果对象类型的状态为 `active`，则**无法**更改其主键。
     * 详细了解[键](/docs/foundry/object-link-types/create-object-type/#configure-the-primary-key-and-title-key)和[状态](/docs/foundry/object-link-types/metadata-statuses/)。
5. **值格式化：**对属性的值应用特殊格式化器，使其在应用中更易于阅读。
   * 详细了解[值格式化器](/docs/foundry/object-link-types/value-formatting/)。
6. **条件格式化：**对属性应用规则，以决定该属性在应用中的呈现方式。
   * 详细了解[条件格式](/docs/foundry/object-link-types/conditional-formatting/)。
7. **属性基础类型：**从下拉列表中选择属性的基础类型。属性类型会限制可对该属性值执行的操作集合。
   * 例如，基础类型为 `timestamp` 的属性可以在对象浏览器的时间线小组件中显示。
   * 如果属性的类型与其底层列的类型不兼容，您将收到错误。

:::callout{theme="warning"}
如果对对象属性类型进行更改，还必须更新与该对象上的属性进行交互的操作所期望的类型。为此，请在本体管理器中打开该操作并编辑预期类型。
:::

8. **类型类：** 将类型类作为可由应用程序解释的附加元数据应用。
   * 请参阅 [类型类文档](/docs/foundry/object-link-types/metadata-typeclasses/)，了解可用的类型类列表。
9. **渲染提示：** 从提供的清单中选择要应用到属性的渲染提示，以改进属性值的呈现方式及其在 Object Storage v1 (Phonograph) 中的索引方式。
   * 请参阅 [渲染提示文档](/docs/foundry/object-link-types/metadata-render-hints/)，了解可用渲染提示的说明。
10. **可见性：** 选择当前可见性，即可打开可用可见性选项的下拉列表。`prominent` 属性会使应用程序优先向用户显示该属性。`hidden` 属性不会出现在用户应用程序中。

更改属性元数据后，触发对受影响对象的重新索引，以更新本体。

### 批量编辑多个属性

在属性编辑器中，选择属性时按住 **Cmd/Ctrl** 键，即可选择多个属性。选择多个属性后，以下批量编辑操作即可使用：

* 更改基础类型。
* 添加/移除类型类。
* 更改渲染提示。
* 更改可见性。
* 添加/移除值格式化。


也可以在属性编辑器之外批量编辑上述部分字段，方法是从对象类型视图的侧边栏中选择 **属性** 页面。只需选中要编辑的属性旁的复选框，表格顶部就会出现新的一行，并提供批量编辑选项。
