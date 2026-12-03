<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/optimize-performance/
  原文标题: Documentation | Function consumption > Optimize performance
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 优化性能

本页介绍优化函数性能和资源用量的最佳实践。遵循这些准则有助于尽量减少计算资源消耗，并确保函数高效运行。有关计算成本以及函数的计量方式，请参阅 [使用本体查询时的计算用量](/docs/foundry/ontologies/query-compute-usage/)。

## 了解函数计算成本

函数的成本由多个部分组成：

* **固定开销：**每次函数执行都会产生固定的 4 个计算秒开销，无论其执行的操作是什么。
* **计算时间：**函数执行所需的 vCPU 时间。
* **外部调用：**对平台其他部分的调用（本体查询、模型推理、LLM 调用）会产生各自的成本。

有关平台如何计算和计量计算秒，请参阅 [用量类型](/docs/foundry/resource-management/usage-types/)。

## 使用“性能”选项卡

“性能”选项卡提供了一个工具，用于分析函数并识别性能问题。


瀑布图将各项操作表示为沿 X 轴按时间展开的横向条形。各项操作均配有相应标记，用于说明时间的消耗情况。

* **执行函数**表示执行函数代码所花费的 CPU 时间。
* **从参数加载对象**和**从链接加载对象**表示调用底层本体后端数据库服务（OSS）所花费的时间。

要提高函数性能：

* 使用 Objects API，以比在函数上下文中更快捷的方式聚合和遍历链接（详见[尽可能使用 Objects API](#prefer-using-the-objects-api-where-possible)）。
* 确保对本体后端服务的调用采用并行方式，避免顺序加载。如果您有多个 `async`/`await` 调用，请使用 `Promise.all` 等待所有调用并行完成。
  * 例如，一种常见模式是在列表上使用 `.map()` 创建 Promise，然后对生成的列表使用 `Promise.all`。
  * **重要：**使用 `Promise.all()` 可以提高执行速度，但不会减少资源消耗或成本。您执行的操作数量仍然相同，只是这些操作会并行运行。批量操作速度更快，也更具成本效益。
* 避免不必要的嵌套循环，因为它们可能会增加执行时间。

## 选择高效的输入类型

设计函数时，所选输入参数的类型会显著影响性能。请选择满足要求且效率最高的输入类型。

**最佳实践：**尽可能使用对象集合，以获得最佳效率和可扩展性。
**可接受：**当您需要在内存中处理对象时，使用对象数组。
**反模式：**仅当您的对象类型只包含一个实例，或特定业务逻辑确实需要逐对象处理时，才应使用单个对象参数。

| 输入类型 | 效率 | 使用场景 |
|------------|------------|----------|
| 对象集合 | 最佳 | 可查询的对象集合；如果只需要聚合，则无需预先加载 |
| 对象数组 | 良好 | 当您需要遍历特定对象时 |
| 单个对象 | 效率最低 | 当业务逻辑要求一次处理一个对象时 |

### 最佳实践：对象集合

作为参数传入的对象会触发本体查询，以加载对象数据。即使是单个对象输入，也会触发一次将该对象加载到内存中的调用。

**对象集合**是更优选择，因为它们会推迟加载，直到您实际需要数据时才进行加载。如果只需要某项聚合（例如计数或求和），本体后端会直接计算该聚合，无需加载各个对象。

```python tab="Python"
from functions.api import function, Float
from ontology_sdk.ontology.objects import ExampleDataAircraft
from ontology_sdk.ontology.object_sets import ExampleDataAircraftObjectSet

# Less efficient: Single object triggers upfront loading

@function()
def get_aircraft_name(aircraft: ExampleDataAircraft) -> str:
    return aircraft.display_name

# Moderate: Array of objects triggers upfront loading

@function()
def get_aircrafts_names(aircraft_array: list[ExampleDataAircraft]) -> list[str]:
    return [aircraft.display_name for aircraft in aircraft_array]

# Most efficient: Object set defers loading until needed

# Here, only the aggregated value is loaded in memory of the function
@function()
def count_aircrafts(aircraft_set: ExampleDataAircraftObjectSet) -> Float:
    return aircraft_set.count().compute()
```

```typescript tab="TypeScript v2"
// getAircraftName.ts - Less efficient: Single object triggers upfront loading
import { Osdk } from "@osdk/client";
import { ExampleDataAircraft } from "@ontology/sdk";

export default function getAircraftName(aircraft: Osdk.Instance<ExampleDataAircraft>): string {
    return aircraft.displayName!;
}

// getAircraftsNames.ts - Moderate: Array of objects triggers upfront loading
import { Osdk } from "@osdk/client";
import { ExampleDataAircraft } from "@ontology/sdk";

export default function getAircraftsNames(aircraftArray: Osdk.Instance<ExampleDataAircraft>[]): string[] {
    return aircraftArray.map(e => e.displayName!);
}

// countAircrafts.ts - Most efficient: Object set defers loading until needed
// Here, only the aggregated value is loaded in memory of the function
import { ObjectSet } from "@osdk/client";
import { Integer } from "@osdk/functions";
import { ExampleDataAircraft } from "@ontology/sdk";

export default async function countAircrafts(aircraftSet: ObjectSet<ExampleDataAircraft>): Promise<Integer> {
    const result = await aircraftSet.aggregate({
        $select: { $count: "unordered" }
    });
    return result.$count;
}
```

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";
import { ObjectSet, ExampleDataAircraft } from "@foundry/ontology-api";

export class MyFunctions {
    // Less efficient: Single object triggers upfront loading
    @Function()
    public getAircraftName(aircraft: ExampleDataAircraft): string {
        return aircraft.displayName!;
    }

    // Moderate: Array of objects triggers upfront loading
    @Function()
    public getAircraftsNames(aircraftArray: ExampleDataAircraft[]): string[] {
        return aircraftArray.map(e => e.displayName!);
    }

    // Most efficient: Object set defers loading until needed
    // Here, only the aggregated value is loaded in memory of the function
    @Function()
    public async countAircrafts(aircraftSet: ObjectSet<ExampleDataAircraft>): Promise<Integer> {
        const count = await aircraftSet.count();
        return count!;
    }
}
```

## 高效加载对象

函数中性能问题的常见来源是对象加载效率低下。在循环中逐个加载对象，会导致每次迭代都与本体进行一次往返通信。

### 反模式：逐个加载对象

在循环中加载对象是一种会显著影响性能的反模式。每次迭代都会单独向本体发起一次查询：

```python tab="Python"
from functions.api import function
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import ExampleDataAircraft

# Anti-pattern: Objects loaded one by one in a loop

@function()
def for_loop_worst(pks_list: list[str]) -> int:
    client = FoundryClient()
    seats_count = 0

    for current_pk in pks_list:
        aircrafts = client.ontology.objects.ExampleDataAircraft.where(
            ExampleDataAircraft.object_type.tail_number == current_pk
        ).page()
        aircraft = aircrafts.data[0]
        seats_count += aircraft.number_of_seats or 0

    return seats_count

# Better: Load the objects with a single query, selecting only the property that is read, then iterate

@function()
def for_loop_better(pks_list: list[str]) -> int:
    client = FoundryClient()
    seats_count = 0

    aircrafts = client.ontology.objects.ExampleDataAircraft.where(
        ExampleDataAircraft.object_type.tail_number.in_(pks_list)
    )

    for aircraft in aircrafts.iterate(properties=[ExampleDataAircraft.object_type.number_of_seats]):
        seats_count += aircraft.number_of_seats or 0

    return seats_count

# Best: Let the backend perform the aggregation

@function()
def for_loop_best(pks_list: list[str]) -> int:
    client = FoundryClient()

    result = client.ontology.objects.ExampleDataAircraft.where(
        ExampleDataAircraft.object_type.tail_number.in_(pks_list)
    ).sum(ExampleDataAircraft.object_type.number_of_seats).compute()

    return int(result or 0)
```

```typescript tab="TypeScript v2"
// forLoopWorst.ts - Anti-pattern: Objects loaded one by one in a loop
import { Client, Osdk } from "@osdk/client";
import { ExampleDataAircraft } from "@ontology/sdk";
import { Integer } from "@osdk/functions";

export default async function forLoopWorst(client: Client, pks_list: string[]): Promise<Integer> {
    let seatsCount = 0;

    for (const currentPk of pks_list) {
        const fetchedPage = await client(ExampleDataAircraft).where({
            tailNumber: { $eq: currentPk }
        }).fetchPage();
        const aircraft = fetchedPage.data[0];
        seatsCount += aircraft?.numberOfSeats ?? 0;
    }

    return seatsCount;
}

// forLoopBetter.ts - Better: Load the objects with a single query, selecting only the property that is read, then iterate
import { Client, Osdk } from "@osdk/client";
import { ExampleDataAircraft } from "@ontology/sdk";
import { Integer } from "@osdk/functions";

export default async function forLoopBetter(client: Client, pks_list: string[]): Promise<Integer> {
    let seatsCount = 0;

    const aircraftSet = client(ExampleDataAircraft).where({
        tailNumber: { $in: pks_list }
    });

    for await (const currentObject of aircraftSet.asyncIter({ $select: ["numberOfSeats"] })) {
        seatsCount += currentObject.numberOfSeats ?? 0;
    }

    return seatsCount;
}

// forLoopBest.ts - Best: Let the backend perform the aggregation
import { Client } from "@osdk/client";
import { ExampleDataAircraft } from "@ontology/sdk";
import { Integer } from "@osdk/functions";

export default async function forLoopBest(client: Client, pks_list: string[]): Promise<Integer> {
    const result = await client(ExampleDataAircraft).where({
        tailNumber: { $in: pks_list }
    }).aggregate({
        $select: { "numberOfSeats:sum": "unordered" }
    });

    return result.numberOfSeats.sum!;
}
```

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";
import { Objects, ExampleDataAircraft } from "@foundry/ontology-api";

export class MyFunctions {
    // Anti-pattern: Objects loaded one by one in a loop
    @Function()
    public forLoopWorst(pks_list: string[]): Integer {
        let seatsCount = 0;

        for (const currentPk of pks_list) {
            const aircraft = Objects.search()
                .exampleDataAircraft()
                .filter(o => o.tailNumber.exactMatch(currentPk))
                .all()[0];
            seatsCount += aircraft.numberOfSeats ?? 0;
        }

        return seatsCount;
    }

    // Better: Bulk load objects over a bounded list of keys, then iterate
    @Function()
    public forLoopBetter(pks_list: string[]): Integer {
        // exactMatch(...[]) matches all objects, so short-circuit to avoid loading every aircraft.
        if (pks_list.length === 0) {
            return 0;
        }

        const allObjects = Objects.search()
            .exampleDataAircraft()
            .filter(o => o.tailNumber.exactMatch(...pks_list))
            .all();

        let seatsCount = 0;
        for (const currentObject of allObjects) {
            seatsCount += currentObject.numberOfSeats ?? 0;
        }

        return seatsCount;
    }

    // Best: Let the backend perform the aggregation
    @Function()
    public async forLoopBest(pks_list: string[]): Promise<Integer> {
        const seatsCount = await Objects.search()
            .exampleDataAircraft()
            .filter(o => o.tailNumber.exactMatch(...pks_list))
            .sum(o => o.numberOfSeats);

        return seatsCount!;
    }
}
```

### 最佳实践：后端聚合

当需要计算计数、总和或平均值等聚合指标时，请使用本体后端的聚合功能，而不要加载对象并在函数中进行计算。

## 尽可能使用 Objects API

[Workshop 中由函数支持的列](/docs/foundry/workshop-widgets/object-table/#function-backed-columns)通常通过聚合每个对象的链接来计算值，例如统计相关对象的数量。函数支持的列不同于[派生属性](/docs/foundry/workshop/derived-properties/)；派生属性可直接在 Workshop 中配置，无需编写代码。

尽管以下代码可以正常运行，但函数本身必须先检索所有链接的对象，然后执行聚合（在本例中，即计算长度）：

```typescript tab="TypeScript v1"
import { Function, FunctionsMap, Integer } from "@foundry/functions-api";
import { Employee } from "@foundry/ontology-api";

export class MyFunctions {
    @Function()
    public async getEmployeeProjectCount(employees: Employee[]): Promise<FunctionsMap<Employee, Integer>> {
        const promises = employees.map(employee => employee.workHistory.allAsync());
        const allEmployeeProjects = await Promise.all(promises);
        let functionsMap = new FunctionsMap();
        for (let i = 0; i < employees.length; i++) {
            functionsMap.set(employees[i], allEmployeeProjects[i].length);
        }
        return functionsMap;
    }
}
```

```typescript tab="TypeScript v2"
import { ObjectSpecifier, Osdk } from "@osdk/client";
import { Employee } from "@ontology/sdk";
import { Integer } from "@osdk/functions";

export default async function getEmployeeProjectCount(
    employees: Osdk.Instance<Employee>[]
): Promise<Record<ObjectSpecifier<Employee>, Integer>> {
    const allEmployeeProjectCounts = await Promise.all(
        employees.map(async employee => {
            let count = 0;
            for await (const project of employee.$link.workHistory.asyncIter()) {
                count++;
            }
            return count;
        })
    );

    const result: Record<ObjectSpecifier<Employee>, Integer> = {};
    employees.forEach((employee, i) => {
        result[employee.$objectSpecifier] = allEmployeeProjectCounts[i];
    });

    return result;
}
```

虽然上述方式利用了异步 API 和异步函数（请参阅[优化链接遍历](#optimizing-link-traversals)]），但使用 Objects API 提供的聚合方法通常会更有优势：

```typescript tab="TypeScript v1"
import { Function, FunctionsMap, Integer } from "@foundry/functions-api";
import { Employee, Objects } from "@foundry/ontology-api";

export class MyFunctions {
    @Function()
    public async getEmployeeProjectCount(employees: Employee[]): Promise<FunctionsMap<Employee, Integer>> {
        const result: FunctionsMap<Employee, Integer> = new FunctionsMap();
        // Get all projects that have an employeeId matching from the employees parameter, then count how many projects are mapped to each employeeId
        const aggregation = await Objects.search().project()
                .filter(project => project.employeeId.exactMatch(...employees.map(employee => employee.id)))
                .groupBy(project => project.employeeId.byFixedWidths(1))
                .count();

        const map = new Map();
        aggregation.buckets.forEach(bucket => {
            // bucket.key.min represents the employeeId as each bucket size is 1.
            map.set(bucket.key.min, bucket.value);
        });
        employees.forEach(employee => {
            const value = map.get(employee.primaryKey);
            if (value === undefined) {
                return;
            }
            result.set(employee, value);
        });

        return result;
    }
}
```

```typescript tab="TypeScript v2"
import { ObjectSpecifier, Osdk } from "@osdk/client";
import { Employee } from "@ontology/sdk";
import { Integer } from "@osdk/functions";

export default async function getEmployeeProjectCount(
    employees: Osdk.Instance<Employee>[]
): Promise<Record<ObjectSpecifier<Employee>, Integer>> {
    const result: Record<ObjectSpecifier<Employee>, Integer> = {};

    // Count each employee's linked projects using a backend aggregation, rather than loading the project objects themselves
    const counts = await Promise.all(
        employees.map(async employee => ({
            employee,
            count: await employee.$link.workHistory.aggregate({ $select: { $count: "unordered" } }),
        }))
    );

    counts.forEach(({ employee, count }) => {
        result[employee.$objectSpecifier] = count.$count;
    });

    return result;
}
```

这样，您无需先拉取所有关联项目，即可执行聚合。

:::callout{theme="warning"}
聚合通常仍受以下限制：尤其是，对字符串 ID 进行 `.topValues()` 只会返回前 1000 个值。聚合目前最多支持 10K 个桶，因此您可能需要执行多次聚合才能获取所需结果。有关更多详细信息，请参阅[计算聚合（TSv1）](/docs/foundry/functions/api-object-sets/#computing-aggregations)]。
:::

## 优化链接遍历

函数中性能问题最常见的来源，是以效率低下的方式遍历链接。通常情况下，这是因为您编写了循环处理大量对象的代码，并在每次循环迭代时调用 API 来加载相关对象。

```typescript tab="TypeScript v1"
for (const employee of employees) {
    const pastProjects = employee.workHistory.all();
}
```

```typescript tab="TypeScript v2"
for (const employee of employees) {
    const pastProjects = await employee.$link.workHistory.fetchPage();
}
```

在此示例中，循环的每次迭代都会加载一名员工过去参与的项目，从而导致一次数据库往返。为避免这种性能下降，在一次遍历大量链接时，可以使用异步链接遍历 API。下面是一个以异步方式加载链接的函数示例：

```typescript tab="TypeScript v1"
import { Function } from "@foundry/functions-api";
import { Employee } from "@foundry/ontology-api";

export class MyFunctions {
    @Function()
    public async findEmployeeWithMostProjects(employees: Employee[]): Promise<Employee> {
        // Create a Promise to load projects for each employee
        const promises = employees.map(employee => employee.workHistory.allAsync());
        // Dispatch all the promises, which will load all links in parallel
        const allEmployeeProjects = await Promise.all(promises);
        // Iterate through the results to find the employee who has the greatest number of projects
        let result;
        let maxProjectsLength;
        for (let i = 0; i < employees.length; i++) {
            const employee = employees[i];
            const projects = allEmployeeProjects[i];

            if (!result || projects.length > maxProjectsLength) {
                result = employee;
                maxProjectsLength = projects.length;
            }
        }

        return result;
    }
}
```

```typescript tab="TypeScript v2"
import { Osdk } from "@osdk/client";
import { Employee, Project } from "@ontology/sdk";

async function getProjects(employee: Osdk.Instance<Employee>): Promise<Osdk.Instance<Project>[]> {
    const projects: Osdk.Instance<Project>[] = [];
    for await (const project of employee.$link.workHistory.asyncIter()) {
        projects.push(project);
    }
    return projects;
}

export default async function findEmployeeWithMostProjects(
    employees: Osdk.Instance<Employee>[]
): Promise<Osdk.Instance<Employee>> {
    // Dispatch a request to load projects for each employee, which will load all links in parallel
    const allEmployeeProjects = await Promise.all(employees.map(employee => getProjects(employee)));

    // Iterate through the results to find the employee who has the greatest number of projects
    let result = employees[0];
    let maxProjectsLength = allEmployeeProjects[0].length;
    for (let i = 1; i < employees.length; i++) {
        if (allEmployeeProjects[i].length > maxProjectsLength) {
            result = employees[i];
            maxProjectsLength = allEmployeeProjects[i].length;
        }
    }

    return result;
}
```

TypeScript v1 示例使用 ES6 [异步函数 ↗](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function)，因此可以便捷地处理 `.getAsync()` 和 `.allAsync()` 方法返回的 `Promise` 返回值。TypeScript v2 示例将 `Promise.all()` 与 `$link` 和 `asyncIter()` 结合使用，以并行方式加载每名员工关联的项目。

## 了解异步操作和资源使用情况

异步操作可以加快函数执行，但不一定能减少资源使用量。理解这一区别对于优化成本至关重要。

```python tab="Python"
from functions.api import function, Float
from ontology_sdk.ontology.object_sets import ExampleDataAircraftObjectSet

# Best: Bulk operation using search around

@function
def bulk_processing(aircraft_set: ExampleDataAircraftObjectSet) -> Float:
    all_maintenance_events = aircraft_set.search_around_example_data_aircraft_maintenance_event()
    return all_maintenance_events.count().compute()
```

```typescript tab="TypeScript v2"
// forLoopAsync.ts - Faster execution, but still multiple Ontology calls
import { Client, ObjectSet, Osdk } from "@osdk/client";
import { ExampleDataAircraft } from "@ontology/sdk";
import { Integer } from "@osdk/functions";

async function getMaintenanceEventCount(
    client: Client,
    aircraft: Osdk.Instance<ExampleDataAircraft>
): Promise<Integer> {
    const aircraftSet = client(ExampleDataAircraft).where({
        tailNumber: { $eq: aircraft.tailNumber }
    });
    const maintenanceEvents = aircraftSet.pivotTo("exampleDataAircraftMaintenanceEvent");
    const result = await maintenanceEvents.aggregate({
        $select: { $count: "unordered" }
    });
    return result.$count ?? 0;
}

export default async function forLoopAsync(
    client: Client,
    aircraftSet: ObjectSet<ExampleDataAircraft>
): Promise<Integer> {
    const allObjects: Osdk.Instance<ExampleDataAircraft>[] = [];
    for await (const obj of aircraftSet.asyncIter()) {
        allObjects.push(obj);
    }

    const futures = allObjects.map(obj => getMaintenanceEventCount(client, obj));
    const results = await Promise.all(futures);

    return results.reduce((sum, count) => sum + count, 0);
}

// bulkProcessing.ts - Best: Single Ontology operation
import { ObjectSet } from "@osdk/client";
import { ExampleDataAircraft } from "@ontology/sdk";
import { Integer } from "@osdk/functions";

export default async function bulkProcessing(
    aircraftSet: ObjectSet<ExampleDataAircraft>
): Promise<Integer> {
    const allMaintenanceEvents = aircraftSet.pivotTo("exampleDataAircraftMaintenanceEvent");
    const result = await allMaintenanceEvents.aggregate({
        $select: { $count: "unordered" }
    });
    return result.$count ?? 0;
}
```

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";
import { ObjectSet, ExampleDataAircraft } from "@foundry/ontology-api";
import { Objects } from "@foundry/ontology-api";

export class MyFunctions {
    private async getMaintenanceEventCount(aircraft: ExampleDataAircraft): Promise<Integer> {
        const aircraftSet = Objects.search().exampleDataAircraft([aircraft]);
        const maintenanceEvents = aircraftSet.searchAroundExampleDataAircraftMaintenanceEvent();
        return await maintenanceEvents.count() ?? 0;
    }

    // Faster execution, but still multiple Ontology calls
    @Function()
    public async forLoopAsync(aircraftSet: ObjectSet<ExampleDataAircraft>): Promise<Integer> {
        const allObjects = aircraftSet.all();
        const futures = allObjects.map(obj => this.getMaintenanceEventCount(obj));
        const results = await Promise.all(futures);
        return results.reduce((sum, count) => sum + count, 0);
    }

    // Best: Single Ontology operation
    @Function()
    public async bulkProcessing(aircraftSet: ObjectSet<ExampleDataAircraft>): Promise<Integer> {
        const allMaintenanceEvents = aircraftSet.searchAroundExampleDataAircraftMaintenanceEvent();
        return await allMaintenanceEvents.count() ?? 0;
    }
}
```

:::callout{theme="success" title="异步操作可提高速度，但不会降低成本"}
使用 `Promise.all()` 等异步操作可以通过并行运行操作来提高执行速度。然而，务必要理解，异步操作**不会减少资源消耗或成本**——它们只会让执行速度更快。 <br><br>
例如，并行处理由单个查询组成的循环，比按顺序运行这些查询更快，但你发出的查询数量仍然相同。**将计算下推至后端的批量操作，既比上述两种方式更快，也更节省资源。**
:::

## 编写高效的对象编辑代码

编写用于编辑对象的函数时，应采用相同的批量加载原则。提前加载所有对象，而不是逐个加载。

### 编辑大量对象

编辑大量对象时，使用分页（显式分页，或通过 `iterate` 或 `asyncIter` 隐式分页），以可控的大小分批处理对象，避免一次性将所有对象加载到内存中。

```python tab="Python"
from functions.api import function, OntologyEdit
from ontology_sdk.ontology.objects import ExampleDataAircraft
from ontology_sdk.ontology.object_sets import ExampleDataAircraftObjectSet
from ontology_sdk import FoundryClient

# Single object edit

@function(edits=[ExampleDataAircraft])
def edit_aircraft_name(aircraft: ExampleDataAircraft) -> list[OntologyEdit]:
    ontology_edits = FoundryClient().ontology.edits()
    editable = ontology_edits.objects.ExampleDataAircraft.edit(aircraft)
    editable.display_name = "new display name"
    return ontology_edits.get_edits()

# Bulk edit using object set with iteration

@function(edits=[ExampleDataAircraft])
def edit_all_aircrafts(aircraft_set: ExampleDataAircraftObjectSet) -> list[OntologyEdit]:
    ontology_edits = FoundryClient().ontology.edits()

    for aircraft in aircraft_set.iterate():
        editable = ontology_edits.objects.ExampleDataAircraft.edit(aircraft)
        editable.display_name = "new display name"

    return ontology_edits.get_edits()

# Alternative: Pagination

# This processes objects in chunks. The iterate() method above takes care of it behind the scenes.
@function(edits=[ExampleDataAircraft])
def edit_all_with_pagination(aircraft_set: ExampleDataAircraftObjectSet) -> list[OntologyEdit]:
    edits = FoundryClient().ontology.edits()

    next_token = None
    while True:
        page = aircraft_set.page(1000, next_token)
        for aircraft in page.data:
            editable = edits.objects.ExampleDataAircraft.edit(aircraft)
            editable.status = "reviewed"

        next_token = page.next_page_token
        if not next_token:
            break

    return edits.get_edits()
```

```typescript tab="TypeScript v2"
// editAircraftName.ts - Single object edit
import { Osdk, Client } from "@osdk/client";
import { ExampleDataAircraft } from "@ontology/sdk";
import { Edits, createEditBatch } from "@osdk/functions";

type OntologyEdit = Edits.Object<ExampleDataAircraft>;

export default async function editAircraftName(
    client: Client,
    aircraft: Osdk.Instance<ExampleDataAircraft>
): Promise<OntologyEdit[]> {
    const batch = createEditBatch<OntologyEdit>(client);
    batch.update(aircraft, { displayName: "new display name" });
    return batch.getEdits();
}

// editAllAircrafts.ts - Bulk edit using object set
import { Client, ObjectSet } from "@osdk/client";
import { ExampleDataAircraft } from "@ontology/sdk";
import { Edits, createEditBatch } from "@osdk/functions";

type OntologyEdit = Edits.Object<ExampleDataAircraft>;

export default async function editAllAircrafts(
    client: Client,
    aircraftSet: ObjectSet<ExampleDataAircraft>
): Promise<OntologyEdit[]> {
    const batch = createEditBatch<OntologyEdit>(client);

    for await (const aircraft of aircraftSet.asyncIter()) {
        batch.update(aircraft, { displayName: "new display name" });
    }

    return batch.getEdits();
}
```

```typescript tab="TypeScript v1"
import { Function, OntologyEditFunction, Edits } from "@foundry/functions-api";
import { ObjectSet, ExampleDataAircraft } from "@foundry/ontology-api";

export class MyFunctions {
    // Single object edit
    @Edits(ExampleDataAircraft)
    @OntologyEditFunction()
    public editAircraftName(aircraft: ExampleDataAircraft): void {
        aircraft.displayName = "new display name";
    }

    // Array edit
    @Edits(ExampleDataAircraft)
    @OntologyEditFunction()
    public editAircraftsNames(aircraftArray: ExampleDataAircraft[]): void {
        aircraftArray.forEach(aircraft => {
            aircraft.displayName = "new display name";
        });
    }

    // Object set edit - most efficient when you need to edit many objects
    @Edits(ExampleDataAircraft)
    @OntologyEditFunction()
    public editAllAircrafts(aircraftSet: ObjectSet<ExampleDataAircraft>): void {
        aircraftSet.all().forEach(aircraft => {
            aircraft.displayName = "new display name";
        });
    }
}
```

## 优化派生列生成

Workshop 支持使用对象函数（FOO）计算由函数支持的列。Workshop 应用通常会从对象表中调用这些函数，传入几十行内容。函数随后返回一个映射，将每个对象映射到派生列中的显示值。

### 未优化的基础实现

下面是一种未优化的实现，用作基准情形：

```typescript tab="TypeScript v1"
import { Function, FunctionsMap, Double } from "@foundry/functions-api";
import { Objects, ObjectSet, objectTypeA } from "@foundry/ontology-api";

export class MyFunctions {
    /**
     * This Function takes an ObjectSet as input, and generates a derived column as output.
     * This derived column maps each object instance to the numeric value that will populate the column.
     * This implementation is a trivial for-loop that multiplies an object property by a constant value.
     * This serves as the base case that we will improve below.
     */
    @Function()
    public getDerivedColumn_noOptimization(objects: ObjectSet<objectTypeA>, scalar: Double): FunctionsMap<objectTypeA, Double> {
        // Define the result map to return
        const resultMap = new FunctionsMap<objectTypeA, Double>();

        /* There is a limit to the number of objects that can be loaded in memory.
         * See enforced limit documentation for current object set load limits.
         * Workshop supplies a bounded batch of table rows to each function call.
         * When sorting a function-backed column, those rows may extend beyond
         * the visible viewport.
         */
        const allObjs: objectTypeA[] = objects.all();

        // For each loaded object, perform the computation. If the result is defined, store it in the result map.
        allObjs.forEach(o => {
            const result = this.computeForThisObject(o, scalar);
            if (result) {
                resultMap.set(o, result);
            }
        });

        return resultMap;
    }

    // An example of a function that computes the required value for the provided object.
    private computeForThisObject(obj: objectTypeA, scalar: Double): Double | undefined {
        if (scalar === 0) {
            // Division by zero error
            return undefined;
        }
        // Checks if exampleProperty is defined, and divides if so. If not, it returns undefined.
        return obj.exampleProperty ? obj.exampleProperty / scalar : undefined;
    }
}
```

```typescript tab="TypeScript v2"
import { ObjectSet, ObjectSpecifier, Osdk } from "@osdk/client";
import { ObjectTypeA } from "@ontology/sdk";
import { Double } from "@osdk/functions";

// An example of a function that computes the required value for the provided object.
function computeForThisObject(obj: Osdk.Instance<ObjectTypeA, never, "exampleProperty">, scalar: Double): Double | undefined {
    if (scalar === 0) {
        // Division by zero error
        return undefined;
    }
    // Checks if exampleProperty is defined, and divides if so. If not, it returns undefined.
    return obj.exampleProperty ? obj.exampleProperty / scalar : undefined;
}

/**
 * This function takes an ObjectSet as input, and generates a derived column as output.
 * This derived column maps each object instance to the numeric value that will populate the column.
 * This implementation is a trivial for-loop that multiplies an object property by a constant value.
 * This serves as the base case that we will improve below.
 */
export default async function getDerivedColumnNoOptimization(
    objects: ObjectSet<ObjectTypeA>,
    scalar: Double
): Promise<Record<ObjectSpecifier<ObjectTypeA>, Double>> {
    // Define the result map to return
    const resultMap: Record<ObjectSpecifier<ObjectTypeA>, Double> = {};

    /* There is a limit to the number of objects that can be loaded in memory.
     * See enforced limit documentation for current object set load limits.
     */
    for await (const obj of objects.asyncIter({ $select: ["exampleProperty"] })) {
        // For each loaded object, perform the computation. If the result is defined, store it in the result map.
        const result = computeForThisObject(obj, scalar);
        if (result !== undefined) {
            resultMap[obj.$objectSpecifier] = result;
        }
    }

    return resultMap;
}
```

### 并行执行优化

如果计算较为复杂，可以使用异步执行来减少计算时间。通过这种方式，针对每个对象的计算将并行执行：

```typescript tab="TypeScript v1"
import { Function, FunctionsMap, Double } from "@foundry/functions-api";
import { Objects, ObjectSet, objectTypeA, objectTypeB } from "@foundry/ontology-api";

/**
 * This function takes a list of strings that are object primaryKeys as input, and generates a derived column as output.
 */
@Function()
public async getDerivedColumn_parallel(objects: ObjectSet<objectTypeA>, scalar: Double): Promise<FunctionsMap<objectTypeA, Double>> {
    // Define the result map
    const resultMap = new FunctionsMap<objectTypeA, Double>();

    /* There is a limit to the number of objects that can be loaded in memory.
     * See enforced limit documentation for current object set load limits.
     * Workshop supplies a bounded batch of table rows to each function call.
     * When sorting a function-backed column, those rows may extend beyond
     * the visible viewport.
     */
    const allObjs: objectTypeA[] = objects.all();

    // Launch parallel computations for each object in the array
    const promises = allObjs.map(currObject => this.computeForThisObject(currObject, scalar));

    // Use Promise.all to parallelize async execution of helper function
    const allResolvedPromises = await Promise.all(promises);

    // Populate resultMap with results
    for (let i = 0; i < allObjs.length; i++) {
        resultMap.set(allObjs[i], allResolvedPromises[i]);
    }

    return resultMap;
}

// An example of a function that computes the required value for the provided object.
private async computeForThisObject(obj: objectTypeA, scalar: Double): Promise<Double | undefined> {
    if (scalar === 0) {
        // Division by zero error
        return undefined;
    }
    // Checks if exampleProperty is defined, and divides if so. If not, it returns undefined.
    return obj.exampleProperty ? obj.exampleProperty / scalar : undefined;
}
```

```typescript tab="TypeScript v2"
import { ObjectSet, ObjectSpecifier, Osdk } from "@osdk/client";
import { ObjectTypeA } from "@ontology/sdk";
import { Double } from "@osdk/functions";

// An example of a function that computes the required value for the provided object.
async function computeForThisObject(obj: Osdk.Instance<ObjectTypeA, never, "exampleProperty">, scalar: Double): Promise<Double | undefined> {
    if (scalar === 0) {
        // Division by zero error
        return undefined;
    }
    // Checks if exampleProperty is defined, and divides if so. If not, it returns undefined.
    return obj.exampleProperty ? obj.exampleProperty / scalar : undefined;
}

/**
 * This function takes an ObjectSet as input, and generates a derived column as output.
 */
export default async function getDerivedColumnParallel(
    objects: ObjectSet<ObjectTypeA>,
    scalar: Double
): Promise<Record<ObjectSpecifier<ObjectTypeA>, Double>> {
    // Define the result map
    const resultMap: Record<ObjectSpecifier<ObjectTypeA>, Double> = {};

    /* There is a limit to the number of objects that can be loaded in memory.
     * See enforced limit documentation for current object set load limits.
     * This should not be a problem as Workshop can lazy-load as users are scrolling.
     */
    const allObjs: Osdk.Instance<ObjectTypeA, never, "exampleProperty">[] = [];
    for await (const obj of objects.asyncIter({ $select: ["exampleProperty"] })) {
        allObjs.push(obj);
    }

    // Launch parallel computations for each object in the array
    const promises = allObjs.map(currObject => computeForThisObject(currObject, scalar));

    // Use Promise.all to parallelize async execution of helper function
    const allResolvedPromises = await Promise.all(promises);

    // Populate resultMap with results
    allObjs.forEach((obj, i) => {
        const result = allResolvedPromises[i];
        if (result !== undefined) {
            resultMap[obj.$objectSpecifier] = result;
        }
    });

    return resultMap;
}
```

### 高级：在计算中进行本体过滤

对于每个对象都需要查询本体的更复杂情形，请参阅以下示例。
**注意：** 对于会在 Workshop 中填充 [Chart XY 小组件](/docs/foundry/workshop-widgets/xy-chart/)] 的 `TwoDimensionalAggregation`，情况亦然。您可以向 compute 传入类别字符串（分桶）列表，而不是对象实例列表。示例如下：

```typescript tab="TypeScript v1"
/**
 * An example of a function that computes the required value for the provided object.
 * For a given object, query the Ontology (filter for other objects, search-around to another object set, etc.)
 */
@Function()
private async computeForThisObject_filterOntology(obj: objectTypeA): Promise<Double> {
    // Create an object set by filtering on some properties
    const currObjectSet = await Objects.search().objectTypeB().filter(o => o.property.exactMatch(obj.exampleProperty));
    // Note: If there is an existing link between the ObjectTypes, an alternative would be:
    // const currObjectSet = await Objects.search().objectTypeA([obj]).searchAroundObjectTypeB();

    // Compute the aggregation for this object set
    return await this.computeMetric_B(currObjectSet);
}

@Function()
public async computeMetric_B(objs: ObjectSet<objectTypeB>): Promise<Double> {
    // Set up calls to different parts of the equation
    const promises = [this.sumValue(objs), this.sumValueIfPresent(objs)];

    // Execute all promises
    const allResolvedPromises = await Promise.all(promises);

    // Get values from the promises
    const sum = allResolvedPromises[0];
    const sumIfPresent = allResolvedPromises[1];

    // Perform calculation
    return sum / sumIfPresent;
}

@Function()
public async sumValue(objs: ObjectSet<objectTypeB>): Promise<Double> {
    // Sum the values of the objects
    const aggregation = await objs.sum(o => o.propertyToAggregateB);
    const firstBucketValue = aggregation.primaryKeys[0].value;
    return firstBucketValue;
}

@Function()
public async sumValueIfPresent(objs: ObjectSet<objectTypeB>): Promise<Double> {
    // Sum the object values if they are not null
    const aggregation = await objs.filter(o => o.metric.hasProperty()).sum(o => o.propertyToAggregateA);
    const firstBucketValue = aggregation.primaryKeys[0].value;
    return firstBucketValue;
}
```

```typescript tab="TypeScript v2"
import { Client, ObjectSet, ObjectSpecifier, Osdk } from "@osdk/client";
import { ObjectTypeA, ObjectTypeB } from "@ontology/sdk";
import { Double } from "@osdk/functions";

// Sum the values of the objects
async function sumValue(objs: ObjectSet<ObjectTypeB>): Promise<Double> {
    const aggregation = await objs.aggregate({
        $select: { "propertyToAggregateB:sum": "unordered" },
    });
    return aggregation.propertyToAggregateB.sum ?? 0;
}

// Sum the object values if they are not null
async function sumValueIfPresent(objs: ObjectSet<ObjectTypeB>): Promise<Double> {
    const aggregation = await objs
        .where({ metric: { $isNull: false } })
        .aggregate({ $select: { "propertyToAggregateA:sum": "unordered" } });
    return aggregation.propertyToAggregateA.sum ?? 0;
}

async function computeMetricB(objs: ObjectSet<ObjectTypeB>): Promise<Double> {
    // Set up calls to different parts of the equation and execute them in parallel
    const [sum, sumIfPresent] = await Promise.all([sumValue(objs), sumValueIfPresent(objs)]);

    // Perform calculation
    return sum / sumIfPresent;
}

/**
 * An example of a function that computes the required value for the provided object.
 * For a given object, query the Ontology (filter for other objects, pivot to another object set, etc.)
 */
async function computeForThisObjectFilterOntology(client: Client, obj: Osdk.Instance<ObjectTypeA, never, "exampleProperty">): Promise<Double> {
    // Create an object set by filtering on some properties
    const currObjectSet = client(ObjectTypeB).where({ property: { $eq: obj.exampleProperty } });
    // Note: If there is an existing link between the ObjectTypes, an alternative would be:
    // const currObjectSet = obj.$link.objectTypeB;

    // Compute the aggregation for this object set
    return await computeMetricB(currObjectSet);
}

/**
 * Takes an ObjectSet as input and generates a derived column, calling
 * computeForThisObjectFilterOntology for each object in parallel.
 */
export default async function getDerivedColumnFilterOntology(
    client: Client,
    objects: ObjectSet<ObjectTypeA>
): Promise<Record<ObjectSpecifier<ObjectTypeA>, Double>> {
    const resultMap: Record<ObjectSpecifier<ObjectTypeA>, Double> = {};

    const allObjs: Osdk.Instance<ObjectTypeA, never, "exampleProperty">[] = [];
    for await (const obj of objects.asyncIter({ $select: ["exampleProperty"] })) {
        allObjs.push(obj);
    }

    const results = await Promise.all(
        allObjs.map(obj => computeForThisObjectFilterOntology(client, obj))
    );
    allObjs.forEach((obj, i) => {
        resultMap[obj.$objectSpecifier] = results[i];
    });

    return resultMap;
}
```

### 转换为 TwoDimensionalAggregation

在 Workshop（低代码应用构建器）中使用 [Chart XY 小组件](/docs/foundry/workshop-widgets/xy-chart/) 时，你可以根据计算结果生成 `TwoDimensionalAggregation`：

```typescript tab="TypeScript v1"
@Function()
public async getDerivedColumn_parallel_asTwoDimensional(objects: ObjectSet<objectTypeA>, scalar: Double): Promise<TwoDimensionalAggregation<string>> {
    const resultMap: FunctionsMap<objectTypeA, Double> = await this.getDerivedColumn_parallel(objects, scalar);

    // Create a TwoDimensionalAggregation from the resultMap
    const aggregation: TwoDimensionalAggregation<string> = {
        // Map the entries (object -> Double) of resultMap to (string -> Double)
        buckets: Array.from(resultMap.entries()).map(([key, value]) => ({
            key: key.pkProperty, // Use the primary key property
            value
        })),
    };

    return aggregation;
}
```

```typescript tab="TypeScript v2"
import { ObjectSet, Osdk } from "@osdk/client";
import { ObjectTypeA } from "@ontology/sdk";
import { Double, TwoDimensionalAggregation } from "@osdk/functions";

export default async function getDerivedColumnParallelAsTwoDimensional(
    objects: ObjectSet<ObjectTypeA>,
    scalar: Double
): Promise<TwoDimensionalAggregation<string, Double>> {
    const allObjs: Osdk.Instance<ObjectTypeA, never, "exampleProperty">[] = [];
    for await (const obj of objects.asyncIter({ $select: ["exampleProperty"] })) {
        allObjs.push(obj);
    }

    // Reuses computeForThisObject from the parallel execution example above
    const allResolvedPromises = await Promise.all(allObjs.map(currObject => computeForThisObject(currObject, scalar)));

    // Create a TwoDimensionalAggregation, keyed by the primary key property, from the computed values
    return allObjs
        .map((obj, i) => ({ key: String(obj.$primaryKey), value: allResolvedPromises[i] }))
        .filter((bucket): bucket is { key: string; value: Double } => bucket.value !== undefined);
}
```
