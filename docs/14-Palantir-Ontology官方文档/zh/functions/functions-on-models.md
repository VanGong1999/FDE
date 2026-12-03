<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/functions-on-models/
  原文标题: Documentation | Models > Functions on models
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 模型函数

您可以使用函数在 Palantir 本体（Ontology）的上下文中部署模型，这些函数会在运行时调用模型。模型函数是围绕实时模型部署自动生成的包装器，可以导入函数存储库并从代码中调用。这样，您就可以围绕模型预测结果添加自定义业务逻辑、将模型与本体对象集成，或编排多次模型调用。

## 概述

模型函数可以从两种类型的部署中发布：

* **[直接模型部署](/docs/foundry/manage-models/create-a-model-deployment/)：** 直接从模型页面发布。
* **[建模目标实时部署](/docs/foundry/manage-models/set-up-live/)：** 在建模目标的部署详情页面发布。

两种方式都会创建一个函数，该函数具有与模型相同的输入和输出 API。有关函数行为、版本升级和配置选项的详细信息，请参阅[模型函数开发者指南](/docs/foundry/model-integration/model-functions-guide/)。

模型函数在 TypeScript v1、TypeScript v2 和 Python 函数中均受完整支持。

## 在存储库中导入实时部署

为实时部署创建函数后，无论是在模型本身还是在建模目标中创建，都必须先将该函数导入特定存储库才能使用。在存储库左侧边栏的 **资源导入** 菜单中，选择 **添加** 和 **查询函数**。可以按发布时选择的函数名称搜索模型。如下文所述，Python 和 TypeScript v2 存储库仅支持绑定到本体的模型函数。

:::callout{theme="neutral"}
对于 TypeScript v1 存储库，还可以选择 **模型** 来导入模型函数，这在功能上等同于在 **查询函数** 下导入。 <br><br>
模型上的旧版函数如果使用建模目标中的 **API 名称** 卡片，而不是推荐的[模型发布对话框](/docs/foundry/manage-models/set-up-live/#publish-function)，仍可在 **建模目标** 部分下导入，但正在逐步停用。
:::

## 本体绑定函数或空间绑定函数

从 2026 年 2 月起，所有新模型函数都将绑定到某个本体。这是在 TypeScript v2 和 Python 函数中使用它们的前提条件，因为这些函数仅允许本体资源导入。在此日期之前，模型函数绑定到模型所在的[空间](/docs/foundry/security/orgs-and-spaces/)。TypeScript v1 允许导入这两类模型函数，但其导入和使用语义略有不同，如[下文所述](#if-the-function-is-registered-to-an-ontology)。

要检查函数是否绑定到本体，请导航至相应模型：未绑定到本体的模型函数会提示可以迁移。[详细了解如何将函数迁移为本体绑定函数](#migrating-model-functions-to-ontology-bound-functions)。

:::callout{theme="warning"}
Marketplace 会跟踪导入存储库的模型函数。您可以将受支持的模型函数与其对应的模型和直接部署打包在一起，也可以将其配置为输入项，供用户在安装时选择。对于未导入模型函数而直接通过 Platform SDK 查询的模型函数，Marketplace 不会跟踪。
:::

## 从 Python 或 TypeScript v2 函数调用模型函数

为实时部署创建函数后，必须先将其导入特定存储库才能使用。之后便可像[任何查询函数一样进行查询](/docs/foundry/functions/query-functions/#call-a-query-function)。

### 示例代码：Python

```python
from functions.api import function, Double
from foundry_sdk_runtime import AllowBetaFeatures
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Flight


@function(beta=True)
def predict_flight_delays(flight: Flight) -> Double:
    # Prepare the input to match the model function's API.
    model_output = FoundryClient().ontology.queries.flight_model_deployment(
        df_in=[
            {
                "lastArrivalTime": flight.last_arrival_time,
                "lastExpectedArrivalTime": flight.last_expected_arrival_time,
            },
        ]
    )
    return model_output.df_out[0].prediction
```

### 示例代码：TypeScript v2

```typescript
import { Client } from "@osdk/client";
import { Double } from "@osdk/functions";
import { flightModelDeployment, Flight } from "@ontology/sdk";

async function predictFlightDelays(client: Client, flight: Flight): Promise<Double> {
    // Prepare the input to match the model function's API.
    const modelOutput = await client(flightModelDeployment).executeFunction({
        "df_in": [
            {
                "lastArrivalTime": flight.lastArrivalTime,
                "lastExpectedArrivalTime": flight.lastExpectedArrivalTime,
            },
        ]
    });
    return modelOutput.df_out[0].prediction;
}

export default predictFlightDelays;
```

## 编写基于模型的 TypeScript v1 函数

### 如果模型函数已注册到空间

首先需要导入该函数：

```typescript
// If the model function is tied to a space and not to an ontology,
// copy the import snippet from the Resource imports sidebar.
```

然后，编写一个函数，用于接收航班、为模型准备数据，并解析模型执行结果。模型作为一个异步函数导入，该函数遵循[模型的输入和输出规范或 API](/docs/foundry/integrate-models/model-adapter-api/)。这样，TypeScript 就能在编译时确保向模型部署发送并从模型部署接收正确的数据结构。

如果模型的 API 恰好声明了一个表格输入和一个表格输出，那么关联函数将接受单个 TypeScript 对象，其属性与输入中指定的列相对应，前提是已启用[**启用按行处理**选项](/docs/foundry/model-integration/model-functions-guide/#row-wise-publishing)（默认情况下启用）。声明了任何其他输入或输出的模型 API 均不支持按行处理。下面的 `predictFlightDelaysRowWise` 函数展示了这种模式。或者，可以考虑[在模型 API 中直接使用 Object 或 ObjectSet](/docs/foundry/integrate-models/model-adapter-reference/#for-object-inputs)，以便在函数中将模型与对象结合使用。

下面的 `predictFlightDelays` 函数返回一个[`FunctionsMap`](/docs/foundry/functions/types-reference/#map)，这是 TypeScript v1 中用于返回以对象或标量值为键的映射的类型。在本例中，它将每个 `Flight` 对象映射到其预测延误值。

```typescript
import { Function, Double, FunctionsMap } from "@foundry/functions-api";
import { Flight } from "@foundry/ontology-api";

@Function()
public async predictFlightDelaysRowWise(flight: Flight): Promise<Double> {
    // Prepare the input to match the model function's API.
    // This model function expects a single flight.
    // If you'd like to process multiple flights at a time,
    // publish a new model function version with row-wise processing disabled.

    // Note you can also use an Object directly in the model API
    // to avoid tedious mapping between a model API and an object type's properties.
    const modelInput = {
        "lastArrivalTime": flight.lastArrivalTime,
        "lastExpectedArrivalTime": flight.lastExpectedArrivalTime,
    };
    // Call the Live deployment.
    const modelOutput = await FlightModelDeploymentRowWise(modelInput);
    return modelOutput.prediction;
}

@Function()
public async predictFlightDelays(flights: Flight): Promise<FunctionsMap<Flight, Double>> {
    let functionsMap = new FunctionsMap();
    // Prepare the input to match the model function's API,
    // for the case where row-wise processing is not enabled.

    // Note you can also use an ObjectSet directly in the model API
    // to avoid tedious mapping between a model API and an object type's properties.
    const dfIn = flights.map(flight => ({
        "lastArrivalTime": flight.lastArrivalTime,
        "lastExpectedArrivalTime": flight.lastExpectedArrivalTime,
    }));
    // Call the Live deployment.
    const modelOutput = await FlightModelDeployment(
        {"df_in": dfIn}
    );
    for (let i = 0; i < flights.length; i++) {
        functionsMap.set(flights[i], modelOutput.df_out[i].prediction);
    }
    return functionsMap;
}
```

请注意，上述示例假定使用以下 Model API：

```python
import palantir_models as pm


class ExampleModelAdapter(pm.ModelAdapter):
    ...

    @classmethod
    def api(cls):
        inputs = {
            "df_in": pm.Pandas(columns=[("lastArrivalTime", datetime.datetime), ("lastExpectedArrivalTime", datetime.datetime)])
        }
        outputs = {
            "df_out": pm.Pandas(columns=[("prediction", float)])
        }
        return inputs, outputs
    ...

```

### 如果将函数注册到本体

在这种情况下，需要按照下方代码片段中的注释所示，同时更新导入语法和查询语法：

```typescript
import { Function, Double } from "@foundry/functions-api";
// Add the Queries import to use an ontology-bound model function
import { Queries, Flight } from "@foundry/ontology-api";

export class MyFunctions {
    @Function()
    public async predictFlightDelays(flight: Flight): Promise<Double> {
        // Call your model by API Name from Queries
        const modelOutput = await Queries.flightModelDeployment({
            "df_in": [
                {
                    "lastArrivalTime": flight.lastArrivalTime,
                    "lastExpectedArrivalTime": flight.lastExpectedArrivalTime,
                },
            ]
        });
        return modelOutput.df_out[0].prediction;
    }
}
```

### 将模型函数迁移为本体绑定函数

当您从用户界面将空间绑定模型函数迁移为本体绑定函数时，使用该模型的 TypeScript v1 函数现有已发布版本仍可继续使用。但是，导入语法将不再被识别，这意味着使用该模型函数的存储库将无法再预览新版本，也无法再为新版本创建标记。

迁移后，要更新 TypeScript v1 函数：

1. 打开您的代码仓库并选择 **资源导入** 侧边栏。
2. 通过将 resources.json 文件更新为新版本，选择新建的模型函数版本。
3. 按照上文所述更新函数代码以使用查询函数语法，或者参阅有关[调用查询函数](/docs/foundry/functions/query-functions/#call-a-query-function)的专门文档，了解更多详细信息。

:::callout{theme="warning"}
通过 [Foundry Platform SDK](/docs/foundry/dev-toolchain/overview/#platform-sdks)] 和 [Functions.Query ↗](https://github.com/palantir/foundry-platform-python/blob/develop/docs/v2/Functions/Query.md)] 方法直接使用模型函数将在迁移后立即失效。之所以如此，是因为这种使用方式通过 API 名称引用该函数，而该 API 名称的迁移会一次性在所有模型函数版本中全局执行。要修复这些调用方，请在迁移后将其 API 名称更新为新值。
:::

## 性能注意事项

模型作为函数运行时的一部分执行，因此所有标准[限制](/docs/foundry/functions/manage-functions/#enforced-limits)]均适用。
如果您的函数为某个操作提供支持，则生成的编辑数量还有[进一步的限制](/docs/foundry/action-types/scale-property-limits/#edit-limits)]。

对线上部署的调用会通过网络发送模型输入和输出数据，上限为 50 MB。此网络传输时间计入函数的[配置时间限制](/docs/foundry/functions/manage-functions/#time-limit)]。如需延长函数超时时间，请联系 Palantir 支持团队。
