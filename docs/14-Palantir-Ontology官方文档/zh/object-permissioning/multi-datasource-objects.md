<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-permissioning/multi-datasource-objects/
  原文标题: Documentation | Object permissioning > Multi-datasource object types (MDOs)
  所属栏目: object-permissioning
  抓取时间: 2026-12-02
-->
# 多数据源对象类型（MDO）

多数据源对象类型（MDO）由本体（Ontology）中的多个数据源提供支持，并且仅适用于 Object Storage v2。目前，只有 [Foundry 数据集](/docs/foundry/data-integration/datasets/)或[受限视图](/docs/foundry/security/restricted-views/)可用于 MDO。不支持流式数据源。

## 多数据源对象类型（MDO）的类型

MDO 分为两个不同的类别：

* **列式 MDO：** 一种类似连接的 MDO 场景，可将对象类型中不同的属性子集从不同数据源整合到一起。列式 MDO 可用于需要在列级别实施访问控制的场景。
* **行式 MDO：** 一种类似联合的 MDO 场景，可从具有相同模式（schema）的多个数据源整合完整对象（即包含全部属性的对象）。行式 MDO 可用于需要在行级别实施访问控制的场景。在 Foundry 中，[受限视图](/docs/foundry/object-permissioning/configuring-rv-access-controls/)可用于支持可能需要行式 MDO 的场景。行式 MDO 本身不可用。

:::callout{theme="warning"}
Foundry 仅支持列式 MDO，不支持行式 MDO。大多数行式 MDO 使用场景都可以通过[受限视图](/docs/foundry/object-permissioning/configuring-rv-access-controls/)实现。如果您有无法通过受限视图启用的行式 MDO 使用场景，请联系您的 Palantir 代表寻求协助。
:::

## 配置多数据源对象类型

使用 Object Storage v2 在本体管理器中[创建对象类型](/docs/foundry/object-link-types/create-object-type/#create-a-new-object-type-manually)后，从左侧边栏进入该对象类型的 **数据源**元数据部分。然后，选择 **添加新的后备数据源**以选择数据集。


**映射主键**辅助工具将显示，并提示您选择一列，其值与对象类型的主键匹配。选择某一列后，多个后备数据集将显示在 **后备数据源**部分下。


从左侧边栏进入 **属性**元数据部分，为新添加的数据集添加新字段。

## 常见问题

### 已索引到 Object Storage v1（Phonograph）的对象类型可以使用多数据源对象类型吗？

不可以。MDO 仅支持在 Object Storage v2 中使用，不适用于 Object Storage v1（Phonograph）。

### 列式 MDO 和行式 MDO 均受支持吗？

目前仅提供列式 MDO。如果您有无法通过受限视图启用的行式 MDO 使用场景，请联系您的 Palantir 代表寻求协助。

### MDO 支持用户编辑和物化吗？

支持。MDO 支持[用户编辑](/docs/foundry/object-edits/overview/)和[物化](/docs/foundry/object-edits/materializations/)。

### 如果用户无法查看给定对象类型的某些输入数据源，会发生什么？用户的使用体验如何？

如果用户缺少某些输入数据源的 `Viewer`权限，则向该用户显示对象时，从这些数据源映射的属性将显示为 `null`。但是，用户仍然能够查看该对象类型的模式（例如查看属性名称），因为对象类型的访问权限与输入数据源的访问权限是分别控制的。

[进一步了解对象类型的权限。](/docs/foundry/object-permissioning/ontology-permissions/)

### 支持属性多重性吗？

属性多重性是指在列式 MDO 场景中，多个输入数据源为对象类型提供相互重叠的列/属性。目前尚不支持属性多重性。这意味着，对象类型的特定属性必须来自一个——且仅一个——输入数据源（主键属性除外；主键属性必须存在于每个输入数据源中，才能连接所有数据源）。

### 如果受限视图数据源采用相同的策略，是否可以将与受限视图策略对应的属性映射到多个受限视图数据源？

不支持；每个受限视图数据源都应在对象类型上设置单独的属性策略。其中一些属性可以在[本体管理器](/docs/foundry/ontology-manager/overview/#property-editor-view)中标记为隐藏，以免前端应用过于杂乱。

### MDO 与通过外键关系链接两个不同的对象类型有什么区别？用户应如何在这些选项之间做出选择？

MDO 旨在提供一种易于使用的方式，将同一配置配置为单个对象类型，以构建组织的数字孪生。如果用户正是通过这种方式理解和操作数据，也可以使用多个对象类型及其之间的链接。不过，对多个对象类型之间的链接进行查询和遍历，其成本高于按同一对象类型上的属性进行筛选。

### 如果某个对象的两个列式数据源具有不同的主键集合，会显示哪些对象？

如果某个对象的两个列式数据源具有不同的主键集合，其行为将类似于部分用户无权访问某些输入数据源的情况。在这种情况下，数据源中不存在的主键将具有从该特定输入数据源映射而来的属性，并显示为 `null`。

### 对象类型的数据源数量是否有限制？

对象类型最多可关联 70 个数据源。只有同步到对象存储的数据源会计入此限制，因此媒体集或时间序列同步不计入其中。

### 是否可以将 MDO 与流式对象类型结合使用？

不可以，流式对象类型不支持 MDO。这是 Object Storage v2 的一项已知限制。
