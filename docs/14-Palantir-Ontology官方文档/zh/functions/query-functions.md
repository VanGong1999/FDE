<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/query-functions/
  原文标题: Documentation | Language-agnostic features > Publish and call query functions through API gateway
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 查询

查询是函数的只读子集，可选择通过 [API 网关](/docs/foundry/api/general/overview/introduction/) 暴露。查询不能产生任何副作用，例如修改本体或改变外部系统。如果需要通过 API 网关使用这些额外的编辑能力，应使用[操作](/docs/foundry/api/ontology-resources/actions/apply-action/)。

## 查询装饰器

使用以下语法定义查询函数。

```typescript tab="TypeScript v1"
import { Query } from "@foundry/functions-api";

@Query({ apiName: "myTypeScriptV1Function" })
```

```typescript tab="TypeScript v2"
// Export a config object with an apiName parameter from the file containing the function
export const config = {
    apiName: "myTypeScriptV2Function"
};
```

```python tab="Python"
from functions.api import function

@function(api_name="myPythonFunction")
```

对于 Python 和 TypeScript v1 函数，该装饰器接受类型为 `string` 的 API 名称参数，该参数为定义 API 名称所必需。使用 TypeScript v1 时，如果未定义 `apiName` 参数，查询的行为将与现有的 [`@Function` 装饰器](/docs/foundry/functions/decorators/) 类似。对应的 Python 语法为 `api_name`。

### 示例：API 命名查询

下面的示例演示如何通过 [API 网关](/docs/foundry/api/general/overview/introduction/) 暴露查询：

```typescript tab="TypeScript v1"
import { Query, Double } from "@foundry/functions-api";
import { Objects, Aircraft } from "@foundry/ontology-api";

export class PublishedQueries {
    @Query({ apiName: "getReschedulableAircraftCount" })
    public async countAircraftTakingOffAfter(minimumTimeInMinutes: Double): Promise<Double> {
        const aircraftCount = await Objects.search().aircraft()
                 .filter(aircraft => aircraft.timeUntilNextFlight.range().gt(minimumTimeInMinutes))
                 .count();

        return aircraftCount!;
    }
}
```

```typescript tab="TypeScript v2"
import { Client } from "@osdk/client";
import { Double } from "@osdk/functions";
import { Aircraft } from "@ontology/sdk";

export const config = {
    apiName: "getReschedulableAircraftCount"
};

async function countAircraftTakingOffAfter(client: Client, minimumTimeInMinutes: Double): Promise<Double> {
    const { $count } = await client(Aircraft).where({
        timeUntilNextFlight: {
            $gt: minimumTimeInMinutes
        }
    }).aggregate({ $select: { $count: "unordered" } })

    return $count;
}

export default countAircraftTakingOffAfter;

```

```python tab="Python"
from functions.api import Double, function
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Aircraft

@function(api_name="getReschedulableAircraftCount")
def count_aircraft_taking_off_after(minimum_time_in_minutes: Double) -> Double:
    client = FoundryClient()
    aircraft_count = client.ontology.objects.Aircraft.where(
        Aircraft.object_type.time_until_next_flight > minimum_time_in_minutes
    ).count().compute()

    return aircraft_count
```

## API 名称验证

查询的 `apiName` 必须是满足以下要求的字符串：

* 位于 `lowerCamelCase` 中。
* 少于 100 个字符。
* 不得以数字开头。
* 在导入存储库的所有本体中保持唯一。
  * 如果 `apiName` 不唯一，[标记过程](/docs/foundry/functions/getting-started/#publish-your-functions) 将失败，需要更改名称。

此外，包含 API 命名查询的存储库必须至少从一个本体导入实体。

## API 命名查询的版本与更新

API 命名查询将始终使用已发布查询的**最新标记版本**，并且不会采用与其他 Foundry 函数相同的语义化版本管理范式。

若要解除 API 名称与查询的关联，并在 API 网关中中断这种关联，您必须从查询装饰器中移除 API 名称，并在存储库中发布新的标签。

:::callout{theme="warning"}
在装饰器中更改 API 名称并发布新标签将导致使用方中断。系统仅支持查询的最新发布版本。 <br><br>
若要让使用方能够自行选择升级时机且不产生破坏性更改，您可以支持同一 API 名称的多个版本。为此，您必须在存储库中复制查询代码，并为其指定不同的 API 名称，例如 `getReschedulableAircraftCountV2`。
:::

## 搜索和查看查询

与其他函数一样，您可以在 [本体管理器](/docs/foundry/ontology-manager/overview/) 中搜索和管理查询。您可以按查询名称或 API 名称进行搜索。在上面的[示例](#example-api-named-query)中，`getReschedulableAircraftCount` 是 API 名称，`countAircraftTakingOffAfter` 是查询名称。


:::callout{theme="warning"}
使用 TypeScript v1 函数时，您可能需要更新存储库中的 `functions.json` 文件才能启用查询，方法是将 `enableQueries` 属性设置为 true：<br><br>

```typescript tab="TypeScript v1"
{
  "enableQueries": true
}
```
:::

## 调用查询函数

发布 TypeScript 或 Python 查询函数后，导航到要使用该函数的代码存储库，并通过 [**资源导入**侧边栏](/docs/foundry/functions/resource-imports-sidebar/) 导入该函数。

随后即可在使用该函数的存储库中调用它。例如：

```typescript tab="TypeScript v1"
import { Queries } from "@foundry/ontology-api";

export class MyFunctions {
    @Function()
    public callQueryFunction(): Promise<Double> {
        return Queries.getReschedulableAircraftCount(10);
    }
}
```

```typescript tab="TypeScript v2"
import { Client } from "@osdk/client";
import { Double } from "@osdk/functions";
import { getReschedulableAircraftCount } from "@ontology/sdk";

async function callQueryFunction(client: Client): Promise<Double> {
    return client(getReschedulableAircraftCount).executeFunction({ timeUntilNextFlight: 10 });
}

export default callQueryFunction;
```

```python tab="Python"
from functions.api import Double, function
from ontology_sdk import FoundryClient

@function
def call_query_function() -> Double:
    return FoundryClient().ontology.queries.get_reschedulable_aircraft_count(
        time_until_next_flight=Double(10)
    )
```

对于 TypeScript v1 函数，Foundry 必须了解您在已发布函数中调用了哪些查询函数和语言模型方法。我们会自动执行静态分析，尝试检测调用了哪些查询。不过，该静态分析有时可能会遗漏某些调用，导致运行时错误，并提示您添加 `@Uses` 装饰器。该装饰器用于补充自动检测到的查询使用信息。请在同一个 `queries` 数组中列出语言模型方法。

以下示例演示了 `@Uses` 装饰器的用法：

```typescript tab="TypeScript v1"
import { Uses } from "@foundry/functions-api";
import { Queries } from "@foundry/ontology-api";

export class MyFunctions {
    @Uses({ queries: [Queries.getReschedulableAircraftCount] })
    @Function()
    public callQueryFunction(): Promise<Double> {
        return Queries.getReschedulableAircraftCount(10);
    }
}
```
