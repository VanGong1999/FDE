<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/struct-main-fields/
  原文标题: Documentation | Structs > Designate struct main fields
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 结构体主字段 \[Beta]

:::callout{theme="neutral" title="Beta"}
结构体主字段仍处于[测试版](/docs/foundry/platform-overview/development-life-cycle/)]开发阶段，可能尚无法在您的租户中使用。相关功能可能会在活跃开发期间发生变化。
:::

**结构体主字段**可用于指定[结构体的](/docs/foundry/object-link-types/structs-overview/)]核心值和补充元数据。例如，一个 `Address` 结构体可以包含捕获 `streetName` 和 `postalCode` 的字段作为其主要值，而 `collectionDate` 和 `collectorName` 等其他字段则表示用于说明 `Address` 如何获取的元数据。

许多结构体属性都遵循这种模式：一个或多个字段包含您最关注且希望在应用中展示的主要数据，而其他字段则提供上下文、跟踪信息或审计详情。

您可以将任意[支持的结构体字段类型](/docs/foundry/object-link-types/structs-overview/#struct-configuration)]指定为主字段。

## 何时使用结构体主字段

在以下情况下使用结构体主字段：

* 您的结构体除表示补充元数据的字段外，还包含核心值字段。
* 您希望获得更简洁的表格展示效果，同时仍可访问元数据。
* 您需要仅使用结构体中的单个字段或字段子集来[实现接口](/docs/foundry/interfaces/implement-interface/)]。

## 配置结构体主字段

1. 导航至 **Ontology Manager**。
2. 在左侧面板的 **Resources** 下选择 **Object types**，搜索并选择您的对象类型。
3. 从对象类型的 **Properties** 标签页中，选择要配置的结构体属性。
4. 在右侧属性编辑器面板的 **General** 标签页中，从 **Struct fields** 部分选择要指定的字段。


5. 选择 **Confirm** 前，在 **编辑 {propertyName} 结构体字段**弹出窗口中开启 **Struct main field**。您可以指定多个主字段，并通过点击并拖动字段面板来重新排序，以便清晰展示。


6. **保存**更改。已配置的主字段会在 **Struct fields** 列表中显示 **Struct main field** 标签。


## 结构体主字段在应用中的显示方式

支持结构体主字段的应用仅在紧凑视图中显示主字段，例如 [Workshop](/docs/foundry/workshop/overview/)]中的 [Object Table](/docs/foundry/workshop-widgets/object-table/) 和 [Object List](/docs/foundry/workshop-widgets/object-list/) 组件，同时允许通过展开视图或悬停来访问完整的结构体。这样，您可以快速浏览最重要的数据，而无需查看每个结构体字段；需要时，仍可检查完整的结构体。

应用可以通过以下多种方式支持结构体主字段：

* **仅主字段：**在表格或摘要卡片等紧凑视图中仅显示主字段。
* **主字段与悬停交互：**默认显示主字段，并在悬停时显示元数据字段。
* **完整结构体：**在需要完整信息的详细视图或表单中显示所有字段。

## 在接口中使用结构体字段

您可以将任意结构体字段映射到接口属性。在实现接口时，您可以从结构体属性中选择特定字段，以满足接口契约和属性要求。

例如，如果某个接口要求一个名为 `cityName` 的 `String` 属性，你可以使用结构体属性的 `city` 字段来满足该要求。接口选择器会显示所有可用的结构体字段及其类型，使你可以选择合适的字段。


将结构体字段映射到接口属性后，实现中会显示所使用的结构体属性及具体字段。


选择器中，**Struct main field** 标签会标识主字段，便于快速识别。不过，无论字段是否被指定为主字段，你都可以从结构体中选择任意字段。

## 将主字段与属性归约器结合使用

将结构体主字段与[属性归约器](/docs/foundry/object-link-types/property-reducers/)结合使用，可以为结构体数组属性的表示和接口实现提供更大的灵活性。单个结构体数组属性可以实现要求 `Struct Array`（主字段的数组类型）或 `Struct`（主字段的基础类型）的接口。

有关详细示例和实现选项，请参阅[属性归约器文档](/docs/foundry/object-link-types/property-reducers/#combine-property-reducers-with-struct-main-fields)。

## 限制和注意事项

* **查询行为：** 查询会作用于所有结构体字段，而不仅是主字段。你可以根据结构体中的任意字段进行搜索和过滤。

## 常见问题

### 我可以稍后更改哪些字段被设为主字段吗？

可以，你可以随时在 Ontology Manager 中重新配置主字段。这可能导致某些接口实现失效，届时你需要更新这些实现。

### 主字段会影响 Foundry 存储数据的方式吗？

不会，主字段只影响 Foundry 显示数据和实现接口的方式。底层结构体完整保留所有字段及其全部信息，因此所有字段仍可查询和访问。

### 我可以将主字段与结构体数组一起使用吗？

可以。主字段同时适用于*单个*结构体属性和结构体数组属性。与[归约器](/docs/foundry/object-link-types/property-reducers/)结合使用时，你可以在 Foundry 表示该属性时获得最大的灵活性，无论该属性在各个应用中如何呈现。

### 使用结构体字段实现接口时，是否需要配置主字段？

不需要。无论字段是否被指定为主字段，你都可以将任意结构体字段映射到接口属性。主字段仅用于在接口选择器中提供视觉标识，并影响应用程序在紧凑视图中显示结构体的方式。
