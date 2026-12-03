<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-permissioning/ontology-permissions/
  原文标题: Documentation | Object permissioning > Ontology permissions
  所属栏目: object-permissioning
  抓取时间: 2026-12-02
-->
# 本体权限

查看、编辑和管理本体资源的权限通过 [Compass](/docs/foundry/compass/overview/)（Palantir 平台的文件系统）进行管理。本体资源保存在项目中，而所选项目决定了谁可以查看、编辑和管理这些资源。

新创建的本体默认启用此能力。对于现有本体，本体所有者必须手动启用此能力，并且[现有本体资源需要迁移](/docs/foundry/ontology-manager/migrate-to-project-based-permissions/)]。

这种基于项目的权限管理方式取代了原有的权限模型：[本体角色和从数据源派生的权限](/docs/foundry/object-permissioning/ontology-permissions-legacy/)]。它具有多项优势：

* **统一的权限模型：** 本体资源与其他类型的资源使用同一套权限系统，因此您只需在一处学习和管理权限。
* **批量管理：** 在项目或文件夹层级设置权限，即可一次控制对多项资源的访问，无需逐项设置权限。
* **权限可解释性：** **安全**选项卡会显示查看和编辑对象类型所需的权限，以及查看对象实例或运行操作所需的权限。
* **额外的隐私控制：** 通过应用标记或将敏感本体资源放入用户没有角色授权的项目中，可以隐藏这些资源。
* **Compass 整理原语：** 使用投资组合和标签组织本体资源，并通过角色授权或标记向用户隐藏无关资源。

迁移到项目不会改变谁有权访问底层数据源。对于由数据源支持的对象类型，用户仍需同时拥有对象类型和数据源的权限，才能查看对象。

:::callout{theme="warning"}
[没有底层数据源的对象类型](/docs/foundry/object-link-types/create-object-type/#create-an-object-type-without-a-backing-datasource)必须保存在项目中，并使用基于项目的权限。它们还需要[对象安全策略](/docs/foundry/object-permissioning/object-security-policies/)]来决定谁可以查看其对象。
:::

## 基于项目的权限示例

假设有一个名为 `Building` 的对象类型，以文件形式保存在项目 `A` 中。您查看、编辑或管理 `Building` 的能力取决于您在项目 `A` 中的角色。如果您是项目 `A` 中的 `Editor`，则可以编辑 `Building` 对象类型。要查看特定的 `Building` 对象（例如 `Empire State Building`），您需要拥有对象类型上的 `Viewer` 角色，并且需要拥有底层数据源的访问权限，或通过[对象和属性安全策略](/docs/foundry/object-permissioning/managing-object-security/#object-and-property-security-policies)]获得访问权限，具体取决于对象类型的安全配置。


如果您仅拥有该对象类型的查看权限，则只能看到架构和联系方式等信息，而无法查看实际数据。如需了解需要哪些权限，请查看 Compass 项目侧面板。

## 查看对象类型和对象

对象类型与对象的权限管理方式不同。要查看对象类型，您必须拥有该对象类型的查看权限，但无需拥有底层数据源的查看权限。

要查看对象，您必须拥有对象类型的查看权限以及数据访问权限。对底层数据的访问权限由对象类型的安全配置决定：

* **[对象和属性安全策略](/docs/foundry/object-permissioning/managing-object-security/#object-and-property-security-policies)：** 对象可见性由直接在对象类型上配置的策略控制，与后端数据源权限无关。
* **[数据源策略](/docs/foundry/object-permissioning/managing-object-security/#data-source-policies)：** 对象可见性由后端数据源上的权限控制。您必须拥有后端数据源的查看权限，才能查看这些对象。

有关配置对象安全性的更多信息，请参阅[对象安全管理文档](/docs/foundry/object-permissioning/managing-object-security/)]。有关对象类型（模式）与对象（数据）之间区别的更多信息，请参阅[对象权限文档](/docs/foundry/object-permissioning/overview/)。

对于项目中由数据源支持的对象类型，必须将后端数据源导入项目，对象才能建立索引。如果后端数据源尚不在项目中，系统会在您创建对象时提示您导入该数据源。

## 链接和操作的编辑权限

您需要根据要编辑的资源拥有相应的编辑权限：

* **对于链接：** 您必须同时拥有链接类型和关联对象类型的编辑权限。
* **对于操作：** 您必须拥有操作类型以及该操作所编辑的所有本体资源类型的编辑权限。

## 使用不同权限模型打包和安装

Marketplace 产品安装时采用其打包时所使用的权限模型。**本体配置**中的**要求将新的本体资源保存在项目中**开关仅影响新本体资源的创建，不会改变 Marketplace 相对于**源环境**（产品打包所在的环境）在**目标环境**（产品安装所在的环境）中的安装方式。

* **使用本体角色打包：** 安装时使用本体角色。
* **使用项目权限管理打包：** 安装时使用项目权限管理。
* **发布后源环境迁移至项目权限管理：** 下次升级时，目标环境的本体资源将迁移至项目权限管理。

## 基于分类的访问控制（CBAC）

当本体资源保存在受[基于分类的访问控制（CBAC）](/docs/foundry/security/classification-based-access-controls/)管理的项目中时，适用以下规则：

* 创建资源时，您必须指定文件分类。
* 文件分类必须等于或低于[项目最高分类](/docs/foundry/security/classification-based-access-controls/#project-maximum-classification)。
* 如果未指定分类，对象类型物化将失败。

### Marketplace 和文件分类

文件分类并非特定于某个本体，而是适用于所有文件。此处明确说明以下规则，是因为它们会影响项目权限管理与[基于分类的访问控制](/docs/foundry/security/classification-based-access-controls/)之间的交互。Marketplace 不会在产品内部携带文件分类。

* **发布时：** Marketplace 不跟踪文件分类。如果 Marketplace 存储区的分类低于将被移除的任何分类，系统会检查用户是否拥有针对这些密级标记的取消密级权限。
* **安装时：** 每个安装的文件都采用目标项目的分类。如果目标项目的分类低于 Marketplace 存储区的分类，安装用户必须拥有针对这些密级标记的取消密级权限。
* **升级时：** 文件分类不会发生变化。安装时设置的分类可以手动编辑，并且这些手动编辑将在后续升级中保留。


## 先前的权限模型

过去，本体资源的权限设置因本体授权模型而异。下表汇总了当前针对各模型管理资源的方式。有关这些旧版权限系统的详细信息，请参阅[相关文档](/docs/foundry/object-permissioning/ontology-permissions-legacy/)]。

| 旧版本体权限模型 | 说明                                                                                                                                                                                       |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **本体角色**           | - 在本体管理器中，使用特定于本体的角色（本体 `viewer`、本体 `editor` 和本体 `owner`）为本体资源设置权限。这些资源不属于项目。             |
| **数据源派生**       | - 本体资源的权限派生自对象的后端数据源。例如，当且仅当您是后端数据源的编辑者时，您才拥有对象类型上的 `editor` 权限。 |
