<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/derive-property-functions/
  原文标题: Documentation | Graphs > Derive properties using Functions
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 使用函数派生属性

[函数](/docs/foundry/functions/overview/)可用于在对象上创建**派生属性**。这些属性可以显示在对象视图中、显示在扩展节点标签中，以及用于在图层样式选项中为节点着色。

对于批处理派生属性，请使用符合以下条件的函数：

* 该方法已导出为函数（在 TypeScript v1 中使用 `@Function()` 装饰器，或在 TypeScript v2 中使用 `export default`）。
* 该方法是 `public`。
* 该方法返回一个从对象到值的映射（在 TypeScript v1 中为 `FunctionsMap<ObjectType, CustomType>`，在 TypeScript v2 中为 `Record<ObjectSpecifier<ObjectType>, CustomType>`）。
* 映射中的所有键都是对象。
* 映射中的所有值都是基元值，或是每个字段都包含基元值的自定义类型。
* 该方法已标记为可发布。
* 该方法处理对象集或对象列表（例如 `ExampleDataRoute[]` 或 `ObjectSet<ExampleDataRoute>`）。批处理可避免为每个对象单独调用函数；对于大型图，这可能会导致性能缓慢。

如果支持额外参数，请在函数输入控件中配置其值。你可以提供常量，或将兼容的输入绑定到[图参数](/docs/foundry/vertex/graphs-template/)。更改参数后，你就可以将同一套样式用于不同的输入值。对于大型图，请优先使用批处理函数，并使用具有代表性的对象数量测试性能。

以下示例使用仅包含对象输入的批处理函数：

```typescript tab="TypeScript v1"
import { Function, FunctionsMap, Double } from "@foundry/functions-api";
import { ExampleDataRoute } from "@foundry/ontology-api";

export class VertexDerivedPropertyFunctions {
    @Function()
    public async flightCancellationPercentage(
        routes: ExampleDataRoute[],
    ): Promise<FunctionsMap<ExampleDataRoute, Double>> {
        const routeMap = new FunctionsMap<ExampleDataRoute, Double>();

        const allFlights = await Promise.all(
            routes.map((route) => route.flights.allAsync()),
        );

        for (let i = 0; i < routes.length; i++) {
            const route = routes[i];
            const flights = allFlights[i];
            const cancelledFlights = flights.filter(
                (flight) => flight.cancelled,
            );
            const cancellationPercentage =
                (cancelledFlights.length / flights.length) * 100;
            routeMap.set(route, cancellationPercentage);
        }

        return routeMap;
    }
}
```

```typescript tab="TypeScript v2"
import { ObjectSet, ObjectSpecifier } from "@osdk/client";
import { Double } from "@osdk/functions";
import { ExampleDataRoute } from "@ontology/sdk";

export default async function flightCancellationPercentage(
    routes: ObjectSet<ExampleDataRoute>,
): Promise<Record<ObjectSpecifier<ExampleDataRoute>, Double>> {
    const routeMap: Record<ObjectSpecifier<ExampleDataRoute>, Double> = {};

    for await (const route of routes.asyncIter()) {
        const flights = await Array.fromAsync(route.$link.flights.asyncIter());
        const cancelledFlights = flights.filter((flight) => flight.cancelled);
        const cancellationPercentage =
            (cancelledFlights.length / flights.length) * 100;
        routeMap[route.$objectSpecifier] = cancellationPercentage;
    }

    return routeMap;
}
```
