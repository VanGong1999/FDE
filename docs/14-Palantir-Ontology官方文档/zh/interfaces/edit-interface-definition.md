<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/interfaces/edit-interface-definition/
  原文标题: Documentation | Interfaces > Edit an interface definition
  所属栏目: interfaces
  抓取时间: 2026-12-02
-->
# 编辑接口定义

:::callout{theme="warning" title="破坏性变更"}
由于接口会公开 API 名称，因此，对接口定义所做的任何更改都有可能导致下游应用中断，并且必然会破坏现有的对象实现。将新的必需属性、链接类型约束或操作类型约束添加到接口时，所有使用该接口的对象类型的实现都**必须**在对本体的同一次更新中完成。我们还建议同时更新接口定义及其使用方。 <br> <br>
如果下游应用无法与接口更改同时更新，也可以选择创建接口的新版本（作为[扩展](/docs/foundry/interfaces/extend-interface/)或独立接口），并尽快迁移到新的接口定义。
:::

## 添加新属性

在接口配置的**属性**选项卡中，选择**新建属性**。这将打开接口属性配置侧面板。


可用于编辑属性元数据的选项分为四个不同的选项卡，各选项卡提供以下配置：

1. **显示名称和描述：**选择现有显示名称或描述即可编辑文本。
2. **API 名称：**选择现有 API 名称即可更改其值。
3. **属性基础类型：**从下拉菜单中选择属性的基础类型。属性类型会限制可对该属性的值执行的操作。
   * 例如，基础类型为 `timestamp` 的属性可以在对象浏览器的时间轴小组件中显示。
4. **主键约束：**指定属性是否应为主键，或不能作为主键。

:::callout{theme="warning"}
如果更改了接口属性类型，则还必须更新所有实现此接口的对象类型。
:::

5. **类型类：**应用类型类作为附加元数据，以便应用程序能够解释这些元数据。
   * 查看[类型类文档](/docs/foundry/object-link-types/metadata-typeclasses/)，了解可用的类型类列表。
6. **渲染提示：**从检查列表中选择渲染提示，以改善属性值在 Object Storage v1 (Phonograph) 中的呈现和索引方式。
   * 查看[渲染提示文档](/docs/foundry/object-link-types/metadata-render-hints/)，了解可用渲染提示的说明。
7. **可见性：**选择现有可见性设置后，会打开可用可见性选项的下拉菜单。`prominent` 属性将促使应用向用户优先显示该属性。`hidden` 属性不会出现在用户应用中。

## 添加共享属性

在接口配置的**属性**选项卡中，选择**添加共享属性**，然后选择要添加到接口的共享属性。

## 添加链接类型约束

在**链接类型约束**选项卡中，选择**创建新的链接类型约束**，然后添加必要的[约束元数据](/docs/foundry/interfaces/create-interface/#create-interface-link-types-optional)。

## 添加操作类型约束

在**操作类型约束**选项卡中，选择**创建新的操作类型约束**，然后添加必要的[约束元数据](/docs/foundry/interfaces/interface-action-type-constraints/#action-type-constraints)和[参数约束](/docs/foundry/interfaces/interface-action-type-constraints/#parameter-constraints)。

## 移除属性

在**属性**选项卡中，点击要从此接口移除的属性旁的 **...**。也可以打开接口属性侧面板，然后点击右上角的垃圾桶图标。


## 删除或编辑链接类型约束

在**链接类型约束**选项卡中，选择要编辑或从界面中移除的链接类型约束旁边的 **...**。


如果要编辑约束，可以像[首次创建链接类型约束](/docs/foundry/interfaces/create-interface/#create-interface-link-types-optional)时那样更新元数据。

## 删除或编辑操作类型约束

在**操作类型约束**选项卡中，选择要编辑或从界面中移除的操作类型约束旁边的 **...**。

如果要编辑约束，可以像[首次创建操作类型约束](/docs/foundry/interfaces/interface-action-type-constraints/#action-type-constraints)时那样更新元数据和参数配置。
