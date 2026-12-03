<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/scoped-mode/
  原文标题: Documentation | Language-agnostic features > Use scoped mode
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 作用域模式 \[测试版]

:::callout{theme="neutral" title="测试版"}
作用域模式正处于 [测试版](/docs/foundry/platform-overview/development-life-cycle/)开发阶段。开发期间，功能可能发生变化。
:::

作用域模式允许您声明函数可以访问的资源集和标记集。Foundry 会根据此声明，在运行函数之前创建一个受限执行令牌。作用域函数只能访问其作用域和调用方权限共同允许的数据。

作用域包含两部分：

* **资源：** 函数可以使用的对象类型、操作、数据集、模型及其他受支持的资源。
* **授权：** 用于限定函数执行令牌的标记。您可以声明上限（`max`）。

作用域模式不会向调用方授予额外权限。调用方仍必须拥有使用所声明资源所需的访问权限。

## 选择执行模式

尽可能为新函数使用作用域模式。作用域会将每个函数限制在其所需的资源和标记内，也是从函数中调用操作或直接读取数据集的首选方式。

| 选项 | 使用时机 |
| --- | --- |
| 作用域模式（推荐） | 您的函数调用操作、直接读取数据集，或需要明确的资源和标记边界。作用域模式也适用于仅使用标准能力的函数。 |
| 标准函数执行 | 您的函数仅使用标准函数能力，且尚未准备好声明作用域。 |
| Control Panel 中的扩展函数执行（即将弃用） | 您的函数需要更长的令牌有效期，或者需要扩展功能，但由于其 [限制](#supported-capabilities-and-limitations)而无法使用作用域模式。请参阅 [函数设置](/docs/foundry/functions/functions-settings/)。 |

## 启用作用域模式

在支持作用域模式的 TypeScript v2 或 Python 函数仓库中：

1. 打开 **资源导入** 面板。

2. 选择可通过盾牌图标识别的 **作用域设置**。


3. 开启 **启用作用域模式**。


4. 导入函数所需的资源，并检查这些资源的别名和标记。

仓库将导入的资源、标记别名和默认作用域配置存储在 `resources.json` 中。使用导入界面维护这些条目。开启 **启用作用域模式** 会在仓库的 `functions.json` 中设置 `"enableScopedMode": true`。在代码中添加作用域声明本身并不会启用作用域模式；如果未进行此设置，作用域声明将被忽略。

更改函数的作用域后，请发布新的函数版本，并更新使用该函数的应用，使其使用该版本。

### 使用默认作用域迁移现有仓库

您可以将现有仓库迁移到作用域模式，而无需先为每个函数添加作用域声明。启用作用域模式后，未声明作用域的函数将使用 `resources.json` 中由 `defaultResources` 条目定义的默认资源，且不施加授权限制。如果缺少 `defaultResources`，这些函数将无法发布。

显式声明的空作用域（例如 Python 中的 `SecurityScope()`）不声明任何资源或授权，也不会回退到默认配置。

## 定义作用域

在 TypeScript v2 中，从函数的源文件导出一个 `config` 对象。在 Python 中，向 `@function` 装饰器传入一个 `SecurityScope`。

对于许多函数而言，仓库默认配置已经足够，其行为与标准函数执行最为相似。显式资源和授权用于对函数施加额外限制；仅当您希望限制函数可以访问的内容时，才应声明它们。

### 使用存储库默认值

以下示例显式选择存储库的默认资源。由于它们省略了 `authorization`，因此不会施加显式的最大授权限制。资源限制和调用方的权限仍然适用。

```typescript tab="TypeScript v2"
import type { FunctionConfig } from "@osdk/functions";
import { ScopeResources } from "@osdk/functions/experimental";

export const config: FunctionConfig = {
    scope: {
        resources: ScopeResources.defaultResources,
    },
};

export default function greet(name: string): string {
    return `Hello, ${name}`;
}
```

```python tab="Python"
from functions.api import Resources, SecurityScope, function


@function(
    scope=SecurityScope(
        resources=Resources.default_resources,
    )
)
def greet(name: str) -> str:
    return f"Hello, {name}"
```

启用作用域模式后，未声明作用域的函数等同于上述示例。了解更多信息，请参阅[使用默认作用域迁移现有存储库](#migrate-an-existing-repository-with-the-default-scope)：

```typescript tab="TypeScript v2"
export default function greet(name: string): string {
    return `Hello, ${name}`;
}
```

```python tab="Python"
from functions.api import function


@function
def greet(name: str) -> str:
    return f"Hello, {name}"
```

默认资源选择器使用的 `defaultResources` 来自 `resources.json`。

添加导入项可能会改变函数下次发布时使用的默认作用域。

### 声明显式作用域

当您希望比存储库默认值进一步限制函数，将其限定为仅可使用所需的资源和标记时，请声明显式作用域。作用域越窄，函数越安全，因为其令牌无法访问存储库中的其他任何内容。向存储库添加导入项时，显式作用域也不会改变。

:::callout{theme="warning"}
请声明函数使用的每项资源。创建令牌时仅会检查作用域内的资源，因此，访问未声明资源的函数将在运行时因权限错误而失败。
:::

通过导入后的别名引用资源和标记。若要查找各个已导入资源和标记的别名，以及存储库的 `defaultResources`，请查看 `resources.json`。

以下示例为一个函数声明作用域，该函数需要订单、客户、定价数据集和更新操作。函数体仅返回其输入；请将其替换为您的应用逻辑。

```typescript tab="TypeScript v2"
import type { FunctionConfig } from "@osdk/functions";

export const config: FunctionConfig = {
    scope: {
        authorization: {
            max: ["commercialData", "personalData"],
        },
        resources: {
            objects: ["orders", "customers"],
            datasets: ["pricingData"],
            actions: ["updateOrder"],
        },
    },
};

export default function processOrder(orderId: string): string {
    return orderId;
}
```

```python tab="Python"
from functions.api import Authorization, Resources, SecurityScope, function


@function(
    scope=SecurityScope(
        authorization=Authorization(
            max=["commercialData", "personalData"],
        ),
        resources=Resources(
            objects=["orders", "customers"],
            datasets=["pricingData"],
            actions=["updateOrder"],
        ),
    )
)
def process_order(order_id: str) -> str:
    return order_id
```

将资源和标记别名替换为已导入到您存储库中的别名。在本例中，所需输入受 `commercialData` 和 `personalData` 标记保护。

在 TypeScript v2 中，`read` 已弃用但仍受支持，用于设置函数的最大授权。作用域不能同时声明 `read` 和 `max`。在 Python 中，不支持 `Authorization(read=...)`；请改用 `max`。

#### 资源

在 TypeScript v2 和 Python 中，资源字段使用相同的名称：`objects`、`links`、`interfaces`、`actions`、`queries`（导入的函数）、`datasets`、`mediasets`、`streams` 和 `models`。声明 `links` 时，还应声明它们所连接的对象类型。

每个资源字段都接受别名字符串。TypeScript v2 中的 `objects`、`interfaces`、`queries` 和 `actions` 还接受 OSDK 引用。目前，Python 仅在 `interfaces` 中接受 OSDK 引用。

例如，以下两个声明都会选择 `Vehicle` 接口：前者通过别名 `vehicle` 选择，后者通过 OSDK 引用选择：

```typescript tab="TypeScript v2"
import { Vehicle } from "@ontology/sdk";

const byAlias = { interfaces: ["vehicle"] };
const byReference = { interfaces: [Vehicle] };
```

```python tab="Python"
from functions.api import Resources
from ontology_sdk.ontology.interfaces import Vehicle

by_alias = Resources(interfaces=["vehicle"])
by_reference = Resources(interfaces=[Vehicle])
```

#### 授权

授权用于限定函数执行令牌可以使用的标记范围。将其声明为最大值（`max`），即函数运行时可以使用的标记。应包含函数所读取的资源及依赖项所需的标记。如果省略该项，则作用域未设置显式最大值，函数仍受其已声明资源和调用方访问权限的限制。

扁平列表（例如 `["commercialData", "personalData"]`）会通过 AND 组合这些标记，因此该上限包含列出的所有标记。

作用域函数运行时使用的标记必须为调用方有权访问的标记，并且不得超过函数的最大授权（如果已声明）。即使调用方可以访问数据，执行令牌也无法访问标记不在此范围内的数据。作用域函数调用另一个函数或应用操作时，被调用函数也在相同的界限内运行。

作用域函数的实时预览会使用其已声明的资源、授权以及您自身的访问权限，因此预览会展示已发布函数在其作用域下的行为。

资源访问权限和标记授权是两项独立的要求：

* 将 `customers` 添加到资源作用域并不会添加其所需的标记。如果最大授权未包含已声明资源上的所有标记，则令牌创建将失败。
* 将 `personalData` 添加到最大授权并不会授予对所有受该标记保护的资源的访问权限。
* 这两项声明均不会授予调用方其原本不具备的权限。

#### 调用其他函数和操作

如果函数调用另一个函数或应用操作，则它必须与该依赖项双向兼容。Foundry 会在运行该函数前进行检查；如果某项检查未通过，则令牌创建将失败：

* **下限：** 调用函数的最大授权（如果已声明）必须包含依赖项所读取的每个资源上的标记。调用方还必须有权访问这些标记。
* **上限：** 调用函数不得使用依赖项自身的最大授权未包含的标记运行，无论这些标记来自调用函数的最大授权，还是来自其已声明的资源。

例如，`getPrice` 函数从 `pricingData` 数据集读取数据，该数据集的标记为 `commercialData`。如果调用函数声明了最大授权，则必须包含 `commercialData`，即使该函数不直接从 `pricingData` 读取：

```typescript tab="TypeScript v2"
import { Client } from "@osdk/client";
import { Double, type FunctionConfig } from "@osdk/functions";
import { getPrice } from "@ontology/sdk";

export const config: FunctionConfig = {
    scope: {
        authorization: {
            max: ["commercialData"],
        },
        resources: {
            queries: ["getPrice"],
        },
    },
};

export default async function quoteOrder(client: Client, orderId: string): Promise<Double> {
    return client(getPrice).executeFunction({ orderId });
}
```

```python tab="Python"
from functions.api import Authorization, Double, Resources, SecurityScope, function
from ontology_sdk import FoundryClient


@function(
    scope=SecurityScope(
        authorization=Authorization(
            max=["commercialData"],
        ),
        resources=Resources(
            queries=["getPrice"],
        ),
    )
)
def quote_order(order_id: str) -> Double:
    return FoundryClient().ontology.queries.get_price(order_id=order_id)
```

如果调用函数声明的最高授权不包括 `commercialData`，则令牌创建失败。

这一上限也适用于同一个示例。如果 `getPrice` 声明的最高授权仅为 `commercialData`，则同时声明了 `commercialData` 和 `personalData` 的函数无法调用 `getPrice`。要解决此问题，请从调用函数的最高授权中移除 `personalData`，或者将 `personalData` 添加到 `getPrice` 的最高授权中。

操作类型也可以要求标记。配置了授权的操作类型要求调用方必须以完全相同的授权运行。应用此类操作的函数必须以匹配的授权运行。如果执行过程不满足操作的授权约束，令牌创建将失败。缺少必需标记会导致 `inputMinimumAuthorization` 违规；超出允许的授权范围会导致 `inputMaximumAuthorization` 违规。

## 支持的能力和限制

限定范围模式支持直接读取已声明的数据集以及执行已声明的操作。它还支持 [资源](#resources) 中列出的其他资源类型。

支持的操作取决于资源类型。声明数据集、流或媒体集目前仅提供读取访问权限，并不会授予对该资源的任意写入权限。

限定范围模式目前存在以下限制：

* **已部署函数：** 限定范围模式不支持已部署函数。请改用无服务器执行。
* **有状态函数依赖项：** 限定范围函数不能直接或间接依赖有状态函数。例如，如果某个函数调用了另一个函数，而后者最终调用了有状态函数，则该函数不兼容。
* **流式函数执行：** 限定范围函数不能在流式模式下执行。流式请求将失败并返回 `StreamingFunctionsUnsupported` 错误。
* **任意平台 API 访问：** API 操作必须既受限定范围函数支持，也必须获调用方允许。

有状态函数可以在多次执行之间保留数据。限制某次执行所使用的令牌，并不能隔离先前执行所保留的数据。

操作执行仍会强制执行该操作的权限和提交要求。

## 排查限定范围函数问题

限定范围函数可能在三个阶段失败：发布函数时、Foundry 创建执行令牌时，或者令牌创建完成且函数开始运行之后。

### 发布失败

发布函数时，Foundry 会对照 `resources.json` 检查范围声明：

| 原因 | 修复方法 |
| --- | --- |
| 函数未声明作用域或选择了默认资源，但 `resources.json` 未声明 `defaultResources` | 配置仓库的默认资源，或声明显式作用域。 |
| 未找到资源或标记别名 | 将资源或标记导入仓库，并完全按 `resources.json` 中显示的形式使用别名。 |
| 别名匹配多个资源或标记 | 在 `resources.json` 中为这些条目设置不同的别名，并更新声明。 |
| 作用域声明了作用域模式不支持的操作，例如写入数据集 | 从 **资源导入** 面板中该资源的已导入操作里移除该操作。要修改数据，请应用已声明的操作。 |
| 导入资源时未包含作用域模式要求的操作 | 在 **资源导入** 面板中，将所需操作添加到该资源的已导入操作里。 |
| Python 作用域使用了 `Authorization(read=...)` | 改用 `Authorization(max=...)`。 |
| TypeScript v2 作用域同时声明了 `read` 和 `max`，或声明了不受支持的授权字段 | 仅声明 `max`。`read` 已弃用。 |

发布过程不会检查标记或项目导入。这些检查会在 Foundry 创建执行令牌时运行；请参阅[创建令牌时失败](#token-creation-fails)。

### 创建令牌时失败

在创建令牌之前，Foundry 会将声明的作用域与函数的依赖项及其标记进行核对，并检查调用方是否拥有相应访问权限。失败的最常见原因是缺少标记：作用域中资源上的每个标记都必须得到已声明的最高授权（如果有）的允许，并且调用方必须能够访问。

错误会列出每项违规，并指明相关的资源、依赖项或标记。

| 原因 | 修复方法 |
| --- | --- |
| 作用域中的某个资源包含最高授权不允许的标记 | 将该标记添加到最高授权中，或省略 `max`。例如，如果将 `pricingData` 添加到作用域，并且它带有 `commercialData` 标记，那么在最高授权包含 `commercialData` 之前，创建令牌都会失败。对于被调用函数所读取资源上的标记，同样适用此规则。如果该标记已经获得允许，则说明调用方无权访问；请参阅最后一行。 |
| 调用函数的最高授权不包含操作所要求的标记 | 将缺失的标记添加到调用函数的最高授权中，或省略 `max`。 |
| 调用函数运行时带有标记，而被调用函数或操作的最高授权不包含该标记 | 从调用函数中排除该标记，方法是将其从最高授权中移除，或移除需要该标记的已声明资源；也可以将该标记添加到被调用函数或操作的最高授权中。即使调用函数未声明 `max`，标记也可能来自已声明的资源。 |
| 作用域中的某个资源未导入仓库的项目 | 将错误中指明的资源作为项目引用，添加到错误中指明的项目。 |
| 某个依赖项要求使用有状态执行 | 移除该依赖项，包括对它的任何间接调用。 |
| 调用方无权访问作用域中的某个资源，或无权访问已声明资源或依赖项所要求的某个标记 | 申请对该资源或标记的访问权限。函数的访问权限绝不会超过其调用方，因此更改作用域不会授予调用方额外权限。 |

### 创建令牌后执行失败

令牌创建成功只能证明作用域已通过验证，并不能证明其涵盖代码访问的每个资源。请在函数的错误详情或执行跟踪中找到首个失败的 API 调用，然后将其与以下原因之一进行匹配：

| 原因 | 修复方法 |
| --- | --- |
| 代码访问了不在作用域内的资源 | 将该资源添加到作用域中。运行时将拒绝读取未声明的对象、数据集或其他资源。 |
| 代码读取的数据带有最高授权不允许的标记，或调用方无法访问该标记 | 将该标记添加到最高授权中，并声明保存该数据的资源；或者确认调用方可以访问该标记。 |
| 调用方没有执行该操作的权限 | 确认运行该函数的用户可以在该资源上执行该操作。 |
| 作用域模式未授予该操作 | 作用域模式授予对已声明的对象、链接、接口、数据集、媒体集和流的读取权限，允许函数运行已声明的模型、调用已声明的函数，并执行已声明的操作。任何其他写入操作（例如写入数据集）都会被拒绝。要修改数据，请执行已声明的操作。 |
| 应用程序调用的是旧版函数 | 更新调用该函数的应用程序，使其使用包含更新后作用域的版本。 |

更新作用域后，发布一个新版本，并更新调用该函数的应用程序以使用该版本。
