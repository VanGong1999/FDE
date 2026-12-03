<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-permissioning/ontology-permissions-legacy/
  原文标题: Documentation | Object permissioning > Legacy ontology permissions
  所属栏目: object-permissioning
  抓取时间: 2026-12-02
-->
# 本体权限 \[Legacy\]

:::callout{theme="warning" title="本体资源现通过 Compass 进行权限管理"}
本体资源（对象类型、操作类型、链接类型、共享属性和接口）可以作为[通过 Compass 文件系统管理的常规项目资源](/docs/foundry/object-permissioning/ontology-permissions/)。这取代了原有的本体角色和数据源派生权限模型。更多信息，请[查看有关本体权限的最新文档。](/docs/foundry/object-permissioning/ontology-permissions/)
:::

本体资源是指对象类型、链接类型和操作类型及其元数据（schema）。

在您的租户（Palantir 实例）中，可能会遇到以下两种适用于您的旧版权限模型之一：

1. **[本体角色](#ontology-roles)** 是授权本体资源的默认方法。本体角色支持直接向每个本体资源应用[角色](#ontology-roles)]，与其对应的数据源无关。

* 例如，用户只需拥有对象类型上的 `Ontology Editor` 角色，并且不需要拥有底层数据源的任何权限，即可在本体中编辑对象类型。
* `Ontology Editor` 角色仅允许编辑本体资源及其元数据，不会授予对数据或数据源本身的任何权限。对对象数据（而非元数据）的访问仍由底层数据源上授予的权限控制。

2. **[数据源派生权限](#datasource-derived-permissions)** 是授权本体资源的旧版解决方案。数据源派生权限依赖每个对象类型底层数据源上定义的权限，从而在本体中的对象类型与底层数据源之间建立直接的 1:1 依赖关系。因此，使用数据源派生权限的对象类型必须具有底层数据集。

* 例如，用户必须拥有底层数据源的 `Editor` 访问权限，并且必须是 [`Ontology Administrators` 组](/docs/foundry/platform-security-management/manage-groups/)（本体层级）的成员，才能在本体中编辑对象类型。

## 本体角色

本体角色定义如下：

* `Ontology Owner`：可以编辑本体资源，并完全控制其安全性和共享设置
* `Ontology Editor`：可以编辑本体资源
* `Ontology Viewer`：可以查看本体资源，但不能编辑
* `Ontology Discoverer`：只能查看本体资源的名称和元数据，不包括 schema

除了直接向本体资源授予上述角色外，还可以在[本体管理器](/docs/foundry/ontology-manager/overview/)应用中进入某个本体的 **Ontology Configuration** 选项卡，在本体层级授予这些角色。只有在本体层级授予的 `Ontology owner` 角色会被该本体中的所有资源继承；`Ontology editor` 角色仅与本体层级的权限相关。

作为最佳实践，我们强烈建议定义一个受信任的用户组，由其负责整个本体（也称为本体治理委员会），并为整个本体授予该用户组 `Ontology Owner` 角色。

您可以自定义默认本体角色中包含的操作，也可以配置额外的自定义角色，以满足不同用户组的需求。更多信息，请查看[有关角色的文档](/docs/foundry/security/projects-and-roles/#roles)。

### 使用本体角色创建新资源

在本体中创建资源仅限在本体层级拥有 `Ontology Owner` 或 `Ontology Editor` 角色的用户。新创建的对象类型、链接类型、共享属性和操作类型在配置角色后，默认会将创建该资源的用户显示为该资源上的 `Ontology Owner`，并将所有其他用户显示为 `Ontology Viewer`。资源创建完成后，创建者可以进一步向该资源应用其他角色。

:::callout{theme="warning"}
默认情况下，每位用户都会被授予本体级别的 `Ontology Editor` 角色，并且可以为其工作流创建新的本体资源。要自定义哪些用户组可以添加新的本体资源，`Ontology Owner` 可在 Ontology Manager 中导航至 **Ontology configuration** 选项卡，并调整本体级别的角色授权。
:::

### 基于本体角色的类型特定编辑权限

#### 编辑对象类型及其属性的权限

要对对象类型及其属性进行更改，用户必须拥有该对象类型的 `Ontology Editor` 权限。如果用户希望将数据源/列映射到对象类型属性，则还需要拥有所映射数据源的 `Viewer` 权限。

#### 共享属性的权限

要对[共享属性](/docs/foundry/object-link-types/shared-property-overview/)进行更改，用户必须拥有该共享属性的 `Ontology Editor` 权限。用户必须对其希望添加该共享属性的所有对象类型拥有 `Ontology Editor` 权限。

#### 编辑链接类型的权限

要对链接类型进行更改（创建、删除、更新等），用户必须拥有以下权限：

* 对链接类型两侧引用的对象类型拥有 `Ontology viewer` 权限。
* 对链接类型本身拥有 `Ontology editor` 权限。

如果链接类型使用联接表，并且所做的修改涉及对该联接表的更改，则还需要拥有为该链接类型提供后端支持的联接表数据源的 `Viewer` 权限。

#### 编辑操作类型的权限

要对操作类型进行更改（创建、删除、更新等），用户必须拥有以下权限：

* 直接或通过从[本体级别](#ontology-roles)继承，至少拥有该操作类型的 `Editor` 权限
* 对操作类型在执行期间可能生成编辑的所有对象类型拥有 `Ontology Editor` 权限。

操作类型可能生成编辑的对象类型包括：

* 在创建、修改和删除对象规则中引用的对象类型。
* 与创建和删除链接规则中引用的链接类型相连的对象类型。
* 在由函数支持的操作的函数中被编辑的对象类型。
* [操作日志](/docs/foundry/action-types/action-log/#action-log)对象类型（如果已配置）。

### 只读视图

当用户无权编辑对象类型、链接类型、共享属性或操作类型时，编辑视图将被禁用，并且横幅会向用户说明其拥有和不拥有哪些权限。



## 数据源派生权限

* [查看权限](#view-permissions)
* [类型特定编辑权限](#type-specific-edit-permissions)
  * [编辑对象类型及其属性的权限](#permissions-for-editing-object-types-and-their-properties)]
  * [共享属性的权限](#permissions-for-shared-properties)]
  * [编辑链接类型的权限](#permissions-for-editing-link-types)]
  * [编辑操作类型的权限](#permissions-for-editing-action-types)]
* [只读视图](#read-only-views)]

### 查看权限

拥有作为对象类型或链接类型后端支持的数据源的 `Viewer` 权限，允许用户查看与该特定数据源关联的对象类型或链接类型。

默认情况下，***操作类型对所有有权访问本体的用户可见***。在数据源派生权限模型下，所有用户都能查看所有操作类型的标题、说明和规则。

### 类型特定编辑权限

要对本体管理器进行任何更改，用户必须是 `Ontology Administrators` 用户组的成员。有关[组和平台安全](/docs/foundry/platform-security-management/manage-groups/)的更多信息，请参阅相关文档。

当使用数据源派生权限时，用户可能需要额外的特定类型权限才能成功更改 Foundry 本体。

#### 编辑对象类型及其属性的权限

要对对象类型及其属性进行任何更改，用户必须拥有对支持该对象类型的数据源的 `Editor` 权限。

:::callout{theme="warning"}
如果对象类型使用了[对象安全策略](/docs/foundry/object-permissioning/object-security-policies/)，则还需要应用额外的权限。创建或编辑安全策略需要拥有本体的 `Owner` 权限。配置安全策略后，添加或移除属性需要拥有本体的 `Owner` 权限。由于这会对许多常见工作流施加非常严格的限制，我们建议在配置对象安全策略之前先[迁移到基于项目的权限](/docs/foundry/object-permissioning/ontology-permissions/)。
:::

#### 共享属性的权限

要创建或编辑[共享属性](/docs/foundry/object-link-types/shared-property-overview/)，或将共享属性添加到对象类型，用户必须是 `Ontology Administrators` 组的成员。

#### 编辑链接类型的权限

要对链接类型进行任何更改，用户必须拥有对支持该链接类型的数据源的 `Editor` 权限，以及对支持该链接类型引用的两个对象类型的数据源的 `Viewer` 权限。

#### 编辑操作类型的权限

* 所有有权访问本体的用户都可以查看完整的操作类型（例如可编辑属性、名称或用户权限）。
* 要在本体中对操作类型进行更改（创建、删除、更新等），用户必须是 `Ontology Administrators` 组的成员。
* 要运行该操作，用户必须是所有已编辑对象类型上的 `Viewer`。
* 如果用户创建了用于修改或添加到对象类型的操作，则必须为该对象类型启用 `Edits` 选项。

有关操作类型权限的更多信息，请参阅[文档](/docs/foundry/action-types/permissions/#permissions)。

### 只读视图

当用户无权编辑对象类型、链接类型或操作类型时，编辑视图将被禁用，并通过横幅向用户说明其拥有和不拥有的权限。

### 删除支持的数据集

如果使用数据源派生权限的对象类型，其支持数据集已从回收站中永久删除，则该对象类型被视为孤立对象类型。由于权限派生自已无法访问的支持数据集，因此用户将无法再修改该对象类型，因为所有编辑权限都已丢失。本体会自动删除孤立的对象类型。

:::callout{theme="warning" title="孤立对象类型将在 24 小时后被移除"}
对于数据源派生权限，所有对象类型都必须有支持数据集。为防止不可编辑的本体类型不断累积，使用数据源派生权限但没有支持数据集的对象类型将在 24 小时后被移除。
:::
