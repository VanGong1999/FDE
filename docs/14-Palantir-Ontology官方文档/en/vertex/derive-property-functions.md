# Derive properties using Functions

[Functions](/docs/foundry/functions/overview/) can be used to create **derived properties** on objects. These can be displayed in the object view, shown in extended node labels and used to color nodes in the layer styling options.

For a batch derived property, use a function that meets the following criteria:

* The method is exported as a function (using the `@Function()` decorator in TypeScript v1, or `export default` in TypeScript v2).
* The method is `public`.
* The method returns a map from objects to values (`FunctionsMap<ObjectType, CustomType>` in TypeScript v1, or `Record<ObjectSpecifier<ObjectType>, CustomType>` in TypeScript v2).
* All keys in the map are objects.
* All values in the map are primitives or a custom type with primitives for each field.
* The method has been tagged for release.
* The method operates on an object set or object list (`ExampleDataRoute[]` or `ObjectSet<ExampleDataRoute>`, for example). Batch execution avoids a separate function call for every object, which can cause slow performance on large graphs.

When additional arguments are supported, configure their values in the function input controls. You can supply constants or bind compatible inputs to [graph parameters](/docs/foundry/vertex/graphs-template/). Changing a parameter lets you reuse the styling with a different input value. Prefer batch functions for large graphs and test performance with a representative number of objects.

The following example uses a batch function with only an object input:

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
