<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-permissioning/configuring-rv-access-controls/
  原文标题: Documentation | Object permissioning > Configuring restricted-view-backed object types
  所属栏目: object-permissioning
  抓取时间: 2026-12-02
-->
# 配置基于受限视图的对象类型

[受限视图（RVs）](/docs/foundry/platform-security-management/manage-restricted-views/#use-restricted-views-to-back-object-types)支持对本体数据进行行级访问控制。与仅授予用户访问整个数据集或某种类型的所有对象的权限相比，这种方式能够实现更细粒度的访问控制。

受限视图与数据集类似，但会将访问权限限制在数据集中的*特定行*。受限视图在数据集级别进行配置，本体对象将继承受限视图策略中定义的细粒度权限。

## 使用受限视图支持对象类型

使用受限视图支持对象类型，可以控制用户能够查看的特定对象。例如，如果用户满足某项策略的要求，并且能够查看受限视图中的特定行，那么该用户将能够查看相应的本体对象。

要查看由数据集支持的对象类型的对象，您还必须能够查看该数据集。

* 要查看由 Object Storage v1（Phonograph）中的受限视图支持的对象类型的对象，您必须能够查看该对象类型本身；但您不一定需要查看受限视图。您只需满足受限视图针对该行的[标记](/docs/foundry/security/restricted-views/#create-marking-backed-restricted-views)及其读取策略即可。
* 在 Object Storage v2（OSv2）中，您必须能够查看受限视图，才能查看由该受限视图支持的对象类型的对象。

限制用户对特定对象的访问时，在本体管理器中，只能选择受限视图作为对象类型的底层数据源。


### 索引的策略限制

对于 OSv2 对象类型，受限视图数据源策略和[对象与属性安全策略](/docs/foundry/object-permissioning/object-security-policies/)]适用以下限制：

* 策略比较操作数必须使用 `String` 或 `Boolean` 原始类型，包括数组元素。
* 不支持顺序比较（小于、小于或等于、大于、大于或等于）。

当策略未引用时间戳、日期和数值对象属性时，可以对这些属性建立索引。

## 本体编辑

:::callout{theme="warning"}
用户编辑可能会影响对本体对象的访问，因为可以编辑对象安全性所引用的属性。在这种情况下，用户可能能够查看底层受限视图中的某一行，却无法查看本体中相应的对象，反之亦然。
:::

例如，假设有一个 `Ticket` 对象类型，其数据如下，其中受限视图上的策略要求您必须是 `Assignee` 列中某个组的成员，才能查看该行。

| 工单 ID | 标题 | 负责人 |
|------------|------------|------------------|
| 101 | 工单一 | palantir-support |

如果应用某项操作，将该对象的 `Assignee` 更改为 `customer-support`，那么 `palantir-support` 中但不是 `customer-support` 成员的成员将失去对本体内该对象的访问权限。不过，他们仍可查看受限视图中的该行，因为该行不受此操作影响。`customer-support` 中但不是 `palantir-support` 成员的成员将获得对本体内该对象的访问权限，但仍然无法查看受限视图中的该行。

## 安全配置

本体管理器中的**数据源**选项卡会显示用于编辑**细粒度策略**的其他配置选项。**细粒度策略**部分允许您配置编辑此类型对象的权限。

:::callout{theme="warning"}
仅针对使用 Object Storage v1 且未选择**仅允许通过操作进行编辑**选项的对象类型，才能配置编辑的细粒度策略。对于其他所有对象类型，编辑权限通过操作类型来控制对象类型的编辑。[详细了解操作权限。](/docs/foundry/action-types/permissions/)
:::

您可以配置这些策略，以适应希望用户仅根据对象的属性（例如对象的某个属性）查看或编辑特定对象的场景。例如，您可能只希望来自 `Europe`（位于 `region` 列）的用户查看和编辑欧洲对象，而受限视图的策略可能有所不同。

有三种策略可以定义谁可以访问对象上的属性：

* **读取：** 此策略定义谁可以查看受限视图上的所有属性。以上述示例为例，这可能是一项将 `region` 列与用户属性（`Europe`）中的内容进行比较的策略，用于确定用户可以查看哪些对象。
* **编辑属性：** 此策略定义谁可以更新已配置为回写、但未用于任何细粒度权限策略定义中的属性。以上述示例为例，此策略将控制谁可以编辑 `name` 属性，但不会控制谁可以编辑 `region` 属性，因为 `region` 属性已用于该策略。
* **编辑策略属性：** 此策略定义谁可以更新已配置为回写、且用于任何细粒度权限策略定义中的属性。以上述示例为例，此策略将控制谁可以编辑 `region` 属性。


:::callout{theme="danger"}
如果在对象类型已注册到 Object Storage v1（Phonograph）后更改了视图策略，则必须通过 **Ontology Manager** 中该对象类型的 **Datasources** 选项卡里 Phonograph 部分的 **Update** 按钮更新注册信息。如果未更新注册信息，可能会根据之前注册的策略提供受限视图的最新数据。在 Object Storage v2 中，默认支持自动传播策略。
:::
