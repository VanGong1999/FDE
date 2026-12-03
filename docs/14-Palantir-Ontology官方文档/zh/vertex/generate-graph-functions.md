<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/generate-graph-functions/
  原文标题: Documentation | Graphs > Generate graphs using Functions
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 使用函数生成图

[Functions](/docs/foundry/functions/overview/) 可用于编写复杂的 **Search Around** 函数：从一个或多个对象出发，并返回结果图。这些函数可以通过 **Search Around** 工具栏菜单、右键菜单或[使用 URL 参数创建图时](/docs/foundry/vertex/generate-graph-apps/)执行。每个函数必须恰好有一个参数，该参数必须是本体对象类型或本体对象列表，并且函数必须具有返回类型 `IGraphSearchAroundResultV1`，具体如下所述。


通过工具栏或右键菜单使用时，函数还可以包含类型为 `Integer`、`Double`、`Float`、`string`、`boolean`、`Timestamp` 或 `Date` 的其他参数。运行这些 Search Around 时，系统会生成一个表单，供用户输入这些参数。


### Search Around 函数

**Search Around** 函数在一个 TypeScript 函数代码仓库中编写。有关更多信息，请参阅 [Functions 文档](/docs/foundry/functions/overview/)。

**Search Around** 函数必须声明返回类型 `IGraphSearchAroundResultV1` 或 `Promise<IGraphSearchAroundResultV1>`。Vertex 将根据返回类型的名称和结构发现 Search Around 函数，因此必须严格按如下方式声明：

```typescript
export interface IGraphSearchAroundResultV1 {
    directEdges?: IGraphSearchAroundResultDirectEdgeV1[];
    intermediateEdges?: IGraphSearchAroundResultIntermediateEdgeV1[];
    orphanObjectRids?: string[];
    objectRidsToGroup?: string[][];
    layout?: string;
}

export interface IGraphSearchAroundResultDirectEdgeV1 {
    sourceObjectRid: string;
    targetObjectRid: string;
    linkTypeRid?: string;
    label?: string;
    direction?: string;
}

export interface IGraphSearchAroundResultIntermediateEdgeV1 {
    sourceObjectRid: string;
    sourceToIntermediateLinkTypeRid?: string;
    intermediateObjectRid: string;
    intermediateToTargetLinkTypeRid?: string;
    targetObjectRid: string;
    label?: string;
    direction?: string;
}
```

* `directEdges` 将以边的形式直接表示在图上，连接两个对象。如果该边基于链接，则可以提供其在本体中找到的 `linkTypeRid`，以在此边上显示链接类型的显示名称，并让 Vertex 感知边的方向。
* `intermediateEdges` 允许你根据事件或其他中间对象在两个对象之间创建边。中间边将表示为两个对象之间的一条边，并将中间对象归组到该边中。如果同一对对象之间返回多条中间边，则所有中间对象都会归组到同一条边上。与直接边一样，如果所表示的关系基于一对链接（一条从源对象指向中间对象，另一条从中间对象指向目标对象），则可以提供这些链接类型 RID。只有当函数将该对象添加到图中时，Vertex 才会将对象归组到边上；因此，已经在图中的对象（包括作为函数输入传入的任何对象）仍会作为独立节点保留。
* `orphanObjectRids` 允许你返回响应中没有与其他对象建立任何链接的对象。参与 `directEdges` 或 `intermediateEdges` 中任一边的对象无需在此处返回。
* `objectRidsToGroup` 允许你通过返回一组数组，将多个对象归组到单个节点中，其中每个组都是对象 RID 的数组。注意：如果将同一个 RID 添加到多个组中，这些组将会合并。
* `label` 允许你为源对象与目标对象之间生成的功能链接指定自定义标签。
* `direction` 允许你修改由 Search Around 函数生成的功能链接的方向性。提供的值必须是 `NONE`、`FORWARD` 或 `REVERSE` 之一。如果省略，则默认为 `FORWARD`。因存在 `linkTypeRid` 而出现的链接不受 `direction` 影响。
* `layout` 允许你修改结果对象添加到图中时使用的布局。提供的值必须是 `auto`、`auto-grid`、`grid`、`linear-row`、`linear-column` 或 `circular` 之一。如果省略，则默认为层级布局。
  * 此选项仅在应用程序中直接执行 Search Around 时可用，从模板生成图时不可用。

## 提示与故障排除

* 为尽可能提高性能，所有代码都应尽量采用异步方式。
* Vertex 将使用函数的最新已发布版本。要发布你的 Function，需要为希望发布的分支/提交添加语义版本标签，例如 `1.0.0`。
* 你的仓库需要有权访问函数中要使用的所有本体对象和链接。可在 **Repository Settings** 的 **Ontology** 部分下进行配置。
* 如果对象类型及其支撑数据集定义在与仓库不同的项目中，则包含仓库的项目需要引用这些支撑数据集和对象类型。


## 参考示例：

以下示例包含两个 **Search Around** 函数。

第一个函数 `allFlights` 返回一条路线上的所有航班，并将其合并到机场之间的一条边上。例如，在路线“SAN -> FAT”上运行时，会生成以下结果：


第二个函数 `destinations` 允许用户选择距离，并返回距初始机场不超过指定飞行航段数的所有机场。例如，在机场“\[ADK] Adak + Adak Island, AK”上以 2 的距离运行时，会生成以下结果：


```typescript tab="TypeScript v1"
import { Function, Integer, OntologyObject } from "@foundry/functions-api"
import { ExampleDataAirport, ExampleDataRoute } from "@foundry/ontology-api";

export interface IGraphSearchAroundResultV1 {
    directEdges?: IGraphSearchAroundResultDirectEdgeV1[];
    intermediateEdges?: IGraphSearchAroundResultIntermediateEdgeV1[];
    orphanObjectRids?: string[];
    objectRidsToGroup?: string[][];
}

export interface IGraphSearchAroundResultDirectEdgeV1 {
    sourceObjectRid: string;
    targetObjectRid: string;
    linkTypeRid?: string;
}

export interface IGraphSearchAroundResultIntermediateEdgeV1 {
    sourceObjectRid: string;
    sourceToIntermediateLinkTypeRid?: string;
    intermediateObjectRid: string;
    intermediateToTargetLinkTypeRid?: string;
    targetObjectRid: string;
}

export class VertexSearchArounds {

    @Function()
    public async allFlights(routes: ExampleDataRoute[]): Promise<IGraphSearchAroundResultV1> {
        const flights = await Promise.all(routes.map(route => route.flights.allAsync());

        const intermediateEdges: IGraphSearchAroundResultIntermediateEdgeV1[] = [];

        for (let i = 0; i < routes.length; i++) {
            const route = routes[i];
            const flightBetweenOriginAndDestination = flights[i];

            const sourceObjectRid = route.departingAirport.get().rid!;
            const targetObjectRid = route.arrivingAirport.get().rid!;

            for (const flight of flightBetweenOriginAndDestination) {
                intermediateEdges.push({
                    sourceObjectRid,
                    intermediateObjectRid: flight.rid!,
                    targetObjectRid,
                });
            }
        }

        const result: IGraphSearchAroundResultV1 = {
            intermediateEdges,
        };
        return result;
    }

    @Function()
    public async destinations(airport: ExampleDataAirport, distance: Integer): Promise<IGraphSearchAroundResultV1> {
        let currentDistance = 0;
        let currentAirports = [airport];

        const directEdges: IGraphSearchAroundResultDirectEdgeV1[] = [];

        while (currentDistance < distance) {
            let nextAirports = new Set<ExampleDataAirport>();

            const routesByAirport = await Promise.all(currentAirports.map(airport => airport.routes.allAsync()));
            const destinationsByAirport = await Promise.all(
                routesByAirport.map(routes =>
                    Promise.all(routes.map(route => route.arrivingAirport.getAsync()))
                )
            );

            for (let i = 0; i < currentAirports.length; i++) {
                const airport = currentAirports[i];
                const destinations = destinationsByAirport[i];
                for (const destination of destinations) {
                    directEdges.push({
                        sourceObjectRid: airport.rid!,
                        targetObjectRid: destination!.rid!,
                    });
                }
                nextAirports.add(destination!);
            }

            currentAirports = Array.from(nextAirports);
            currentDistance++;
        }

        return { directEdges };
    }
}
```

```typescript tab="TypeScript v2"
import { ObjectSet, Osdk } from "@osdk/client";
import { Integer } from "@osdk/functions";
import { ExampleDataAirport, ExampleDataRoute } from "@ontology/sdk";

export interface IGraphSearchAroundResultV1 {
    directEdges?: IGraphSearchAroundResultDirectEdgeV1[];
    intermediateEdges?: IGraphSearchAroundResultIntermediateEdgeV1[];
    orphanObjectRids?: string[];
    objectRidsToGroup?: string[][];
}

export interface IGraphSearchAroundResultDirectEdgeV1 {
    sourceObjectRid: string;
    targetObjectRid: string;
    linkTypeRid?: string;
}

export interface IGraphSearchAroundResultIntermediateEdgeV1 {
    sourceObjectRid: string;
    sourceToIntermediateLinkTypeRid?: string;
    intermediateObjectRid: string;
    intermediateToTargetLinkTypeRid?: string;
    targetObjectRid: string;
}

export async function allFlights(
    routes: ObjectSet<ExampleDataRoute>,
): Promise<IGraphSearchAroundResultV1> {
    const intermediateEdges: IGraphSearchAroundResultIntermediateEdgeV1[] = [];

    for await (const route of routes.asyncIter()) {
        const [departure] = await Array.fromAsync(
            route.$link.departingAirport.asyncIter(),
        );
        const [arrival] = await Array.fromAsync(
            route.$link.arrivingAirport.asyncIter(),
        );
        if (!departure || !arrival) continue;

        for await (const flight of route.$link.flights.asyncIter()) {
            intermediateEdges.push({
                sourceObjectRid: departure.$rid!,
                intermediateObjectRid: flight.$rid!,
                targetObjectRid: arrival.$rid!,
            });
        }
    }

    return { intermediateEdges };
}

export default allFlights;
```
