<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-permissioning/object-security-policies/
  原文标题: Documentation | Object permissioning > Object security policies
  所属栏目: object-permissioning
  抓取时间: 2026-12-02
-->
# 对象和属性安全策略

通过在对象类型上配置安全策略，可以独立于后端数据源的权限，为对象实例配置查看权限。此类策略用于实现*行级安全*。

可以使用额外的*属性安全策略*保护特定属性的可见性。属性安全策略与对象安全策略类似，但仅应用于选定的属性，用于实现*列级安全*。

默认情况下，对象安全策略适用于所有属性。当属性安全策略包含某个属性时，用户必须同时通过对象安全策略和属性安全策略，才能查看该属性的值。对象安全策略与属性安全策略结合使用，可实现*单元格级安全*。如果用户未通过对象安全策略，则无法查看该对象实例。如果用户通过了对象安全策略，但未通过属性安全策略，则其看到的属性值将为*null*。

:::callout{theme="warning" title="仅在读取时执行"}
对象和属性安全策略会过滤用户能够读取的内容。用户绝不能读取其无权查看的对象实例或属性值。这些控制措施不涵盖下游输出或导出。若要在数据流向下游传输的过程中持续保护数据，请将这些控制措施与[标记](/docs/foundry/security/markings/)或[基于分类的访问控制](/docs/foundry/security/classification-based-access-controls/)结合使用。有关完整模型，请参阅[访问控制传播](/docs/foundry/security/access-control-propagation/)。
:::

## 配置对象和属性安全策略

对对象实例及其属性的访问权限由以下条件决定：

* 对对象类型具有 `Viewer` 访问权限。
* 通过细粒度策略检查（如果已配置）。
* 通过所有[标记](/docs/foundry/security/markings/)、[组织](/docs/foundry/security/orgs-and-spaces/#organizations)或[分类](/docs/foundry/security/classification-based-access-controls/)检查。

配置对象安全策略或属性安全策略后，用户无需拥有对象类型后端数据源的 `Viewer` 权限，即可查看对象实例。

:::callout{theme="warning"}
如果你的租户使用旧版[数据源派生权限模型](/docs/foundry/object-permissioning/ontology-permissions-legacy/#datasource-derived-permissions)，用户仍需拥有后端数据源上的 `Viewer` 权限，才能查看对象类型及其实例。即使已配置对象安全策略，此要求仍然适用。由于数据源派生权限会削弱对象安全策略带来的解耦优势，因此建议在配置对象安全策略之前[迁移到基于项目的权限](/docs/foundry/object-permissioning/ontology-permissions/)。
:::

下载权限与上述查看权限分开评估。当使用安全策略保护对象类型时，对象类型的位置决定平台是在对象类型上还是在其后端数据源上检查下载权限，详见[下载对象数据的权限](#permissions-to-download-object-data)。

考虑这样一个示例：某个 `Passenger` 对象类型具有 `User ID`、`Flight Number`、`Seat Assignment`、`Name`、`Address` 和 `Phone Number` 等属性。有些乘客是 VIP，其信息只能由拥有 `VIP` 标记访问权限的用户查看。此外，某些属性（例如 `Name`、`Address` 和 `Phone Number`）应仅对拥有 `PII` 标记且获授权查看个人身份信息的用户可见。由于底层数据集包含敏感数据，因此应使用 `PII` 和 `VIP` 对其进行标记。但是，没有敏感标记的用户仍应能够访问乘客的航班详细信息。

可以使用以下步骤，通过对象安全策略保护 `Passenger` 对象类型。

2. 在 **安全策略** 部分下选择 **创建**，以使用对象安全策略覆盖数据源策略。<br><br>
    <br><br>
3. 创建用于编辑对象实例查看权限的对象安全策略。您可以选择添加细粒度策略，并编辑组织和标记。<br><br>
    <br><br>
4. 在 **标记** 配置中，停止继承 `PII` 和 `VIP` 标记，以便没有这些标记的用户仍可查看对象实例。<br><br>
    <br><br>
5. 添加 **细粒度策略**，以限制对 VIP 的访问。`VIP` 标记被添加为[必需控制属性](/docs/foundry/object-link-types/mandatory-control-properties/)。每一行在必需控制属性中包含一组标记，用户必须满足这些标记才能访问该对象实例。<br><br>
    <br><br>

:::callout{theme="danger"}
避免将 `NOT` 条件与组、标记或组织成员身份结合使用。在这些情况下使用 `NOT` 条件属于配置错误。该平台支持作用域令牌，这类令牌仅携带用户权限的一个子集。这些令牌可能缺少 `NOT` 条件所检查的属性，从而导致条件通过，并授予超出预期范围的更多访问权限。
:::

6. 这将创建对象安全策略。现在，我们需要使用 `PII` 标记保护 `PII` 属性。为此，我们可以添加属性安全策略。<br><br>
    <br><br>
7. 选择需要保护的属性，并为策略命名。然后，在 **管理标记** 设置中添加 `PII` 标记。属性安全策略的配置设置与对象安全策略完全相同。<br><br>
    <br><br>
   对于属性安全策略，选择 **管理标记** 并添加 `PII` 标记。<br><br>
    <br><br>
8. 这将创建属性安全策略。策略中包含的属性现在同时受到对象安全策略和新属性安全策略的保护。未包含在任何属性安全策略中的属性仍会受到对象安全策略的保护。<br><br>
    <br><br>
    <br><br>

### 编辑安全策略的权限

要创建或编辑对象安全策略或属性安全策略，您必须是该对象类型的 **所有者**。如果您的租户（Palantir 实例）使用[基于项目的权限](/docs/foundry/object-permissioning/ontology-permissions/)，则必须拥有包含该对象类型的项目上的 `Owner` 角色。

如果您的租户（Palantir 实例）使用旧版的[数据源派生权限模型](/docs/foundry/object-permissioning/ontology-permissions-legacy/#datasource-derived-permissions)，则必须拥有本体上的 `Owner`。在对象类型上配置安全策略后，添加或移除属性也需要本体上的 `Owner`。这会使许多常见工作流受到严格限制，也是我们建议在配置对象安全策略之前[迁移到基于项目的权限](/docs/foundry/object-permissioning/ontology-permissions/)]的另一个原因。

### 下载对象数据的权限

当对象类型受到对象安全策略或属性安全策略保护时，对象类型所在的位置决定平台检查下载权限的范围：

* **保存在[项目](/docs/foundry/object-permissioning/ontology-permissions/)中的对象类型：** 平台检查对象类型上的下载权限。
* **使用[本体角色](/docs/foundry/object-permissioning/ontology-permissions-legacy/#ontology-roles)或[数据源派生权限](/docs/foundry/object-permissioning/ontology-permissions-legacy/#datasource-derived-permissions)的对象类型：** 平台检查底层数据源上的下载权限。

### 属性安全策略限制

配置一个或多个属性安全策略时，适用以下限制：

* 必须已配置对象安全策略。
* 主键属性不能属于任何属性安全策略。
* 非主键属性最多只能属于一个属性安全策略。

## 配置对对象类型的访问权限

可以在[本体元数据权限](/docs/foundry/object-permissioning/ontology-permissions/)中配置对对象类型的访问权限。用户需要能够[查看对象类型定义和实例](/docs/foundry/object-permissioning/ontology-permissions/#viewing-object-types-and-objects)]。

## 配置细粒度策略

[详细了解如何配置用于行级安全性的细粒度策略](/docs/foundry/platform-security-management/manage-granular-policies/)。

细粒度策略的比较权重总和上限为 10,000。

### 属性安全策略的细粒度策略限制

10,000 的比较权重上限单独适用于对象安全策略。它也适用于对象安全策略与单个属性安全策略的每种组合。对于每个属性安全策略，请将其细粒度策略的[比较权重](/docs/foundry/platform-security-management/manage-granular-policies/#policy-limitations)与对象安全策略的细粒度策略权重相加。此组合权重不得超过 10,000。

例如，在 `Passenger` 对象类型中，保留用于控制 VIP 乘客访问权限的对象安全策略，并配置两个属性安全策略：`Flight details` 和 `Contact details`。在此示例中，航班详情现在也仅授权航空公司的员工访问。保留 `PII` 上的 `Contact details` 标记，以保护 `Name`、`Address` 和 `Phone Number`。假设还为每个属性安全策略配置了细粒度条件，其比较权重如下：

| 安全策略 | 属性 | 细粒度策略权重 | 按 10,000 上限核对的权重 |
| --- | --- | --- | --- |
| 对象安全策略 | `User ID`（主键）；也适用于所有其他属性 | 3,000 | 3,000 |
| `Flight details` 属性安全策略 | `Flight Number`、`Seat Assignment` | 5,000 | 3,000 + 5,000 = 8,000 |
| `Contact details` 属性安全策略 | `Name`、`Address`、`Phone Number` | 6,000 | 3,000 + 6,000 = 9,000 |

每个属性安全策略仅与对象安全策略组合，因此 `Flight details` 的组合权重为 8,000，`Contact details` 的组合权重为 9,000。`Flight details` 策略的权重不计入 `Contact details` 策略的组合权重，反之亦然。

对象安全策略仍适用于每个属性，包括属性安全策略所涵盖的属性。您无需在每个属性安全策略中重复其细粒度条件。

## 配置强制控制

默认情况下，对象安全策略将继承其数据源的所有强制控制。其中包括[标记](/docs/foundry/security/markings/)、[组织](/docs/foundry/security/orgs-and-spaces/#organizations) 和 [分类](/docs/foundry/security/classification-based-access-controls/)。

随后，可以进一步自定义对象安全策略，以添加新的强制控制，并移除已不再需要的继承强制控制。

## 配合对象安全策略使用物化

对象安全策略还决定在对象类型中查看[物化](/docs/foundry/object-edits/materializations/)数据所需的权限。

目前，具有对象安全策略的对象类型只能物化为 Foundry 数据集。权限最严格的规则将应用于物化数据。这包括以下内容：

* 后端数据源中的所有标记。
* 应用在对象安全策略或属性安全策略上的其他标记。
* 所有对象安全策略和属性安全策略的细粒度策略中使用的强制控制属性所包含的标记。

:::callout{theme="warning"}
对物化数据集的访问事务受物化数据集构建时生成的安全策略保护。当用户在对象安全策略或属性安全策略中添加或移除标记时，该标记只会反映在标记存在期间提交的事务中。事务会在物化数据集[安排构建](/docs/foundry/object-edits/materializations/#build-schedules-in-writeback-and-materialized-datasets)时提交，具体时间由用户配置。
在对象安全策略或属性安全策略中添加标记后，请务必执行以下操作：

* 如果需要让标记立即传播到物化数据集，请构建该物化数据集。
* 使用该标记标记物化数据集或其支撑数据集，以保护物化数据集上的所有历史事务。
:::

## 测试对象安全策略

在配置对象安全策略时，你可以基于尚未保存的对象安全策略，测试特定用户查看已索引对象类型属性的能力。你还可以编辑细粒度策略中引用的属性值，以测试假设的对象实例，并判断策略是否配置正确。在**安全策略**部分选择**测试策略**，以打开**测试安全策略**模态框。


在**测试安全策略**模态框中，使用**配置测试**面板选择一个**用户**，以便测试该用户对指定**对象**的可见性访问权限。**结果**部分将根据当前的安全策略配置，指示该用户可以查看对象上的哪些属性。


### 当前对象安全策略测试的限制

* 你无法测试[派生属性](/docs/foundry/ontology/derived-properties/)的可见性，因为这还取决于用户对派生属性来源对象的可见性。
* 如果你既不是安全策略中引用的某个组织的成员，也不是该组织的管理员，那么测试时将不会考虑访组成员身份和次级组织。Foundry 会通过显示警告提示框来表明这一点，并列出你没有权限的组织。

## 从受限视图迁移到对象安全策略

对于大多数基于本体构建的用例，建议优先使用对象安全策略，而非[受限视图](/docs/foundry/security/restricted-views/)。对象安全策略提供统一的单元格级安全、近乎即时的策略更新，以及对流式处理和分支的支持。[进一步了解对象和属性安全策略的优势。](/docs/foundry/object-permissioning/managing-object-security/#benefits-of-object-and-property-security-policies)

如果你此前设置了由受限视图支撑的对象类型，并希望迁移到对象安全策略，可以使用下述迁移工具。[进一步了解对象和属性策略与数据源策略之间的区别。](/docs/foundry/object-permissioning/managing-object-security/#object-and-property-policies-vs-data-source-policies)

你可以使用**安全**选项卡中的迁移工具，将对象类型的数据源从受限视图迁移到受限视图的支撑数据集，并由对象安全策略提供保护。该工具会将安全策略配置为与受限视图上定义的策略保持一致。


### 限制

迁移工具不支持以下受限视图配置：

* 包含多个数据源（MDO）的对象类型。
* 包含多个物化视图的对象类型，或仅包含单个受限视图物化视图的对象类型。
* 使用不受支持的比较运算符的[细粒度策略](/docs/foundry/platform-security-management/manage-granular-policies/)]受限视图，包括大于、大于等于、小于和小于等于。
* 细粒度策略引用数值常量值（例如整数、长整型或双精度浮点型）的受限视图。
* 细粒度策略将授权组 ID、组织标记 ID 或静态标记 ID 作为用户属性引用的受限视图。请考虑使用[强制控制属性](/docs/foundry/object-link-types/mandatory-control-properties/)]来实现等效的安全控制。

### 保留自主安全控制

若要保留对数据的项目查看约束（即受限视图所在项目继承的安全配置），可以使用迁移工具将对象类型移动到受限视图所在的同一项目中。
