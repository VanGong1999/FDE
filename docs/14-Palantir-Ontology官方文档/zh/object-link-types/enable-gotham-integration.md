<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/enable-gotham-integration/
  原文标题: Documentation | Object types > Enable Gotham integration
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 通过类型映射启用 Gotham 集成

:::callout{theme="success" title="包含 Map Rendering Service 的部署可跳过类型映射"}
如果您的部署包含 Map Rendering Service (MRS)，则启用 Gotham 集成时*不*需要完成类型映射流程。您可以 [创建新的本体对象并指定来源](/docs/foundry/object-link-types/create-ontology-objects-from-gaia/)，或 [将现有对象添加到](/docs/foundry/geospatial/add-ontology-data-to-gaia/) Gotham，而无需进行额外配置。请按照以下说明检查您的部署是否包含 MRS。 <br><br> 如需了解 MRS 是否可用、如何安装，或查阅 Gotham 中随附的其他文档，请联系 Palantir Support。
:::

## 如何检查您的部署是否包含 MRS

1. 启动 [Quicksearch](/docs/foundry/compass/quicksearch/)，搜索并选择 **Gaia Home**。
2. 打开现有 Gaia 地图，或新建一张 Gaia 地图。
3. 从左侧面板中选择 **数据源**。
4. 在 **查找...** 搜索栏中搜索 `Object search`。

如果您能够找到并选择 **对象搜索**，则说明您的部署包含 MRS。


***

## 使用类型映射构建统一的本体表示形式

类型映射使您的本体在 Foundry 和 Gotham 中采用统一的表示形式，您可以通过 Foundry 的 [本体管理器](/docs/foundry/ontology-manager/overview/) 应用进行管理。您可以基于现有的 Foundry 对象类型、属性类型和共享属性类型创建新的 Gotham 类型；随着您的本体不断演进，这些类型会保持同步。完成类型映射流程后，Gotham 将能够通过 [Object Set Service](/docs/foundry/object-backend/overview/#object-set-service-oss) 查询 Foundry 对象类型及其元数据——这是一项 Foundry 后端服务，支持搜索、过滤、聚合和加载对象数据。

:::callout{theme="warning"}
类型映射仅适用于同时使用 Foundry 和 Gotham 的部署，并且必须由平台管理员启用后才能使用。为某个 Foundry 本体启用类型映射后，便无法再将其禁用。每个 Gotham 安装实例只能为一个 Foundry 本体启用类型映射。如需协助启用类型映射，请联系 Palantir Support。
:::

### 何时为本体中的对象类型建立类型映射

如果您的部署不 [包含 MRS](#how-to-check-if-your-enrollment-contains-mrs)，且满足以下任一条件，请 [按照以下说明](#toggle-on-type-mapping-in-foundrys-ontology-manager) 在本体管理器中为对象类型建立类型映射：

* 您计划使用自定义符号系统，但没有相应的 [战术图形](/docs/foundry/object-link-types/create-ontology-objects-from-gaia/#configure-a-tactical-graphic-on-your-gaia-map-and-tag-it-to-an-object-type) 或 [MIL-STD 2525 符号](/docs/defense-osdk/api/common/interfaceTypes/com-palantir-ontology-defense-types-mil2525CSymbol/)。无论是否进行类型映射，均支持 [Blueprint ↗](https://blueprintjs.com/) 符号。
* 您计划配置 [搜索模板](/docs/foundry/geospatial/add-ontology-data-to-gaia/#create-a-search-template)、[由函数支持的 Enterprise Map Layer (EML)](/docs/foundry/geospatial/add-ontology-data-to-gaia/#use-a-function-backed-enterprise-map-layer) 或 [由版本化对象集支持的 EML](/docs/foundry/geospatial/add-ontology-data-to-gaia/#use-a-versioned-object-set-backed-enterprise-map-layer)，以将本体中的数据添加到 Gaia。

## 在 Foundry 的本体管理器中开启类型映射

要将 Foundry 本体中的数据与 Gotham 集成，您首先需要按照以下步骤，在 Foundry 的本体管理器中为所需的对象类型开启类型映射：

1. 从主屏幕启动本体管理器。
2. 找到并选择要为对象类型创建类型映射的对象类型。
3. 在对象类型的左侧面板中选择 **能力**。
4. 向下滚动到 **Gotham 集成** 面板，然后打开 `Allow objects of this type to be accessed from Gotham applications`。


:::callout{theme="warning"}
类型映射后的对象必须包含 `geopoint` 属性，才能显示在 Gaia 地图上。该属性可以是对象类型所基于的数据集原生提供的，也可以通过 Pipeline Builder 的 [create Ontology geopoint](/docs/foundry/pb-functions-expression/createOntologyGeopointV1/) 转换功能，从经纬度对或 `geopoint` 派生得到。
:::

## 配置对象类型的父类别和 Gotham 属性类型

打开 **Gotham 集成** 后，可以按照以下步骤，基于现有 Foundry 对象类型创建一个新的 Gotham 对象类型，指定该对象类型的 **父类别**，并配置其 **属性类型**：

1. 在 **Gotham 集成** 的 **对象类型** 区域中选择 **创建新对象类型**，基于现有 Foundry 对象类型在 Gotham 中创建一个新对象类型。

2. 根据具体用例，在 `Entity`（例如人员、组织或交通工具）、`Event`（例如航班、会议或音乐会）或 `Document`（例如 PDF 文件文本文档或报告）之间进行选择，以确定新对象类型在 Gotham 中的 **父类别**。

3. 使用 **属性类型** 区域将 Foundry 对象类型属性映射到 Gotham。属性可以共享，也可以克隆到 Gotham 本体中。完成某个属性的配置后，其名称旁会显示一个蓝色 `Mapped` 标签。

   * `Do not map property to Gotham` 是默认选项。未映射的 Foundry 属性不会传播到 Gotham 本体中。
   * `Assign to shared property` 允许你选择现有的共享属性进行映射。
   * `Promote to shared property` 创建一个供其他对象使用的新的共享属性。
   * `Create a local clone of the property in Gotham` 在 Gotham 中创建所选属性的副本，该副本与其应用程序兼容。

   Foundry 会自动对所有共享属性进行类型映射，使其可在 Gotham 中使用。

4. 选择屏幕顶部功能区右侧的绿色 **保存** 按钮，然后进行审查。

5. 审查对对象类型所做的更改，然后选择 **保存到本体**。


将更改保存到本体后，向上滚动到对象类型的 **能力** 页面中的 **Gotham 集成** 部分。现在，你会看到对象类型已分配 `Gotham URI`，并且能够查看 Gotham 报告的 `Installation status`。

Foundry 的本体管理器将显示以下安装状态之一：

* `Ready to integrate`：对象类型已准备好进行类型映射，以启用 Gotham 集成。
* `Installation in progress`：对象类型的安装流程正在进行中。
* `Installation complete`：安装流程已完成，因此该对象类型可在 Gotham 中使用。
* `Installation failed: {failureMessage}`：对象类型的安装至少失败过一次，并将在下次安装运行时重试。`{failureMessage}`概述了失败原因。常见的安装失败情况包括：
  * *实时重建索引*：如果 Gotham 中正在运行实时重建索引，则无法更新本体。在此期间，系统不会暂存更改；安装将失败，并在实时重建索引完成后自动重新运行。
  * *所需类型未安装*：要成功安装某个对象类型，所有相关的属性安装或映射都必须完成，包括共享属性类型。
  * *其他本体更新*：如果同时有本体更新正在运行，则类型映射器将无法更新本体，并将自动重新运行。

当对象类型的安装状态显示为 `Installation complete` 后，您将能够在 Gotham 的应用程序中搜索并使用该对象类型。

若要在 Gotham 中弃用已进行类型映射的对象类型，您可以在 Foundry 的本体管理器中删除该对象类型。在 Foundry 中删除后，对应的对象类型及其属性类型将无法在 Gotham 中访问，也无法供其应用程序使用。

Gotham 对 Foundry 数据集的安全策略和标记进行建模，这意味着通过类型映射提供给 Gotham 的 Foundry 数据将继承相同的访问控制和分类。
