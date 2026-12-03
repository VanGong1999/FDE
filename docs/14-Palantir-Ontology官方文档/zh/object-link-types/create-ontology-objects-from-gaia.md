<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/create-ontology-objects-from-gaia/
  原文标题: Documentation | Object types > Create Ontology objects from Gaia
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 从 Gaia 创建本体对象

就像您可以[将本体中的数据添加到 Gaia 地图](/docs/foundry/geospatial/add-ontology-data-to-gaia/)一样，您也可以从在地图上绘制的形状、放置的点或配置的战术图形创建本体对象，方法是使用实现 `Creatable Geoshape`、`Creatable Geopoint` 或 `MILSTD 2525C Symbol` [接口](/docs/foundry/interfaces/interface-overview/) 的对象类型标记该对象。

:::callout{theme="neutral" title="实现替代接口，而非计划弃用的接口"}
`Creatable Geoshape`、`Creatable Geopoint` 和 `MILSTD 2525 Symbol` 接口分别取代 `Gaia Geoshape Creatable`、`Gaia Geopoint Creatable` 和 `Gaia Milsym Creatable` 接口。`Gaia Geoshape Creatable` 和 `Gaia Geopoint Creatable` 目前处于开发中的[计划弃用](/docs/foundry/platform-overview/development-life-cycle/#planned-deprecation)阶段，并将在 2026 年 11 月之前被弃用。`Gaia Milsym Creatable` 接口已[弃用](/docs/foundry/platform-overview/development-life-cycle/#deprecated)。您应使用替代接口来取代计划弃用的接口；下方的对象类型和操作类型[配置说明](#create-an-object-type-that-implements-the-gaia-geoshape-creatable-interface)适用于任一接口。不过，仅 `Creatable Geoshape`、`Creatable Geopoint` 和 `MILSTD 2525C Symbol` 接口支持[接口操作类型约束](#use-interface-action-type-constraints-to-enable-automatic-discovery-of-object-types-supporting-object-creation)。`Gaia Geoshape Creatable` 和 `Gaia Geopoint Creatable` 接口不采用接口操作类型约束，而是要求您在 Gaia 的管理应用或 Control Panel 扩展中[注册实现这些接口的对象类型和支持操作。](#register-your-ontology-and-its-types) <br> <br>
如需了解 `Creatable Geoshape`、`Creatable Geopoint` 或 `MILSTD 2525 Symbol` 接口在您的部署环境中的可用性，请联系 Palantir 支持团队。
:::


以下各节概述了将 Gaia 形状、点和战术图形与本体集成的端到端流程：

:::callout{theme="warning"}
要从 Gaia 地图创建本体对象，您的部署环境必须同时使用 Foundry 和 Gotham。
:::

* [安装所有必需的 Marketplace 产品](#install-prerequisite-marketplace-products)。
* [在由受限视图提供支持的对象类型上实现 `Gaia Geoshape Creatable` 接口](#create-an-object-type-that-implements-the-gaia-geoshape-creatable-interface)。
* [在由受限视图提供支持的对象类型上实现 `Gaia Geopoint Creatable` 接口](#create-an-object-type-that-implements-the-gaia-geopoint-creatable-interface)。
* [在由受限视图提供支持的对象类型上实现 `MILSTD 2525C Symbol` 接口](#create-an-object-type-that-implements-the-milstd-2525c-symbol-interface)。
* [确保您的对象类型满足接口操作类型约束](#use-interface-action-type-constraints-to-enable-automatic-discovery-of-object-types-supporting-object-creation)。
* [注册您的本体，并在 Gaia 中搜索您的对象类型](#register-your-ontology-and-its-types)。
* [了解用于创建对象的入口点](#entry-points-to-create-objects-on-your-gaia-map)。
* [在地图上绘制新形状，并在您的对象类型中对其进行标记](#draw-a-new-shape-on-your-gaia-map-and-tag-it-to-an-object-type)。
* [在地图上放置新点，并在您的对象类型中对其进行标记](#drop-a-new-point-on-your-gaia-map-and-tag-it-to-an-object-type)。
* [根据地图上绘制的形状配置战术图形，并在您的对象类型中对其进行标记](#configure-a-tactical-graphic-on-your-gaia-map-and-tag-it-to-an-object-type)。

## 安装前置 Marketplace 产品

:::callout{theme="neutral"}
仅当使用 `Gaia Geoshape Creatable` 或 `Gaia Geopoint Creatable` 接口时，才需要完成本节中的说明。使用最新的 `Creatable Geoshape` 或 `Creatable Geopoint` 接口时，无需在 Marketplace 中进行前置安装。
:::

[Marketplace](/docs/foundry/marketplace/overview/) 是 Foundry 的商店，用于展示已发布的数据产品或可供用户安装的平台资源集合。您可以通过主屏幕上的 **Search...** 搜索栏或 **Applications** 门户访问 Marketplace。

启动 Marketplace 后，请安装以下产品：

* [Core Ontology Store 中的 Core Property Types](#core-property-types-from-the-core-ontology-store)，其中包含核心共享属性类型，例如对象的分类和地理形状，可用于您本体中的多个对象类型。
* [Gaia App Store 中的 `Gaia Geoshape Creatable` 接口](#gaia-geoshape-creatable-interface-from-the-gaia-app-store)，用于描述地理空间对象类型的形状，从而支持对形状相同的其他对象类型进行一致建模和交互。
* [Gaia App Store 中的 `Gaia Geopoint Creatable` 接口](#gaia-geopoint-creatable-interface-from-the-gaia-app-store)，用于描述单点对象类型的位置。

### Core Ontology Store 中的 Core Property Types

如果 Marketplace 中没有提供包含 Core Property Types 产品的 Core Ontology Store，请联系 Palantir Support，将 Core Ontology 作为 [Foundry 产品](/docs/foundry/marketplace/foundry-products/) 安装到您的 Foundry 租户中。

### Gaia App Store 中的 `Gaia Geoshape Creatable` 接口

在 Foundry 中，[接口](/docs/foundry/interfaces/interface-overview/) 存在于您的本体中，用于描述对象类型的形状及其能力，从而支持对具有共同形状的对象类型进行一致建模和交互。您可以在多个对象类型上实现同一接口，而且接口可以扩展任意数量的其他接口。在对象类型上实现 `Gaia Geoshape Creatable` 接口后，您便可以根据在 Gaia 地图上绘制的形状，在您的本体中创建对象。

:::callout{theme="neutral"}
`Gaia Geoshape Creatable` 接口取代了已弃用的 `Gaia Geocreatable` 接口。如果无法在 Marketplace 中访问 `Gaia Geoshape Creatable` 接口，请联系 Palantir 支持团队。
:::

要从 Marketplace 安装 `Gaia Geoshape Creatable` 接口：

1. 返回 Marketplace，在 **搜索商店...** 中搜索 `Gaia App Store`。
2. 选择 `Gaia Geoshape Creatable` 产品。
3. 点击屏幕右侧蓝色的 **安装** 按钮，启动草稿安装。您可以选择为此次安装添加描述性后缀。
4. 选择用于保存此次安装的 **命名空间**。Marketplace 会在所选的 **命名空间** 中自动创建一个新的 **项目**。
5. 在 **权限** 下配置产品的分类和访问控制。在 **基于分类的访问控制（CBAC）** 下选择的分类级别定义了此次安装的*最高*分类级别。
6. 选择 **下一步**，打开安装窗口的 **输入** 页面。
7. 在左侧面板中选择 **输入** 下的 **共享属性** 选项卡，将本体中的 `Geoshape` 共享属性映射到新接口。
8. 选择 **下一步**，打开安装窗口的 **内容** 页面。 <br><br>
    <br><br>
9. 根据需要，可以启用 **为本体实体添加前缀** 选项，并输入一个有效的前缀。该前缀不得包含括号或方括号等某些特殊字符。
10. 在屏幕右侧选择要启用的 **本体模式迁移**。您可以在现有的[对象编辑和物化文档](/docs/foundry/object-edits/schema-migrations/)中参阅有关模式管理的更多信息。
11. 根据实际用例的需要，在选择 **下一步** 之前更新 **新版本** 中的自动配置。Marketplace 会预先配置某些产品，使其自动升级。
12. 检查接口的配置，然后选择 **安装**。

### Gaia App Store 中的 `Gaia Geopoint Creatable` 接口

要从 Marketplace 的 Gaia App Store 安装 `Gaia Geopoint Creatable` 接口，请从商店菜单中选择 `Gaia Geopoint Creatable` 产品。Marketplace 的接口安装流程在不同接口之间通用，因此您可以按照上文 [Geoshape Creatable 接口安装说明](#gaia-geoshape-creatable-interface-from-the-gaia-app-store) 中的相同步骤操作，但有以下区别：

* 在 **输入** 窗口的 **共享属性** 部分，将本体中的 `Geopoint` 共享属性映射到 `Gaia Geopoint Creatable` 接口。

## 创建一个实现 `Gaia Geoshape Creatable` 接口的对象类型

Gaia 可以发现本体中以[数据集](/docs/foundry/data-integration/datasets/)或[受限视图](/docs/foundry/security/restricted-views/)为后端的对象类型，前提是这些对象类型实现了 `Gaia Geoshape Creatable` 接口。在接下来的章节中，您将：

* [创建支持对象类型的数据集或受限视图](#create-an-object-type-backing-dataset-or-restricted-view)。
* [创建对象类型并确保其与 Gotham 集成](#create-an-object-type-and-ensure-it-integrates-with-gotham)。
* [配置操作类型，以在 Gaia 中启用对象创建](#create-and-configure-an-action-type-to-enable-object-creation-in-gaia)。
* [实现 `Gaia Geoshape Creatable` 接口](#implement-the-gaia-geoshape-creatable-interface)。

### 创建支持对象类型的数据集或受限视图

:::callout{theme="success"}
如果您计划根据用户的分类保护对象，或通过应用[标记](/docs/foundry/security/markings/)来控制文件访问权限，则应创建受限视图。如果您的用例不需要基于分类的访问权限或标记所提供的额外对象安全性，则应创建一个数据集来支撑对象类型。
:::

要创建可与 Gaia 集成的对象类型，您首先需要创建一个数据集或受限视图，其中至少包含以下列：

* `Geoshape`，将其设置为 `string`，以便 Gaia 根据您绘制的对象形状自动填充。
* `Object ID`，将其设置为 `string`，以便 Foundry 为每个创建为对象的 Gaia 图形自动填充唯一 ID。该 ID 将作为对象类型的主键。
* `Classification`，将其设置为 `array`，以捕获对象的分类。仅当受限视图用作对象类型的数据源时，才需要 `Classification` 列。

:::callout{theme="success"}
您可以根据具体用例，在数据集或受限视图中配置其他列，例如将 `Name`、`Category` 或 `Notes` 列设置为 `strings`，以捕获用户输入的关于该对象的描述性信息。
:::

在您的项目中点击 **新建** 按钮，上传现有文件（例如 `.csv`），或使用 [Fusion](/docs/foundry/fusion/overview/) 创建独立数据集或用作受限视图数据源的数据集。如果您使用数据集来支撑对象类型，则可以跳过下面的受限视图创建说明，直接前往[创建对象类型](#create-an-object-type-and-ensure-it-integrates-with-gotham)。


:::callout{theme="success"}
您可以参考 Foundry 的 [安全](/docs/foundry/security/restricted-views/#create-restricted-views) 和 [对象权限](/docs/foundry/object-permissioning/configuring-rv-access-controls/) 文档，查看更多受限视图创建说明。
:::

受限视图应包含一项[细粒度策略](/docs/foundry/security/restricted-views/#compose-a-granular-policy)，根据用户的[分类访问权限](/docs/foundry/security/classification-based-access-controls/)限制其对视图中所含数据的访问。在 **创建 '{restricted view}'** 窗口中，第一步应编写该细粒度策略。


:::callout{theme="warning"}
如果对象包含用于限制其访问权限的 CBAC 属性或强制标记属性，Foundry 将使用从 Gaia 地图继承的 CBAC 或强制标记来创建对象，并且*不会*应用地图安全和共享设置中定义的群组限制。
:::

您可以参考下方 JSON 中的策略示例。

```json
{
  "condition": {
    "and": {
      "conditions": [
        {
          "markings": {
            "value": {
              "field": {
                "fieldName": "classification"
              },
              "type": "field"
            },
            "filters": [
              {
                "markingTypes": {
                  "markingTypes": [
                    "CBAC"
                  ]
                },
                "type": "markingTypes"
              }
            ]
          },
          "type": "markings"
        }
      ]
    },
    "type": "and"
  }
}
```

### 创建对象类型并确保其与 Gotham 集成

配置好受限视图后，打开 [本体管理器](/docs/foundry/ontology-manager/overview/)，然后按照以下步骤创建对象类型：

1. 在屏幕右上角选择 **新建** > **对象类型**。
2. 选择 **使用现有数据源**，然后选择 **选择数据源**，找到并**选择**您的受限视图，再选择**下一步**。
3. 为对象类型命名，并可选择填写**描述**。
4. 将 `Object ID` 设置为**主键**，将 `Name` 设置为**标题**。
5. 确保 `Classification` 的**属性**是字符串数组，`Geoshape` 的**属性**是地理形状。只有在受限视图作为对象类型的后端时，您才需要验证前一项。<br><br>
    <br><br>
6. 选择**创建**，因为您将在创建对象类型*之后*生成并配置操作类型。

当草稿对象类型已可在本体管理器中查看时，下一步将选择 `Classification` 和 `Geoshape` 属性作为本体中的共享属性类型。在**概览**下方选择**属性**面板，并按照以下步骤完成共享属性类型选择流程：

:::callout{theme="success"}
如果您使用数据集作为对象类型的后端，但该数据集*不*包含 `Classification` 属性，则应针对 `Geoshape` 属性完成下面的步骤 1 和步骤 4。
:::

1. 从属性列表中选择 `Classification`，以在屏幕右侧打开**属性编辑器**窗口。
2. 更新**基础类型**下拉菜单，使其分别包含 `Mandatory control` 和 `CBAC Marking`。
3. 配置属性的**最高分类级别**。


:::callout{theme="warning"}
如果无法将 `Classification` 的基础类型设置为**强制控制**，请联系 Palantir 支持团队，因为**强制控制**标记通常并非所有 Foundry 租户（Palantir 实例）都可用。
:::

4. 滚动到窗口底部的**共享属性**部分，使用下拉菜单将 `Classification` 指定为共享属性。


对 `Geoshape` 属性重复上述步骤 1 和步骤 4，因为您*不需要*配置其强制控制标记或分类级别。

选择屏幕顶部的绿色**保存**按钮，将增量更改发布到您的本体，然后继续操作。

如果您的 Foundry 租户（Palantir 实例）包含 Map Rendering Service（MRS），则本体中具有地理空间属性类型的对象类型会自动与 Gotham 集成，您可以继续[创建操作类型，以在 Gaia 中启用对象创建功能](#create-and-configure-an-action-type-to-enable-object-creation-in-gaia)。请按照 [Gotham 集成文档中的步骤](/docs/foundry/object-link-types/enable-gotham-integration/#how-to-check-if-your-enrollment-contains-mrs) 检查您的租户（Palantir 实例）是否包含 MRS。如果您的租户（Palantir 实例）*不*包含 MRS，请[按照相关说明](/docs/foundry/object-link-types/enable-gotham-integration/#toggle-on-type-mapping-in-foundrys-ontology-manager)将本体中的数据与 Gotham 集成。

### 创建并配置操作类型，以在 Gaia 中启用对象创建功能

创建对象类型并确保其与 Gotham 集成后，返回本体管理器中的**概览**窗口。在此创建一个[操作类型](/docs/foundry/action-types/overview/)，使用户能够在 Gaia 中根据形状创建和编辑对象，并配置其属性，例如 `Name` 和 `Category`。

:::callout{theme="warning"}
你的 Foundry 租户必须包含 MRS，才能在 Gaia 中编辑本体对象，因为此功能不适用于通过类型映射添加到 Gaia 的对象。如对 MRS 的安装或功能有疑问，请联系 Palantir Support。
:::

请按照以下步骤配置你的操作类型：

1. 在对象类型的 **Overview** 窗口中，从 **Action types** 部分选择 **New**，以启动 **Create a new action type** 弹出窗口。

:::callout{theme="success"}
如果无法在 **Action types** 中选择 **New** 按钮，则可以在 **Datasources** 窗口中为对象类型启用 **Allow edits**。
:::

2. 在选择 **Next** 之前，从 **Object actions** 下选择 **Modify or create object**。
3. 从 **Or create a new object with** 下拉菜单中选择 **Auto-generated primary key**。
4. 选择 **Add property**，将所有现有属性添加到该操作类型，然后选择 **Next** 以配置操作类型的元数据。

   仅当对象类型由受限视图提供支持时，才需要映射 `Classification` 属性。<br><br>
    <br><br>
5. 为操作类型命名，并选择填写说明和更新默认图标。
6. 选择可以执行该操作的 **Organization**、**Group** 或 **User**，然后选择 **Create**。

选择屏幕顶部的绿色 **Save** 按钮，将增量更改发布到你的本体，然后再继续操作。

接下来，你将按照以下步骤配置操作类型的 **Rules** 和 **Parameters**：

1. 选择屏幕左侧的 **Rules**。
2. 选择 **Configure parameter** 旁的箭头图标，验证 `Geoshape` 属性的配置。
   * 确保 `Geoshape` 属性的类型为屏幕右侧 **Type** 下拉菜单中的 `Geoshape` 或 `String`。
   * 确保在 **General** 面板中选择了 **Disabled** 选项，使用户无法手动配置 `Geoshape` 的位置。<br><br>
      <br><br>
3. 从屏幕左侧的 **Form content** 面板中选择 `Classification` 属性，并验证其 **Type** 为 `Mandatory control`。仅当对象类型由受限视图提供支持时，才需要配置 `Classification` 属性。
4. 选择 **Back to Form**，通过选择 **Object Id** 面板最右侧的 **X** 图标，从 **Form content** 中移除 `Object Id`。Foundry 将自动为每个通过 Gaia 创建的对象生成唯一 ID。
5. 选择屏幕顶部的绿色 **Save** 按钮，将操作类型的配置保存到本体中。

### 实现 `Gaia Geoshape Creatable` 接口

在 Ontology Manager 中创建和配置对象类型的最后一步，是实现你[此前从 Marketplace 安装的`Gaia Geoshape Creatable` 接口](#gaia-geoshape-creatable-interface-from-the-gaia-app-store)。返回对象类型的 **Overview** 页面，并按照以下步骤实现接口，然后将更改保存到你的本体中：

1. 导航至屏幕左侧 **对象视图** 下方的 **接口** 窗口。
2. 选择 **实施新接口**，搜索 `Gaia Geoshape Creatable`，然后选择 **下一步**。如果你的租户（Palantir 实例）提供可替代的 `Creatable Geoshape` 接口，请改为搜索该接口。
3. 选择 **选择一个选项** > **替换现有项**，将你的本体的 `Geoshape` 共享属性类型映射到实施该接口的对象类型。
4. 选择 **确认** 以关闭 **实施接口** 窗口，并选择 **保存**，将新配置的接口保存到你的本体中。


## 创建实施 `Gaia Geopoint Creatable` 接口的对象类型

如需创建实施 `Gaia Geopoint Creatable` 接口的对象类型，你可以按照[上述 `Gaia Geoshape Creatable` 接口的对象类型创建说明](#create-an-object-type-that-implements-the-gaia-geoshape-creatable-interface)]中的步骤操作，但每个部分需作以下区分：

* [创建以对象类型为后端的受限视图](#create-an-object-type-backing-dataset-or-restricted-view)。
  * 创建 `Geopoint` 列，而不是 `Geoshape` 列。
* [创建对象类型并确保其与 Gotham 集成](#create-an-object-type-and-ensure-it-integrates-with-gotham)。
  * 在对象类型创建窗口中，确保 `Geopoint` 的 **属性** 为地理点。
* [配置操作类型以在 Gaia 中启用对象创建](#create-and-configure-an-action-type-to-enable-object-creation-in-gaia)。
  * 确保你的 `Geopoint` 属性在操作类型的 **参数** 窗口中的 **类型** 为 `Geopoint`。
* [实施 `Gaia Geoshape Creatable` 接口](#implement-the-gaia-geoshape-creatable-interface)。
  * 搜索 `Gaia Geopoint Creatable`，而不是 `Gaia Geoshape Creatable` 接口；如果你的租户（Palantir 实例）提供可替代的 `Creatable Geopoint` 接口，则改为搜索该接口。
  * 映射本体的共享属性类型时，为 `Geopoint` 属性选择 **替换现有项**，而不是 `Geoshape` 属性。

## 创建实施 `MILSTD 2525C Symbol` 接口的对象类型

:::callout{theme="warning"}
与 `Gaia Geoshape Creatable` 和 `Gaia Geopoint Creatable` 接口不同，你**必须**使用受限视图作为实施 `MILSTD 2525C Symbol` 接口的对象类型的后端。
:::

如需创建实施 `MILSTD 2525C Symbol` 接口的对象类型，你可以按照[上述 `Gaia Geoshape Creatable` 接口的对象类型创建说明](#create-an-object-type-that-implements-the-gaia-geoshape-creatable-interface)]中的步骤操作，但每个部分需作以下区分：

* [创建以对象类型为后端的受限视图](#create-an-object-type-backing-dataset-or-restricted-view)。
  * 你只需创建 `Object ID`、`Classification` 和 `Title` 列。
* [创建对象类型并确保其与 Gotham 集成](#create-an-object-type-and-ensure-it-integrates-with-gotham)。
  * 在对象类型创建窗口中，将 `Object ID` 设置为 **主键**，将 `Title` 设置为 **标题**。

[配置操作类型以启用对象创建](#create-and-configure-an-action-type-to-enable-object-creation-in-gaia)]时，确保在选择 **下一步** 之前，已在 **创建新操作类型** 窗口中映射*至少* `Symbol Anchor Points` 和 `SIDC` 属性。映射 `Classification` 属性是可选操作，但映射后即可控制用户从 Gaia 地图创建的对象应如何应用分类标记。


选择屏幕顶部的绿色 **保存** 按钮，将增量更改发布到你的本体，然后再继续操作。

如果你映射了 `Classification` 属性，请按照以下步骤配置操作类型的 **规则** 和 **参数**：

1. 从屏幕左侧选择 **规则**。
2. 选择 `Classification` 属性右侧的箭头图标，点击 **配置参数**。<br><br>
    <br><br>
3. 如果对象类型上的 `Classification` 属性通过共享属性类型满足要求，则应在 **常规** 部分启用 **禁用**，以确保自动创建的对象继承 Gaia 地图中的分类标记。如果你想在创建时手动设置分类标记，则不要启用 **禁用**。
4. 在 **设置参数最高分类** 下选择 **添加**，确保操作类型的最高分类与对象类型的最高分类一致。


选择屏幕顶部的绿色 **保存** 按钮，将操作类型发布到你的本体。

:::callout{theme="warning"}
由于[目前尚不支持在操作中使用结构体属性](/docs/foundry/object-link-types/structs-overview/#current-levels-of-support)]，因此无法将 `Speed Modifier (Z)` 或 `Altitude/Depth Modifier (X)` 属性配置为操作类型参数。
:::

* [实现 `Gaia Geoshape Creatable` 接口](#implement-the-gaia-geoshape-creatable-interface)。
  * 搜索 `MILSTD 2525C Symbol`，而不是 `Gaia Geoshape Creatable` 接口。
  * 映射本体的共享属性类型时，为 `Classification` 属性选择 **替换现有属性**，为其他属性选择 **创建仅编辑属性**。

## 使用接口操作类型约束自动发现支持对象创建的对象类型

你可以在实现了 `Creatable Geoshape`、`Creatable Geopoint` 或 `MILSTD 2525C Symbol` 接口的对象类型上配置 `Create or Modify` 操作，以满足其可选的 `Create or Modify` [接口操作类型约束](/docs/foundry/interfaces/interface-action-type-constraints/)]。映射后的接口操作类型约束可让你在 Gaia 中创建本体对象，而无需在 [Gaia 管理应用程序或 Control Panel 扩展](#register-your-ontology-and-its-types)] 中注册对象类型及其操作类型。你应该使用接口操作类型约束，而不是手动注册对象类型和操作类型条目，因为这些约束有助于消除手动注册时可能出现的错误。

:::callout{theme="neutral" title="Gaia 管理应用程序和 Control Panel 扩展的计划弃用"}
Gaia 管理应用程序和 Control Panel 扩展将于 [2026 年 11 月进入计划弃用状态](/docs/foundry/platform-overview/development-life-cycle/#planned-deprecation)。从 2026 年 11 月起，**Foundry Object Creation Config**（管理应用程序）和 **Actions for Creating Objects From Gaia**（Control Panel 扩展）部分将变为只读，并改用接口操作类型约束。如有关于迁移已手动注册的对象类型的问题，请联系 Palantir Support。
:::

已被取代的 `Gaia Geoshape Creatable`、`Gaia Geopoint Creatable`、`Gaia Geocreatable` 和 `Gaia Milsym Creatable` 接口*不*定义接口操作类型约束。仅实现已被取代接口的对象类型无法满足接口操作类型约束，因此你必须在 Gaia 管理应用程序或 Control Panel 扩展中手动注册该对象类型及其操作类型。

### 在对象类型上满足接口操作类型约束

在 Ontology Manager 中打开对象类型，并验证以下先决条件：

* 对象类型必须实现[支持接口操作类型约束的接口](#use-interface-action-type-constraints-to-enable-automatic-discovery-of-object-types-supporting-object-creation)。如果对象类型实现了多个受支持的接口，请在满足这些接口的约束之前查看[你的操作类型配置选项](#choose-your-action-type-configuration)。
* 对象类型必须配置 `Create or Modify` 操作类型，以确保你可以从 Gaia 创建新对象并修改现有对象。

接下来，按照以下步骤满足接口操作类型约束：

1. 在选择 **Actions** 选项卡之前，从对象类型的左侧面板中选择 **Interfaces**。
2. 将你的 `Create or Modify` 操作类型映射到该接口的操作类型约束。
3. 选择 **Settings** 图标，将约束的参数映射到操作类型的参数。对于 `Creatable Geopoint` 接口，映射 `Geopoint` 参数。对于 `Creatable Geoshape` 接口，映射 `Geoshape` 参数。对于 `MILSTD 2525C Symbol` 接口，至少映射 `Symbol Anchor Points` 和 `SIDC` 参数。

   你也可以映射接口的可选参数。要在[批量提升现有注释](#promote-existing-annotations-in-bulk)时预填注释名称，请将接口的可选参数 `Name` 映射到操作类型中的对应参数。<br> <br><br>
    <br><br> <br>
4. 选择屏幕顶部的绿色 **Save** 按钮，将更改发布到你的本体。
5. 如果你之前手动注册过此对象类型，请在管理应用程序或 Control Panel 扩展的 **Foundry Object Creation Config** 面板中找到其对象类型和操作类型 RID 条目，删除该条目并保存更改。
6. 重新加载 Gaia，并确认对象类型出现在 **Object type** 下拉菜单中。

### 选择操作类型配置

如果对象类型实现了多个受支持的接口，请为每个约束使用*同一个*或*分别的*操作类型：

* **单个操作类型（推荐）：** 将一个 `Create or Modify` 操作类型映射到对象类型所实现的每个接口的约束。此选项需要的配置最少，灵活性最高。由于一个操作类型涵盖所有接口，因此其操作表单可以包含对每个创建工作流而言可能无关的可选参数。

* **单独的操作类型：** 为对象类型所实现的每个接口定义一个 `Create or Modify` 操作类型，并将每个操作类型映射到对应接口的约束。这样，每个操作表单仅包含与该接口相关的参数，因此用户看到的可选参数更少。此选项需要更多配置。

## 注册你的本体及其类型

现在，你已经拥有实现了 `Gaia Geoshape Creatable`、`Gaia Geopoint Creatable` 和 `MILSTD 2525C Symbol` 接口的对象类型，并为这些对象类型配置了相应的操作类型，使用户能够基于在 Gaia 地图上绘制的形状、放置的点和配置的战略图形来创建对象。接下来，你需要在 Gaia 的管理应用程序或 [Control Panel](/docs/foundry/administration/control-panel/) 扩展中注册你的本体、对象类型和操作类型，具体取决于你的租户（Palantir 实例）。

:::callout{theme="neutral"}
要访问 Gaia 的管理应用程序，你必须是平台管理员。要访问 Gaia 的 Control Panel 扩展，你必须获得 **Organization administrator** 角色。<br><br>
如果你无法访问管理应用程序或 Control Panel 扩展，请联系 Palantir Support，了解有关访问权限的问题。
:::

要注册你的本体、对象类型和操作类型，请启动 Gaia 的管理应用程序或 Control Panel 扩展，并按照以下步骤操作：

1. 找到 **Ontology Config**（管理应用程序）/**Ontology**（Control Panel 扩展）面板，并验证你的本体配置。如果尚未配置你的本体，请选择面板左侧的开关，将 **Ontology Config**/**Ontology** 设置为 `overridden`（管理应用程序）/`Override`（Control Panel 扩展）。
2. 在 **Ontology RID** 和 **API Name** 文本框中输入你的本体 RID 和 API 名称。要查找并复制你的本体 RID 和 API 名称，请导航至 Ontology Manager，并从其左侧面板底部选择 **Ontology configuration**，以打开 **Ontology metadata** 窗口。


:::callout{theme="neutral"}
如果你的对象类型实现了 `Creatable Geoshape`、`Creatable Geopoint` 或 `MILSTD 2525C Symbol` 接口之一，请跳过以下剩余步骤。Gaia 会根据其[已满足的接口操作类型约束](#use-interface-action-type-constraints-to-enable-automatic-discovery-of-object-types-supporting-object-creation)]自动使这些对象类型可用于对象创建，无需在 **Foundry Object Creation Config** 面板中手动输入。
:::

1. 找到 **Foundry Object Creation Config** 面板，并选择 **Show**（管理应用程序）/**Override**（Control Panel 扩展）。
2. 在租户（Palantir 实例）现有的对象类型和操作类型列表底部选择 **Add**。
3. 将全部三个对象类型及其支持操作类型的 RID 分别复制并粘贴到三个单独的 **Object type rid** 和 **Action type rid** 文本框中。
4. 在右上角功能区中选择 **Preview and save**（管理应用程序），或在右下角选择 **Save for {Organization}**（Control Panel 扩展）。


你可以从 Ontology Manager 的 **Overview** 窗口访问对象类型的 RID。选择剪贴板图标即可复制该 RID。此外，你还可以通过选择 **Overview** 窗口 **Action types** 部分中的 **Create {object type name}** 来访问操作类型的 RID。操作类型的 RID 也可以通过剪贴板图标复制。


接下来，你将启动 Gotham 的 Gaia 应用程序，通过使用 **Add to map** 菜单，在地图上创建对象。你可以在地图上绘制形状、放置点并配置战略图形。

## 在 Gaia 地图上创建对象的入口点

Gaia 提供两个不同的入口，可用于在地图上创建一个或多个对象；这些入口决定了 **对象类型**下拉菜单中可显示的对象类型列表。

* **先选择对象类型：** Gaia 的工具栏下拉菜单会列出所有实现受支持接口的对象类型。受支持的接口包括 `Creatable Geoshape`、`Creatable Geopoint`、`Gaia Geoshape Creatable`、`Gaia Geopoint Creatable` 和 `MILSTD 2525C Symbol` 接口。选择对象类型后，Gaia 会筛选可用的绘图工具，仅保留与该对象类型所实现接口兼容的工具。例如，选择一个实现了 `Gaia Geoshape Creatable` 接口的对象类型后，只会显示形状绘制工具。随后选择绘图工具时，Gaia 会打开左侧面板，并且 **对象类型**下拉菜单中已预先填充所选对象类型。

:::callout{theme="success"}
一个对象类型可以实现多个接口。例如，如果一个对象类型同时实现了 `Gaia Geopoint Creatable` 和 `Gaia Geoshape Creatable` 接口，那么从工具栏中选择该对象类型时，会同时显示点符号和所有形状绘制工具，并过滤掉符号 **搜索**菜单。
:::

* **先选择绘图工具：** 如果在选择对象类型之前先选择绘图工具，Gaia 会打开左侧面板，但不会预先选择对象类型。在这种情况下，**对象类型**下拉菜单只会列出实现与所选工具相匹配接口的对象类型。例如，选择点符号后，只会显示实现了 `Gaia Geopoint Creatable` 接口的对象类型。

### 在 Gaia 地图上绘制新形状并将其标记为对象类型

:::callout{theme="warning" title="国际日期变更线的当前限制"}
虽然你可以在 Gaia 地图上创建跨越 180 度经线（即对跖子午线）的地图标注，但无法绘制以此方式标记为 Foundry 对象的形状。<br><br> 如对标注创建、渲染或 Gotham 中提供的其他 Gaia 文档有疑问，请联系 Palantir 支持团队。
:::

开始之前，请查看[创建对象的入口](#entry-points-to-create-objects-on-your-gaia-map)，了解所选对象类型和绘图工具如何决定可用的对象类型。

打开 Gaia 地图后，从地图左上区域的菜单中选择对象图标，以从 **绘制标注**切换到 **创建对象**模式。


接下来，从同一菜单右侧选择要绘制的形状。完成形状绘制后，Gaia 左侧面板中会显示 **创建形状**窗口。按照以下步骤配置形状，并将其作为对象保存到本体中：

1. 在 **对象类型**下拉菜单中搜索并选择你的对象。如果已从地图画布工具栏的下拉菜单中选择对象类型，Gaia 会自动将该值填充到 **创建形状**的下拉菜单中。
2. 在选择 **完成**之前，填写操作表单中对象的必填字段，例如 `Category` 和 `Name`。


将形状保存为对象后，它会显示为 Gaia 左侧面板中的某个 **图层**。你可以选择对象名称，在屏幕右侧打开 **选择**面板，在其中查看对象属性并自定义其外观。


你也可以在 Foundry 的[对象浏览器](/docs/foundry/object-explorer/overview/)中查看对象。


#### 编辑现有形状对象

要编辑现有形状对象，请将光标悬停在左侧面板中的对象上，然后选择**编辑所选项**，打开**编辑形状**窗口。您也可以通过双击地图上的该对象来打开此窗口。


选择并拖动任意顶点以调整形状，或者选择形状边界内的某个点，将形状拖动到地图上的其他位置。完成更改后，请选择**编辑形状**窗口底部的**完成**。

### 在 Gaia 地图上放置新点并将其标记到对象类型

开始之前，请查看[创建对象的入口](#entry-points-to-create-objects-on-your-gaia-map)]，了解如何通过您选择的对象类型和绘图工具确定可用的对象类型。

打开 Gaia 地图后，选择向下箭头以展开符号**搜索**菜单，您可以在其中选择可用的符号，并将其放置在地图上的任意位置。如果选择可用的**战术图形**符号之一，则只能为实现了[`MILSTD 2525C Symbol`接口](#create-an-object-type-that-implements-the-milstd-2525c-symbol-interface)]的对象类型创建对象。Gaia 将根据地图的坐标系偏好设置自动填充**坐标**输入框。


:::callout{theme="success"}
从 Gaia 顶部功能区选择**文件** > **首选项** > **坐标系**，可更新默认坐标系。
:::

Gaia 左侧面板中将显示**创建符号**窗口，您可以在其中搜索并选择实现了 `Gaia Geopoint Creatable` 接口的对象类型。接下来，您可以选择是否在输入对象的**标题**之前调整地理点的**方位角（磁方位）**。选择**完成**，即可将放置的符号作为对象保存到您的本体中。

将地理点保存为对象后，您可以使用新的地图图层，并在 Foundry 的对象浏览器中查看该对象[操作方式与在地图上绘制形状时相同](#draw-a-new-shape-on-your-gaia-map-and-tag-it-to-an-object-type)]。

#### 编辑现有地理点对象

您可以编辑现有地理点对象[操作方式与在地图上绘制形状时相同](#edit-an-existing-shape-object)]。

### 在 Gaia 地图上配置战术图形并将其标记到对象类型

:::callout{theme="warning"}
您的 Foundry 租户（Palantir 实例）必须包含 MRS，才能将战术图形标记到对象类型。如对 MRS 的安装或功能有疑问，请联系 Palantir 支持团队。
:::

开始之前，请查看[创建对象的入口](#entry-points-to-create-objects-on-your-gaia-map)]，了解如何通过您选择的对象类型和绘图工具确定可用的对象类型。

[与添加新地理点并将其标记为对象](#drop-a-new-point-on-your-gaia-map-and-tag-it-to-an-object-type)类似，选择向下箭头以展开符号**搜索**菜单，您可以在其中选择可用的战术图形，并将其放置在地图上的任意位置。在**搜索符号...**输入框中输入所需战术图形的名称，例如 `Brigade Support Area`。


**创建符号**窗口将显示在 Gaia 左侧面板中，您可以根据上方的[形状创建说明](#draw-a-new-shape-on-your-gaia-map-and-tag-it-to-an-object-type)，将战术图形添加到地图中，并将其标记到一个对象类型。


#### 编辑现有战术图形对象

您可以按照上方的[形状对象编辑说明](#edit-an-existing-shape-object)编辑现有战术图形对象。

### 批量创建新对象

在**创建形状**或**创建符号**面板中，选择左下角的**批量创建**，在地图上打开**批量创建对象**表。


每一行代表一次单独提交的操作，用于将单个几何图形呈现为 Gaia 地图上的对象；每一列代表一个操作参数。单次最多可以通过一张表创建 5,000 个对象。


Gaia 会使用最先绘制在地图上的形状或最先放置在地图上的符号填充表格的第一行。要添加其他形状或符号，请选择**添加行**。或者，将鼠标悬停在表格底部空白行的空白单元格上并选择它。选择对象的 `geoshape` 或 `geopoint` 单元格，以打开相应的**编辑地理形状**或**编辑地理点**面板。在地图上绘制新形状或放置新符号，然后选择**保存**。


如需通过 `MILSTD 2525C Symbol` 接口创建战术图形或军事符号，请使用 `SIDC` 和 `Symbol Anchor Points` 配置创建操作。您可以选择是否添加额外的标量修饰符，以便 Gaia 自动填充。从符号选择器中选择战术图形或军事符号。Gaia 会设置对象的 `SIDC` 值并打开相应的坐标编辑器。在地图上绘制形状，以填充 `Symbol Anchor Points` 属性。


选择单点战术图形时，Gaia 会使用一个符号锚点填充 `Symbol Anchor Points` 属性，而绘制形状时使用的是数组。


完成后，选择表格右下角的**提交**以创建新对象。如需在不保存的情况下退出**批量创建对象**表，请随时选择**返回单对象**。要高亮显示要删除的多行，请选择表格最左侧的索引编号。然后按 `Cmd+Up`/`Cmd+Down`（macOS）或 `Ctrl+Up`/`Ctrl+Down`（Windows）。此外，在要复制的值上按 `Cmd+C`（macOS）/`Ctrl+C`（Windows），然后按 `Cmd+V`（macOS）/`Ctrl+V`（Windows），即可将值粘贴到相关的目标行，也可以在行之间复制和粘贴整行。

### 将注释提升为对象


在 Gaia 中，*标注*是仅存在于当前地图上的形状、点或符号。你可以将地图上的标注提升为本体中的对象，供其他能够访问该对象类型的用户在其创建的地图中使用。提升操作*不会*删除地图上的标注。相反，Gaia 会在单独的图层中显示新创建的对象，而原始标注及其来源图层都会保留在地图上。对象创建完成后，如果不再需要原始标注，你可以将其隐藏或移除。

要将现有标注标记为对象，请双击地图上的标注，或将鼠标悬停在左侧面板 **Layers** 选项卡中该标注的铅笔图标上，以打开形状、点或符号编辑窗口。接下来，选择 **Promote to object**，在 **Object type** 下拉菜单中选择对象类型，然后在形状、点或符号编辑窗口中完成操作表单。


若要进一步了解将数据*从*本体添加*到* Gotham 的各种方法，请参阅现有的[地理空间数据集成文档](/docs/foundry/geospatial/add-ontology-data-to-gaia/)。

#### 批量提升现有标注

Gaia 允许你将以下标注类型批量提升为对象：

* 点
* 形状（包括多边形、矩形、直线和范围环）
* 军事符号
* 单点和多点战术图形

请按照以下说明，将地图上的多个标注提升为本体中的对象：

1. 在地图上或左侧面板的 **Layers** 选项卡中，选择至少两个受支持的标注。
2. 在屏幕右侧的 **Selection** 面板中选择 **Create objects**。<br> <br><br>
    <br> <br> <br>
3. 搜索并选择相关对象类型，以打开 **Bulk create objects** 表。
4. 检查操作表中预填的行，例如标注的位置、形状或锚点。如果将界面的可选 `Name` 参数映射到操作类型，Gaia 还会使用每个标注的名称预填相应列。
5. 完成操作表单中配置的所有其他必填字段，然后选择 **Submit**。


Gaia 会显示支持批量提升的对象类型列表，其中包含兼容和不兼容的对象类型。将鼠标悬停在列出的对象类型上，可查看说明不兼容原因的工具提示。该列表会同时显示在 **Selection** 面板和 **Bulk create objects** 表中。


:::callout{theme="neutral" title="操作类型必须支持所有选定的标注类型"}
若要使某个对象类型显示为提升选项，其操作类型必须包含与所选内容相对应的每个接口所需的参数。例如，如果你的选择包含地理点、地理形状和战术图形，那么该对象的操作类型必须至少包含相应接口中的 `Geopoint`、`Geoshape`、`SIDC` 和 `Symbol Anchor Points` 参数。你也可以映射可选的接口参数。映射可选的 `Name` 参数后，**Bulk create objects** 表中会预填标注名称。要使某个对象类型显示为提升选项，并不要求进行此项映射。
:::

### 批量对象创建和提升疑难解答

以下部分包含一些故障排除提示，帮助你解决创建对象或批量提升标注时可能遇到的错误。

#### **批量创建**按钮未显示

如果 **创建形状**或**创建符号**窗口的左下角未显示**批量创建**按钮，请确认：

* 你使用的是**创建对象**，而不是**绘制标注**模式。
* 你拥有地图的 `Edit` 权限。
* 所选对象类型至少实现了 `Gaia Geopoint Creatable`、`Gaia Geoshape Creatable` 或 `MILSTD 2525C Symbol` 接口之一。
* 你拥有[执行该操作所需的适当权限。](/docs/foundry/action-types/permissions/)]
* 创建对象的操作不包含 [struct](/docs/foundry/object-link-types/structs-overview/)] 参数。例如，`Speed Modifier (Z)` 接口上的 `Speed Modifier (Z)` 和 `Altitude/Depth Modifier` 属性属于 struct，因此不支持在批量创建表中使用。

如果完成上述检查后仍可创建单个对象，但无法批量创建，请联系 Palantir Support，确认你的租户（Palantir 实例）已启用批量对象创建。

#### **批量创建对象**表提示表格视图不可用

如果你的 `Create` 操作包含操作表无法表示的规则或参数类型，就可能会出现这种情况。例如，包含 struct 参数的操作不受支持。请配置一个使用受支持参数类型的独立 `Modify or create` 操作。

#### Gaia 未预填充几何图形或符号值

请验证对象类型的接口属性是否映射到对象属性，以及已满足的操作是否包含这些属性对应的参数。对于战术图形，`SIDC` 和 `Symbol Anchor Points` 必须属于同一个操作。接下来，验证对象类型和操作 RID 是否已在 [Gaia 管理应用或 Control Panel 扩展程序中注册。](#register-your-ontology-and-its-types)]

#### Gaia 在批量提升期间未预填充标注名称

名称预填充要求对象类型实现 `Creatable Geopoint`、`Creatable Geoshape` 或 `MILSTD 2525C Symbol` 接口之一，并满足 `Create or Modify` 接口操作类型约束。如果你的对象类型仅实现了已被取代的接口，并且是手动注册的，请参阅[已被取代的接口指南](#use-interface-action-type-constraints-to-enable-automatic-discovery-of-object-types-supporting-object-creation)]，并在配置约束之前实现相应的替代接口。

验证接口的可选 `Name` 参数是否已映射到操作类型中的对应参数。按照[接口操作类型约束配置步骤](#fulfill-an-interface-action-type-constraint-on-your-object-type)检查映射关系。仅向操作类型中添加名称参数，并不会配置此映射。

#### Gaia 报告选择无效或数量过多

请从表中移除不受支持的项目，例如文件夹、片段和非标注图层。如果所选项目超过 5,000 个符合条件的项目，请使用提供的取消选择操作，或选择较小的项目组并作为单独的批次提交。

#### 操作已提交，但对象未显示在地图上

首先，通过在 [Insight](/docs/foundry/insight/overview/) 中打开对象类型，并按名称或其他属性值搜索一个或多个对象，确认该操作确实创建了对象。接下来，检查地图上用于存放该对象类型对象的目标图层，然后再验证地图和对象类型的安全标记是否兼容。

#### 提交失败，但没有明确的单元格错误

操作可以强制执行表在提交前无法检测到的约束。请检查操作的必需参数、坐标和几何图形的有效性、标记限制，并验证你的操作权限。
