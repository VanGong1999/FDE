<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/marketplace-functions/
  原文标题: Documentation | Function management > Functions in Marketplace
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# Marketplace 中的函数

您可以使用 [Foundry DevOps](/docs/foundry/devops/overview/) 将函数纳入 [Marketplace 产品](/docs/foundry/devops/core-concepts/#product)，供其他用户安装和复用。

## 向产品添加函数

要将函数添加到产品，请[创建产品](/docs/foundry/foundry-devops/create-products/)]。然后，按如下所示添加函数输出。


系统会提示您选择一个函数及其版本。


### 包含模型函数

您可以对以模型默认分支上的直接部署为支撑的模型函数进行打包。将该函数添加为输出会包含对其模型版本和实时部署的依赖。您还可以在打包模型时，通过选择 **打包实时部署** 下的 **是**，自动包含该函数。

安装后的函数使用目标环境中的模型和部署。该部署必须处于运行状态，函数才能处理推理请求。有关打包要求、版本选择和升级行为，请参阅 [Marketplace 中的模型函数](/docs/foundry/model-integration/marketplace-models/#model-functions)]。有关启动选项，请参阅[实时部署安装](/docs/foundry/model-integration/marketplace-models/#install-and-start-a-live-deployment)]。

### 为代码仓库包含源代码

打包在代码仓库中创作的函数时，作为支撑的仓库将自动作为额外出输出包含在产品中。虽然您可以选择在打包代码仓库时包含其源代码，但对于并非要在[引导模式](/docs/foundry/foundry-devops/create-products/#installation-mode)]下安装的产品，我们通常不建议包含源代码。这是因为，通过 Marketplace 安装的函数成功执行并不需要其支撑的源代码。此外，代码仓库并不保证能够开箱即用地完成编译或构建。

如果您希望在安装后对函数进行更改（例如修复缺陷或扩展功能），我们建议先对原始函数进行这些更改，发布 Marketplace 产品的新版本，然后升级安装。如果您不拥有已安装的产品，应向其维护者提交缺陷报告或功能请求。

### 扩展函数执行要求

使用扩展执行能力的函数在 Marketplace 安装方面还有额外要求。这些能力包括在函数内部调用[操作](/docs/foundry/action-types/overview/)]，以及获取有效期延长（TTL）的认证令牌。安装前，管理员必须将目标项目添加到 [Control Panel](/docs/foundry/administration/control-panel/)] 中 **函数设置** 下的 **扩展函数执行** 允许列表。

有关允许列表的配置说明，请参阅[函数设置](/docs/foundry/functions/functions-settings/)]。

## 版本与 API 名称解析

通过 Marketplace 安装函数时，其版本和 API 名称有两种解析方式：去重模式和稳定模式。

### 去重模式

这是通过 Marketplace 安装函数时，解析函数版本和 API 名称的历史默认行为。

在去重模式下，函数版本按以下方式解析：

* 当某次安装首次创建函数时，其第一个版本发布为 `0.1.0`。
* 在后续安装（如升级）时，函数将以当前最新版本递增一个次版本号后的版本发布。例如，如果已安装函数的最新版本为 `1.1.0`，则下一次安装将发布为 `1.2.0`。

:::callout{theme="warning"}
[函数版本](/docs/foundry/functions/functions-versioning/)]是不可变的。换言之，一旦函数的某个版本发布，就无法对其进行修改或覆盖。
:::

之所以需要去重，是因为[函数 API 名称](/docs/foundry/functions/query-functions/#api-name-validations)]在每个本体中必须唯一：如果某个本体中已存在 API 名称为 `myFunction` 的函数，则该本体中的任何其他函数都不能使用相同的 API 名称。

函数 API 名称的解析方式如下：

* 如果 API 名称已绑定到当前环境本体中的另一个函数，则系统会通过在 API 名称后追加递增的整数后缀来进行去重。例如，如果 API 名称 `myFunction` 已被占用，该函数将使用 API 名称 `myFunction1` 安装。如果该 API 名称也已被占用，则将使用 API 名称 `myFunction2` 安装，依此类推。
* 一旦已安装函数确定了 API 名称，该函数在后续安装（例如升级）过程中都会保留该 API 名称。

### 稳定模式

:::callout{theme="neutral" title="测试版"}
稳定模式仍处于[测试版](/docs/foundry/platform-overview/development-life-cycle/)]开发阶段，您的环境可能尚不支持此功能。功能可能会在开发期间发生变化。请联系 Palantir Support，为您的环境启用此功能。
:::

版本和 API 名称是函数 API 不可分割的一部分。因此，在通过 Marketplace 打包和安装函数时，通常都应保留版本和 API 名称。尤其是在与静态引用函数依赖项的上游应用一同安装函数时，这一点尤为重要，例如 [Developer Console 应用](/docs/foundry/developer-console/marketplace-installation/)]。

稳定模式不支持[计算模块函数](/docs/foundry/compute-modules/functions/)]，因为这些函数在 Foundry 中采用独立的版本控制机制。

在稳定模式下，函数版本的解析方式如下：

* 安装的函数始终按其打包时的版本发布。
* 如果安装的函数所用版本已经存在，将创建一个全新的函数；旧函数会被隐藏，其 API 名称也会被移除。

:::callout{theme="warning"}
通过创建新函数来解决版本冲突会影响上游应用。如果上游应用属于同一环境，系统会自动将其更新为引用新函数。否则，您需要手动更新该应用。
:::

函数 API 名称的解析方式如下：

* 安装的函数始终使用其打包时的 API 名称发布。
* 如果 API 名称已被另一个函数占用，安装时将发生错误。要解决此冲突，您必须删除现有函数或更改其 API 名称。

## 已部署函数

函数要么以无服务器执行模式运行，要么被[部署](/docs/foundry/functions/functions-deployed/)]到长期运行的容器中。Marketplace 会将函数仓库的执行模式与函数本身一同打包，因此，安装后的函数会以其在打包环境中的相同方式运行。

### Marketplace 如何打包函数执行模式

函数执行模式按仓库配置；Marketplace 会为所有由同一部署支持的函数打包该执行模式配置，且只打包*一次*。

对于处于已部署模式的仓库，Marketplace 会捕获环境变量、资源请求与限制、扩缩容限制，以及其他关键的部署配置详细信息。

Marketplace 不会将容器映像打包为固定值。相反，容器映像会在安装期间根据所安装函数的版本进行解析，因此，安装后的部署实例始终运行已安装函数对应的容器映像。

要对仓库处于部署模式的函数进行打包，该仓库必须已有部署，并且该部署必须正在运行你准备打包的函数版本。否则，打包将失败。要解决此问题，请启动或更新该部署，使其运行你准备打包的版本，或者将仓库切换为无服务器执行。

### Marketplace 在安装期间如何应用配置

安装或升级产品时，Marketplace 会将打包的执行模式和部署配置应用到目标环境。这相当于解锁安装并手动配置执行方式，使其与打包产品时所在的环境保持一致。

如果打包模式为*部署*模式，Marketplace 会为已安装的仓库创建部署（如果尚不存在），将打包的部署配置应用到该部署，并启动部署。

如果打包模式为*无服务器*模式，Marketplace 会将已安装的仓库设置为无服务器执行。如果该仓库已有部署，Marketplace 将停止安装。

并非所有注册类型都支持无服务器函数。如果产品以无服务器模式打包函数，但目标环境不支持无服务器执行，则该函数会改为以部署模式安装。发生这种情况时，Marketplace 会使用默认配置创建并启动部署。这可确保已安装的函数能够作为部署函数运行。

:::callout{theme="warning" title="计算成本"}
只要部署仍在运行，部署函数就会产生计算成本，而无服务器函数仅在执行时产生成本。因此，如果目标环境不支持无服务器执行，导致无服务器函数以部署模式安装，该函数就会产生长期运行部署所需的计算成本。
:::

### Marketplace 中部署函数的限制

Marketplace 中的部署函数具有以下限制。

#### 一次只能部署一个函数版本

一个部署仅运行函数的一个版本。升级包含部署函数的 Marketplace 产品时，该函数会以新版本重新发布，并且新版本会自动部署，取代之前部署的版本。

正在升级的安装范围之外的产品不会随此次升级更新。这包括外部产品，以及既未包含在 Marketplace 产品中，也不属于[关联产品](/docs/foundry/foundry-devops/linked-products/)的产品。如果这些产品引用了部署函数的特定版本，该引用仍会指向旧版本。由于一次只能部署函数的一个版本，任何对函数旧版本的引用都将返回错误。

为避免此问题，你必须：

* 将部署函数的使用方打包在同一产品或[关联产品](/docs/foundry/foundry-devops/linked-products/)中，使其随函数一同升级。
* 尽可能使用无服务器执行。无服务器函数可以按需执行函数的不同版本，因此升级不会使对早期版本的引用失效。

#### 升级期间部署会重启

对承载部署函数的长期运行容器所做的某些更改（例如，更新为其配置的源代码），无法在容器运行时应用。因此，每次作为 Marketplace 产品升级的一部分升级部署时，该部署都可能会停止并重新启动，这意味着函数可能会出现停机。

## 静态函数输入

:::callout{theme="warning"}
此功能仅支持 [TypeScript v1](/docs/foundry/functions/typescript-v1-getting-started/)。
:::

可以在安装时提供一个本地定义的函数，以修改函数行为的部分；该函数将覆盖随 Marketplace 产品一起交付的 `"静态"` 函数输入。为此，您可以使用 `@Static` 装饰器指定某个函数允许被覆盖。

```
import { Function, Static, Double } from "@foundry/functions-api";

export class MyFunctions {

    @Function()
    public async modifyNumberByStaticFoo(
        n: Double,
        @Static() staticFunctionInput: (num: Double) => Promise<Double> = this.defaultFoo
    ): Promise<Double> {
        return await staticFunctionInput(n);
    }

    private async defaultFoo(n: number) {
        return -n;
    }

}
```

打包函数时，所有静态输入都会在安装期间显示为函数输入。随后，安装者可以提供自己的函数逻辑，以覆盖默认行为。

:::callout{theme="warning"}
不支持在被覆盖的静态函数中调用[查询](/docs/foundry/functions/query-functions/)或[发起 API 调用](/docs/foundry/functions/api-calls/)。
:::

## 自定义别名

[自定义别名](/docs/foundry/functions/custom-aliases/)用于存储字符串值，例如配置参数、功能开关或特定于环境的设置。将带有自定义别名的函数添加到 Marketplace 产品后，这些别名会自动显示在 **输入** 下，作为可配置参数。安装者无需修改函数源代码，即可设置特定环境的值。

TypeScript v2 和 Python 函数均支持自定义别名。与[静态函数输入](#static-function-inputs)不同，自定义别名：

* 同时适用于 TypeScript v2 和 Python
* 允许安装者配置字符串值，而非函数逻辑
* 支持在 Marketplace 安装体验中使用描述和预设值

有关在函数中定义和使用自定义别名的详细信息，请参阅[自定义别名](/docs/foundry/functions/custom-aliases/)。

## 模型别名

您可以将通过[模型别名](/docs/foundry/functions/model-aliases/)引用语言模型的函数添加到 Marketplace 产品中。Marketplace 对这些别名施加了特定限制。

:::callout{theme="warning"}
模型别名无法在安装期间重新映射。如果别名引用的模型在目标环境中不可用，函数将无法在运行时解析该别名。
:::

与[自定义别名](#custom-aliases)（在安装期间显示为可配置参数）不同，Marketplace 会在运行时使用源代码仓库中配置的确切模型 RID 解析模型别名。请确保别名引用的模型在产品将要安装的每个目标环境中均可用。

## 已知问题

### Marketplace 函数中的接口输入

接受[接口](/docs/foundry/interfaces/interface-overview/)作为输入参数的函数，可能会在目标环境中抛出 `MarketplaceSdkObjectMappingNotFound` 错误。Marketplace 要求 SDK 绑定包含具体对象类型，而不能只包含接口。

如果函数声明了接口输入，而目标环境中包含实现该接口的具体类型的对象，SDK 将无法找到具体类型映射。随后，该函数会在运行时失败。

**变通方案：** 确保目标环境所使用的具体对象类型也存在于源环境中，然后将其显式包含在 Marketplace 打包版 SDK 中。这样会生成所需的映射，使函数能够解析并使用该对象类型。
