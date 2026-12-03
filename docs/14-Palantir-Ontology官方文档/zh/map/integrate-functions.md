<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/integrate-functions/
  原文标题: Documentation | Integrate data for the map > Functions for the map
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 基于函数的样式设置

[函数](/docs/foundry/functions/overview/)可用于地图中，为对象生成动态值。这些值可以显示在**选择**面板中，也可以通过[基于值的样式设置](/docs/foundry/map/visualize-objects/#value-based-styling)应用于地图上的对象着色。

## 定义用于样式设置的函数

函数必须满足以下条件，才能在地图的样式设置中使用：

* 必须仅接收一个参数，该参数必须是数组或对象集。
* 必须返回一个映射，其中键为输入参数中的对象，值为字符串或数值类型。
  * 在 [TypeScript v1](/docs/foundry/functions/typescript-v1-getting-started/)] 中，使用 `FunctionsMap` 返回该映射。
  * 在 [TypeScript v2](/docs/foundry/functions/typescript-v2-getting-started/)] 中，使用 `Record`，并以 `ObjectSpecifier` 作为键来返回该映射。

例如：

```typescript tab="TypeScript v1"
import { Function, FunctionsMap, Double } from "@foundry/functions-api";
import { ExampleDataRoute } from "@foundry/ontology-api";

export class DerivedPropertyFunctions {
    @Function()
    public async flightCancellationPercentage(routes: ExampleDataRoute[]): Promise<FunctionsMap<ExampleDataRoute, Double>> {
        const routeMap = new FunctionsMap<ExampleDataRoute, Double>();

        const allFlights = await Promise.all(routes.map(route => route.flights.allAsync()));

        for (let i = 0; i < routes.length; i++) {
            const route = routes[i];
            const flights = allFlights[i];
            const cancelledFlights = flights.filter(flight => flight.cancelled);
            const cancellationPercentage = (cancelledFlights.length / flights.length) * 100;
            routeMap.set(route, cancellationPercentage);
        }

        return routeMap;
    }
}
```

```typescript tab="TypeScript v2"
import { ObjectSpecifier, Osdk } from "@osdk/client";
import { Double } from "@osdk/functions";
import { ExampleDataRoute } from "@ontology/sdk";

async function flightCancellationPercentage(routes: Osdk.Instance<ExampleDataRoute>[]): Promise<Record<ObjectSpecifier<ExampleDataRoute>, Double>> {
    const routeMap: Record<ObjectSpecifier<ExampleDataRoute>, Double> = {};

    const allFlights = await Promise.all(routes.map(route => route.flights.allAsync()));

    for (let i = 0; i < routes.length; i++) {
        const route = routes[i];
        const flights = allFlights[i];
        const cancelledFlights = flights.filter(flight => flight.cancelled);
        const cancellationPercentage = (cancelledFlights.length / flights.length) * 100;
        routeMap[route.$objectSpecifier] = cancellationPercentage;
    }

    return routeMap;
}

export default flightCancellationPercentage;
```

:::callout{theme="warning"}
地图应用会批量将对象传递给函数，并要求为该批次中的所有对象返回值。在第一次调用函数时，不会将某个图层中的所有对象都作为第一个参数传入。无论对象如何分批，函数都应产生一致的结果。这意味着，对于任何给定对象，无论同一批次中包含哪些对象，函数都应返回相同的值。
:::

## 向函数传递额外参数

在 Workshop（低代码应用构建器）地图组件中使用函数进行样式设置时，除主要的对象输入外，函数还可以接受其他参数。

使用额外参数时，第一个参数仍始终指定需要计算并返回值的对象。组件会自动为第一个参数提供值，但只会显示额外参数。通过选择变量，您可以在组件配置中为额外参数指定值。
