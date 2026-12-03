<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/property-reducers/
  原文标题: Documentation | Properties > Property reducers
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 属性归约器 \[Beta]

:::callout{theme="neutral" title="Beta"}
属性归约器仍处于[测试版](/docs/foundry/platform-overview/development-life-cycle/)开发阶段，您的租户（Palantir 实例）可能尚无法使用。功能可能会在开发过程中发生变化。
:::

**属性归约器**可用于将[数组属性](/docs/foundry/object-link-types/properties-overview/#supported-property-types)转换为数组中的单个值，以供显示和接口实现使用。归约*不会*更改底层属性类型或已存储的属性数据；而是在读取属性值时，让用户能够访问数组中的归约值。

例如，对包含多个检查日期的数组应用归约器，可以在表格或应用中查看该属性时仅显示最新日期，同时确保完整数组仍可用于查询和其他操作。Workshop](/docs/foundry/workshop/overview/) 等支持归约器的应用还允许用户通过悬停或展开视图查看完整数组。

归约器适用于包含数值、时间、字符串和布尔值等基础类型的数组属性。您可以基于使用受支持基础类型的任意结构体字段对[结构体](/docs/foundry/object-link-types/structs-overview/)数组进行归约。请查看[下表](#supported-and-unsupported-base-types)]，进一步了解属性归约器支持的基础类型。

## 何时使用属性归约器

在以下情况下使用属性归约器：

* 您的历史数据或时间数据以数组形式存储，例如检查日期、状态更新或测量读数。
* 您希望在表格或应用中显示最新/最早、最高/最低或第一个/最后一个数组值，同时保留属性的完整历史记录。
* 数组属性需要使用非数组类型才能充分实现[接口属性](/docs/foundry/interfaces/implement-interface/)。

## 支持和不支持的基础类型

归约器适用于基于底层基础类型的数组属性。以下表格对支持和不支持归约器的数组子类型进行了分类。

### 支持的基础类型

属性归约器可用于包含以下子类型的数组：

| 类别 | 基础类型 | 归约器选项 |
|----------|-----------|----------------|
| **数值** | `Byte`, `Short`, `Integer`, `Long`, `Float`, `Double`, `Decimal` | 最高值、最低值 |
| **时间** | `Date`, `Timestamp` | 最近（最新）、最早（最久远） |
| **字符串** | `String` | 第一个、最后一个（按字典序） |
| **布尔值** | `Boolean` | 真值优先、假值优先 |
| **结构体** | 按任意受支持的结构体字段[如下所述](#support-for-struct-arrays)] | 取决于结构体字段的基础类型 |

### 不支持的基础类型

属性归约器*不*适用于包含以下子类型的数组：

* `Attachment`
* `Cipher Text`
* `Geohash`
* `Geoshape`
* `Geotemporal Series Reference`
* `Marking`
* `Media Reference`
* `Time Dependent`
* `Vector`

### 对结构体数组的支持

归约器基于结构体中的特定**字段**而非结构体本身，对结构体数组执行归约。您只能按使用上述[受支持基础类型](#supported-base-types)的结构体字段进行归约。您还可以使用不同的结构体字段配置多个归约器，以处理平局场景。

## 配置属性归约器

1. 导航至 **Ontology Manager**。
2. 在左侧面板的 **Resources** 下选择 **Object types**，搜索并选择您的对象类型。
3. 从对象类型的 **Properties** 选项卡中，选择要配置的数组属性。
4. 在右侧打开的属性编辑器面板中，选择 **Interaction** 选项卡。
5. 滚动至 **Reduce array** 部分。


6. 选择 **Add array reducer**。
7. 根据属性的基础类型，选择所需的[归约器选项](#supported-base-types)]。


8. **保存**更改。

## 为结构体数组配置属性归约器

结构体数组为归约器提供最大的灵活性。您可以基于结构体中使用[受支持的基础类型](#supported-base-types)]的任何字段进行归约，也可以配置多个归约器来处理平局场景。

### 示例：客户评价历史

考虑一个 `Product` 对象类型，其中包含一个 `customerReviews` 结构体数组属性，该属性包含以下字段：

* `rating`（`Integer`）：一到五星评分。
* `reviewDate`（`Date`）：客户发布评价的日期。
* `reviewerName`（`String`）：评价者的姓名。
* `verifiedPurchase`（`Boolean`）：表示购买是否已验证。

`Product` 对象的 `customerReviews` 属性的示例数据类似如下：

| `rating` | `reviewDate` | `reviewerName` | `verifiedPurchase` |
|--------|-----------|--------------|-----------------|
| 5 | 2024-11-20 | Alice Chen | true |
| 3 | 2024-11-15 | Bob Smith | false |
| 4 | 2024-11-22 | Carol Lee | true |

### 配置单个归约器

开始之前，请查看[属性归约器配置说明](#configure-a-property-reducer)]和[受支持的基础类型](#supported-base-types)]表。您可以在结构体字段上配置单个归约器。Foundry 使用该归约器将结构体数组归约为单个结构体，并根据配置了归约器的字段对值进行排序，以供显示。

* **单个归约器：**呈现最新的 `reviewDate`。
* **结果：**显示 `2024-11-22` 中 Carol Lee 的四星评价所对应的结构体。

用户仍可查询并访问完整的评价历史。

### 配置多个归约器

您可以配置多个归约器来处理平局场景：

* **主归约器：**对结构体进行排序，并显示 `reviewDate` 最新的结构体。
* **备用归约器：**呈现评分最高的 `rating`。
* **使用场景：**如果两条评价在同一天发布，则呈现评分较高的评价。

只有在主归约器产生多个项目时，备用归约器才*仅*生效。始终会先评估主归约器，只有在主条件上出现平局的项目才会进一步由备用归约器进行归约。对于配置的其他归约器，也会重复采用这一归约行为。


## 归约器在应用程序中的显示方式

支持归约器的应用程序会在表格或列表等紧凑视图中显示归约后的值，同时通过展开视图或悬停机制提供对完整数组的访问。这样，用户可以快速浏览数据，而无需查看冗长的数组表示形式；在需要时，仍可检查完整的数组。

例如，应用程序可能只在表格单元格中显示 `2024-11-22`（最近日期），但当用户将鼠标悬停在单元格上或展开该单元格时，会显示完整的日期数组。

## 在接口中使用属性归约器

使用属性归约器可确保数组属性能够实现非数组接口属性。这样，含有数组数据的对象类型就可以映射到需要单一值的[接口属性](/docs/foundry/interfaces/implement-interface/)]。

### 示例：通过接口实现呈现最近的设备维护日期

**接口：** `Asset`

* 属性：`lastMaintenanceDate`（`Date`）

**对象类型：** `Equipment`

* 属性：`maintenanceHistory`（`Date`数组）
  * 值：`[2024-01-15, 2024-03-22, 2024-11-01]`
* **归约器：**最新的 `maintenanceHistory` 日期。
* **实现方式：**`Date`数组属性通过配置的归约器实现单个 `Date`。用户通过接口查看该属性时将看到 `2024-11-01`。

`Equipment`对象类型可以实现 `Asset`接口，因为归约器允许将其 `maintenanceHistory`数组属性表示为单个 `Date`值。用户通过 `Asset`接口查看 `Equipment`对象时，只会看到最近一次维护日期。


:::callout{theme="warning"}
如果在对象类型上使用归约后的数组值来满足接口属性，而该属性是[接口操作](/docs/foundry/action-types/actions-on-interfaces/)的参数，那么对该类型的对象调用此操作时将返回错误。不过，对于未通过归约后的数组值实现该接口的对象，仍然可以使用此接口操作。
:::

## 将属性归约器与结构体主字段结合使用

将属性归约器与[结构体主字段](/docs/foundry/object-link-types/struct-main-fields/)结合使用后，可以启用属性展示，并扩展这些属性能够实现的接口数量和类型。

请考虑下面的 `Event`对象类型，其中包含一个由结构体数组组成的 `Locations`属性：

**对象类型：**`Event`

* 属性：`locations`（`Struct`数组）
  * 结构体字段：`streetName`（`String`）、`dateCollected`（`Date`）、`numberOfGuests`（`Integer`）。
* **已配置主字段：**`streetName`
* **已配置归约器：**按 `dateCollected`选取最近一项。

将 `streetName`字段配置为主字段，并将最近的 `dateCollected`配置为属性归约器后，可以启用多种接口实现选项：

| 配置 | 可实现 |
|---------------|---------------|
| 两项功能均未配置 | 仅 `Struct Array` |
| 仅配置主字段 | `Struct Array`、`String Array` |
| 仅配置归约器 | `Struct Array`、`Struct` |
| **两项均已配置** | `Struct Array`、`String Array`、`Struct`、`String` |

例如，在同时配置结构体主字段和属性归约器的情况下，可以使用 `locations`属性来满足接口中的*单个*字符串属性，例如下图所示的假设性 `Event`接口中的 `Event street name`。


配置结构体主字段和属性归约器后，该转换将：

* 应用已配置的属性归约器，根据其日期获取最近的位置。
* 提取已配置的主字段，并以其值作为字符串返回。

这意味着单个属性可以实现要求使用以下任一类型的接口：`Struct Array`、`String Array`、`Struct`或 `String`。

## 限制和注意事项

* **无法直接查询归约值：** 不能根据归约值进行过滤或查询。查询作用于完整数组，而非归约后的表示形式。
* **归约值或 struct 主字段实现不支持接口操作：** 当在通过属性归约器或 [struct 主字段](/docs/foundry/object-link-types/struct-main-fields/) 实现的属性上调用[接口操作](/docs/foundry/action-types/actions-on-interfaces/)时，将返回错误。这是因为归约值和 struct 主字段值无法转换回底层对象属性。例如，从数组中选择单个元素的归约器没有相应的逆操作来重建完整数组；提取部分字段的 struct 主字段也无法填充其余字段。不针对这些属性的接口操作，或针对未实现归约器或 struct 主字段的对象的接口操作，均可按预期正常工作。

## 常见问题

### 配置后可以更改或移除归约器吗？

可以，您随时可以在 Ontology Manager 中修改或移除归约器。更改无需重新索引，并会立即生效。

### 如果多个项目的归约条件并列，会发生什么？

对于 struct 数组，可以配置回退归约器来处理并列情况。仅当项目在主归约器上出现并列时，才会计算回退归约器。对于原始类型数组或未配置回退归约器的 struct，将以确定性但无序的方式返回其中一个并列值。

### 可以对仅编辑属性使用归约器吗？

可以，您可以为[仅编辑属性](/docs/foundry/object-link-types/edit-only-properties/)配置归约器。归约器配置与该属性是否具有底层列无关。

### 归约器在所有应用中都能使用吗？

各应用正在逐步支持归约属性。如果您为某个属性配置了归约器，但使用的应用尚不支持归约器，则不应影响任何现有功能；该属性只会继续以数组形式显示。只有支持归约器的应用才能显示归约值。
