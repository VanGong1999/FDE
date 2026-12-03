<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/integrate-searcharounds/
  原文标题: Documentation | Integrate data for the map > Search Arounds for the map
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 地图周边搜索

周边搜索（Search Around）是一种基于链接或函数的搜索，允许用户探索相关对象。您可以在 Control Panel 中[配置周边搜索限制](/docs/foundry/map/control-panel/#data-loading)。

## 链接周边搜索

用户可以从任意地理空间对象对与其链接的地理空间对象执行周边搜索。有关更多信息，请参阅[创建链接类型](/docs/foundry/object-link-types/create-link-type/)。

## 链接合并周边搜索

地图应用可以执行两步周边搜索，其中一个地理空间对象通过中间对象（也可以是非地理空间对象）与另一个地理空间对象链接。

* 中间对象可能表示两个对象之间的关系。例如，`Factory` 对象和 `Supplier` 对象可以通过 `Supply Contract` 对象关联；执行周边搜索时，地图将显示一条从工厂到供应商的弧线，该弧线代表供应合同。
* 中间对象也可能表示两个对象共同参与的事件。例如，`Customer` 对象可以通过 `Delivery` 事件与 `Distribution Center` 对象链接——在这种情况下，交付事件将显示为沿弧线移动的圆圈。圆圈的位置将根据事件开始和结束时间以及当前选定的时间戳，沿弧线进行插值。


有两种方法可配置用于链接合并周边搜索的对象：

* 将中间对象指定为链接合并对象。这意味着该对象类型本身永远不会出现在周边搜索列表中，但其传递链接会出现。
* 指定要合并的特定链接遍历。如果只需对中间对象的部分关系执行链接合并，请使用此方法。

### 将中间对象类型设置为始终执行链接合并

若要将中间对象类型设置为始终执行链接合并，请在中间对象类型的 **Capabilities** 选项卡的 **Search Around** 部分中启用 **Link merge always**。这意味着该对象类型本身永远不会出现在周边搜索列表中，但其传递链接会出现。


例如，如果中间对象类型为 `Delivery`，两侧的对象类型分别为 `Distribution Center` 和 `Customer`，那么选择 `Distribution Center` 对象并对其执行周边搜索时，`Delivery` 不会出现在列表中，但 `Customer (via Delivery)` 会出现。示例如下：


### 将特定链接遍历设置为链接合并

若要将特定链接遍历设置为链接合并，请在中间对象类型的 **Capabilities** 选项卡的 **Search Around** 部分中，同时指定 **Incoming links to merge** 和 **Outgoing links to merge**。


例如，如果您希望能够通过 `Delivery` 对象类型，从 `Supplier` 对象类型对 `Distribution Center` 对象类型执行周边搜索，则需要将 `Delivery` 对象类型配置为中间对象：将 `Delivery <-> Supplier` 链接选为 **Incoming links to merge**，并将 `Delivery <-> Distribution Center` 链接选为 **Outgoing links to merge**。现在，选择 `Supplier` 对象并对其执行周边搜索时，`Distribution Centers (via Delivery)` 将作为选项出现在列表中。

如果您希望链接的两个遍历方向都出现在搜索周边列表中（例如，既要让 `Suppliers` 拥有 `Distribution Centers (via Delivery)`，也要让 `Distribution Centers` 拥有 `Suppliers (via Delivery)`），则必须将这些链接同时配置为 **要合并的入向链接** 和 **要合并的出向链接**。

## 搜索周边函数

通过编写 **地图搜索周边** [函数](/docs/foundry/functions/overview/)，您可以为地图创建强大的搜索周边功能。这样，您就可以编写 TypeScript 函数；这些函数会接收选定的对象并遍历本体，返回与当前开展的具体分析相关或对该分析有用的所有对象。

**地图搜索周边** 函数返回一种数据结构，其中可以包括：

* `objectRids`：对象，将添加到地图中。
* `edges`：边，包括源对象、目标对象以及可选的中间对象。源对象和目标对象将添加到地图中，并在二者之间绘制弧线；选中该弧线时，将列出中间对象。
* `measures`：时间序列度量，将添加到 [时间线](/docs/foundry/map/timeline/) 中。

### 实现地图搜索周边函数

**地图搜索周边** 函数在 TypeScript 函数仓库中开发。有关更多信息，请参阅 [函数文档](/docs/foundry/functions/overview/)。

#### 返回类型

**地图搜索周边** 函数必须将返回类型声明为 `Promise<IMapSearchAroundResults>`。地图应用会根据搜索周边函数返回类型的名称和结构来发现这些函数，因此必须严格按以下方式声明返回类型：

```typescript
export interface IMapSearchAroundResults {
    objectRids?: string[];
    edges?: IMapSearchAroundEdge[];
    measures?: IMapSearchAroundMeasure[];
}

export interface IMapSearchAroundEdge {
    sourceObjectRid: string;
    targetObjectRid: string;
    intermediaryObjectRids?: string[];
}

export interface IMapSearchAroundMeasure {
    objectRids: string[];
    measureId: string;
}

```

#### 参数

地图搜索周边函数必须包含且仅包含一个对象参数，该参数可以是以下类型之一：

* **单个对象：** 选定指定类型的单个对象时，此搜索周边函数将出现在搜索周边菜单中。例如：

```typescript
public exampleSearchAround(object: ExampleObjectType) { ...
```

* **对象数组：** 选定任意数量的指定类型对象时，此搜索周边函数将出现在搜索周边菜单中。例如：

```typescript
public exampleSearchAround(objects: ExampleObjectType[]) { ...
```

* **对象集：** 选定任意数量的指定类型对象时，此搜索周边函数将出现在搜索周边菜单中。例如：

```typescript
public exampleSearchAround(objectSet: ObjectSet<ExampleObjectType>) { ...
```

地图搜索周边函数还可以选择添加任意数量的以下标量类型参数：`string`、`boolean`、`Integer`、`Long`、`Float`、`Double`、`LocalDate` 或 `Timestamp`（有关详细信息，请参阅 [标量类型](/docs/foundry/functions/types-reference/#scalar-types)）。当用户执行带有额外参数的搜索周边函数时，系统会提示用户输入这些参数的值。例如：

```typescript
public exampleSearchAround(objectSet: ObjectSet<ExampleObjectType>, stringParameter: string, timestampParameter: Timestamp) { ...
```

### 提示与故障排除

* 为尽可能提高性能，所有代码都应尽量采用异步方式。在函数代码中加载对象时，请始终使用 `allAsync()` 和 `getAsync()`，而不要使用 `all()` 和 `get()`，并尽量减少 `await` 语句的使用。
* 地图应用将使用函数的最新已发布版本。要发布函数，您需要使用符合 semver 的版本标记所需的分支/提交，例如：1.0.0。
* 您的存储库需要有权访问函数中要使用的所有本体对象和链接。可在存储库的 **设置** 中的 **本体** 部分进行配置。
* 如果对象类型及其底层数据集定义在与存储库不同的项目中，则包含该存储库的项目必须引用这些底层数据集和对象类型。

### 示例

以下示例代码包含三个基于开源示例数据的 Search Around 函数：

* `airportsRelatedObjects`：返回与一组机场相关的各种对象。可用于机场分析的地图模板。
* `nearbyAirports`：执行地理空间搜索，查找给定距离内的其他机场。该函数接受可选的距离参数，允许用户在执行函数时提供距离。
* `routesBetweenAirports`：给定一组机场，返回仅连接这些机场之间的所有航线。

```typescript
import { Distance, Function, Integer, Filters } from "@foundry/functions-api";
import { ObjectSet, Objects, ExampleDataAirport } from "@foundry/ontology-api";

export interface IMapSearchAroundResults {
    objectRids?: string[];
    edges?: IMapSearchAroundEdge[];
    measures?: IMapSearchAroundMeasure[];
}

export interface IMapSearchAroundEdge {
    sourceObjectRid: string;
    targetObjectRid: string;
    intermediaryObjectRids?: string[];
}

export interface IMapSearchAroundMeasure {
    objectRids: string[];
    measureId: string;
}

export class MapSearchAroundFunctions {

    /**
     * Return relevant objects for airports: runways, routes
     */
    @Function()
    public async airportsRelatedObjects(airportSet: ObjectSet<ExampleDataAirport>): Promise<IMapSearchAroundResults> {
        const relatedObjects = (await Promise.all([
            airportSet.searchAroundExampleDataRunway().allAsync(),
            airportSet.searchAroundRoutes().allAsync(),
        ])).flat();

        const objectRids = relatedObjects.map(o => o.rid!);

        return {
            objectRids,
        };
    }


    /**
     * Return all airports within the specific number of kilometres of the selected airport (defaulting to 50)
     */
    @Function()
    public async nearbyAirports(airport: ExampleDataAirport, distanceKm?: Integer): Promise<IMapSearchAroundResults> {
        const point = airport.airportLocation;
        const distance = Distance.ofKilometers(distanceKm ?? 50);

        if (point === undefined) {
            return {};
        }

        const nearbyAirports = await Objects.search()
            .exampleDataAirport()
            .filter(airportFilter => airportFilter.airportLocation.withinDistanceOf(point, distance))
            .allAsync();

        const objectRids = nearbyAirports.map(o => o.rid!);

        return {
            objectRids,
        };
    }


    /**
     * Return only routes that depart from and arrive in the selected airports
     */
    @Function()
    public async routesBetweenAirports(airportSet: ObjectSet<ExampleDataAirport>): Promise<IMapSearchAroundResults> {
        const airports = await airportSet.allAsync();
        const airportCodes = airports.map(airport => airport.airport);
        const airportsByCodes = new Map(Array.from(airports, a => [a.airport, a]));

        const routes = await Objects.search()
            .exampleDataRoute()
            .filter(route => Filters.and(
                route.origin.exactMatch(...airportCodes),
                route.dest.exactMatch(...airportCodes),
            ))
            .allAsync();

        const edges = routes.map(route => ({
            sourceObjectRid: airportsByCodes.get(route.origin!)!.rid!,
            targetObjectRid: airportsByCodes.get(route.dest!)!.rid!,
            intermediaryObjectRids: [route.rid!],
        }));

        return {
            edges
        };
    }

}
```
