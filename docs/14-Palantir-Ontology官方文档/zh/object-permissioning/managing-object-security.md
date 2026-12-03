<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-permissioning/managing-object-security/
  原文标题: Documentation | Object permissioning > Managing object security
  所属栏目: object-permissioning
  抓取时间: 2026-12-02
-->
# 管理对象安全

可以使用[对象和属性策略](#object-and-property-security-policies)或[数据源策略](#data-source-policies)来保护本体数据。这两种方式都支持*单元格级安全*，即行级安全与列级安全的组合。

以航空管理平台中的 `Passenger` 对象类型为例，该类型具有 `User ID`、`Flight Number`、`Seat Assignment`、`Name`、`Address` 和 `Phone Number` 等属性。

* **行级安全：** 某些用户是 VIP，其对应的对象实例（对应于底层数据集中的行）只有在用户具有 `VIP` 标记时才能查看。
* **列级安全：** 属性 `Name`、`Address` 和 `Phone number` 包含用户数据，只有具有 `PII` 标记的用户才能访问。

您可以使用侧边栏中的 **检查访问权限** 面板，检查某人对 Workshop 或 Slate 应用的访问权限，包括对依赖对象类型、其数据源以及细粒度访问控制的访问权限。有关更多信息，请参阅[检查访问权限面板文档](/docs/foundry/security/checking-permissions/)。

:::callout{theme="danger"}
某些属性值指向存储在本体之外其他资源中的数据。本节所述的访问控制机制仅控制属性值的可见性，而不控制这些其他资源的可见性。例如，媒体引用属性可以指向存储在媒体集中的媒体项。如果媒体集与对象类型具有不同的权限，则用户可能无法访问媒体引用属性，但仍可以直接从媒体集中获取媒体项。因此，在本体中使用这些其他资源时，务必确保为其配置适当的权限。
:::

## 对象和属性安全策略

对象和属性安全策略允许您设置对象实例及其属性的查看权限，以实现单元格级权限。这些策略可以直接在对象类型的 Ontology Manager 视图中管理，并且独立于底层数据源上的权限。

对象实例的可见性由其对象安全策略决定，而属性值的可见性由其属性安全策略决定。对象和属性安全策略可以应用强制访问控制、基于分类的访问控制以及细粒度访问控制。它们结合起来，可在本体中实现单元格级安全。

:::callout{theme="warning" title="仅在读取时强制执行"}
对象或属性安全策略中的细粒度行控制和列控制用于过滤用户可以读取的内容。这些控制不会扩展到下游输出或导出。然而，同一策略中的强制控制和基于分类的控制仍会应用于派生数据。若要在行和列数据流向下游的过程中持续保护其安全，请将这些控制与[标记](/docs/foundry/security/markings/)或[基于分类的访问控制](/docs/foundry/security/classification-based-access-controls/)结合使用。有关完整模型，请参阅[访问控制传播](/docs/foundry/security/access-control-propagation/)。
:::

[详细了解如何设置对象和属性安全策略。](/docs/foundry/object-permissioning/object-security-policies/)

## 数据源策略

对象类型的数据权限由应用于该对象类型输入数据源的权限隐式控制。

:::callout{theme="warning"}
[没有底层数据源的对象类型](/docs/foundry/object-link-types/create-object-type/#create-an-object-type-without-a-backing-datasource)无法使用数据源策略。创建对象类型时，必须配置对象安全策略。
:::

### 对象和属性策略与数据源策略的对比

在大多数情况下，建议使用对象和属性安全策略来管理对象安全。它们直接在对象类型上提供统一的单元格级安全机制（行、列和单元格级权限）。与数据源策略相比，这种方式更易于配置和维护。

#### 对象和属性安全策略的优势

对象和属性安全策略可解决使用数据源策略时产生的多项挑战：

* **统一的单元格级安全：** 单项功能即可提供行级权限（对象安全策略）、列级权限（属性安全策略）和单元格级权限，无需组合使用受限视图（RVs）和多数据源对象类型（MDOs）。
* **简化配置：** 可在本体管理器中直接管理对象类型上的安全策略，而无需依赖底层数据源。这降低了复杂性及维护负担。
* **近乎即时更新策略：** 对对象和属性安全策略所做的更改几乎会立即生效。对于 RVs，策略变更后必须重新构建数据管道，读取操作才会遵循新策略。Multipass 中的更改（例如组成员身份或其他用户属性）仍会在短时间内缓存。
* **支持流式处理：** 对象安全策略可应用于由流作为后端的对象类型，从而为流式数据提供行级和列级权限。
* **兼容分支化：** 对象安全策略与[全局分支](/docs/foundry/global-branching/overview/)集成，可支持需要在合并前于分支上测试安全配置的开发工作流。

#### 何时使用数据源策略

依赖 RVs 和 MDOs 的数据源策略适用于以下情况：

1. **本体之外的细粒度访问控制：** 如果底层数据集会在本体之外使用，并且需要对这些场景实施细粒度访问控制，RVs 仍是合适的解决方案。例如，可以使用 RVs 限制具有不同访问级别用户在 [Code Workspaces](/docs/foundry/code-workspaces/overview/) 中对底层数据集的读取操作。对象和属性安全策略的作用范围仅限于本体，无法控制非本体场景中对原始数据集的访问。
2. **具有特定要求的 MDOs：** 如果对象类型因采用不同的解析策略或为各数据源设置不同的构建计划等原因而需要使用 MDOs，则可能必须使用数据源策略。[详细了解此配置](/docs/foundry/object-edits/how-edits-applied/#configuration)。

### 对象输入数据源

数据集和流是对象类型最常用的输入数据源[资源](/docs/foundry/object-link-types/object-types-overview/)。这些数据源的数据权限按以下方式确定：

* **[数据集](/docs/foundry/data-integration/datasets/)：** 数据集中的每一行都对应本体中的一个对象实例。任何对该数据集及其事务至少拥有 `Viewer` 权限的用户，都可以访问由该数据集创建的所有对象实例。
* **[流](/docs/foundry/data-integration/streams/)：** 流是用于本体中低延迟流式数据的输入数据源。任何对该流数据源至少拥有 `Viewer` 权限的用户，都可以访问由该流数据源创建的所有对象实例。

如果需要使用数据源策略实施行级或列级权限控制，可以使用[受限视图（RVs）](#restricted-views)和[多数据源对象类型（MDOs）](#multi-data-source-object-types)。

### 使用 RVs 和 MDOs 配置数据源策略

#### 受限视图

受限视图可对数据集中的特定行以及由这些行创建的对象实例实施*行级访问控制*。受限视图只能基于数据集构建，不能基于流或其他数据源类型构建。用户能否访问具有特定主键的对象实例，取决于其能否访问受限视图输入数据源中的对应行。

例如，医疗机构的员工可以查看就诊于其所属医疗中心的患者数据集行和对象实例，但可能无法查看仅就诊于其他医疗中心的患者数据，即使这两类数据都存在于同一个数据集和对象类型中。

如果给定数据集 `care_event_info` 包含 `patient_id`、`doctor_id` 和 `care_center` 列，则可以在其之上构建受限视图，并应用策略 `user.userAttribute('care_center') == care_center`。受限视图仅允许用户访问 `care_event_info` 中与其所属医疗中心相同的行。

使用本体管理器时，可以像选择数据集一样，将受限视图选作对象类型的输入数据源。

[进一步了解如何设置受限视图以及管理对象的行级权限。](/docs/foundry/object-permissioning/configuring-rv-access-controls/)

#### 多数据源对象类型

Palantir 本体（Ontology）支持将多个输入数据源映射到单个对象类型。此类对象类型称为多数据源对象类型（MDO），仅适用于 Object Storage v2。

MDO 允许将不同数据源中的列映射到对象类型的各个属性。这让你能够针对单个对象类型应用与各独立输入数据源相对应的多项访问控制。这些输入数据源可以是数据集或受限视图的任意组合。

例如，对于给定的就诊事件对象类型，某些医疗机构员工可能需要访问包含个人健康信息的对象属性（`PHI`），而其他员工则不应拥有访问权限。可以通过使用两个独立的输入数据源为 `Care Event` 对象类型提供后端支持，并对每个输入数据源应用不同的访问控制和权限，来实现此访问控制。`Care Event` 对象类型以 `Patient ID` 为主键，并由数据源 `patient_info` 和 `care_event_info` 提供后端支持。

* `patient_info` 包含 `patient_id`、`name`、`address`、`contact_number` 和 `age` 列。该数据集具有 `PHI` 标记。只有拥有 `PHI` 标记访问权限的用户，才能访问来自 `patient_info` 的属性值。
* `care_event_info` 包含 `patient_id`、`doctor_id` 和 `care_center` 列。该数据集未设置标记。用户无需拥有任何标记的访问权限，即可访问来自此数据集的属性值。

对象实例将遵循并应用这些不同的权限。除非用户拥有 `PHI` 标记，否则其无法访问从 `patient_info` 映射的属性，例如 `name`、`address`、`contact_number` 和 `age`。

[进一步了解如何设置 MDO 以及管理对象的列级权限。](/docs/foundry/object-permissioning/multi-datasource-objects/)
