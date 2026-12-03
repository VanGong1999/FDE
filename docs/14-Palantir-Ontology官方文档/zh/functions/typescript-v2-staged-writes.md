<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/typescript-v2-staged-writes/
  原文标题: Documentation | TypeScript v2 > Staged writes
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 暂存写入 \[测试版\]

:::callout{theme="neutral" title="测试版"}
暂存写入仍处于 [测试版](/docs/foundry/platform-overview/development-life-cycle/)开发阶段，您当前注册的环境可能尚不支持此功能。功能在积极开发期间可能发生变化。如需申请访问权限，请联系 Palantir 支持团队。 <br><br>
实时预览和已发布函数预览仅在 Code Repositories 中受支持，在本地开发环境或 VS Code 工作区环境中不受支持。
:::

本页介绍 TypeScript v2 函数中的暂存写入。有关 Python，请参阅 [Python 函数中的暂存写入](/docs/foundry/functions/python-staged-writes/)。

暂存写入为编辑 Palantir 本体（Ontology）中对象的函数提供了一种额外的执行模型。与通过常规 [本体编辑函数](/docs/foundry/functions/typescript-v2-ontology-edits/)进行的编辑不同，暂存写入函数：

* 为函数内应用的本体编辑提供写后读保证。函数内应用的所有编辑都会被暂存，并反映在函数后续执行的本体查询和聚合结果中。
* 允许嵌套调用其他进行本体编辑的暂存写入函数。

本页介绍如何编写暂存写入函数，并说明其独有特性。有关编辑函数的工作原理，请参阅 [概述页面](/docs/foundry/functions/edits-overview/)。

## 与常规本体编辑函数的关键区别

暂存写入函数与常规编辑函数存在若干重要差异。

### 写后读保证

在暂存写入函数中，读取的任何本体数据都会反映该函数中先前进行的所有编辑（以及同一次操作执行期间，调用该函数的暂存写入函数中进行的所有编辑）。此类编辑仅处于暂存状态，其他用户发出的查询以及执行上下文之外的函数均看不到它们。这样，您就可以在函数内部使用搜索请求和聚合来查询本体，且所有暂存编辑都会反映在查询结果中。

### 无需在函数结束时返回编辑

常规 Python 和 TypeScript V2 本体编辑函数要求将批处理形式的本体编辑作为函数返回值返回，才能应用这些编辑。在暂存写入函数中，本体编辑会自动暂存，并在操作完成、函数执行结束时应用到本体。这样，函数返回值就无需再用于返回编辑，可以用来向调用方返回其他信息。

例如，您可以执行一个操作，该操作会运行 TypeScript V2 暂存写入函数，后者随后进行一些编辑，并进一步调用 AIP 逻辑函数。AIP 逻辑函数发出的查询将返回 TypeScript V2 函数中所做的本体更改；AIP 逻辑函数所做的任何额外编辑都会并入同一组暂存编辑，无需作为逻辑函数的返回值返回。操作完成后，所有暂存编辑都会自动应用。

### 原子执行

暂存写入函数内的所有操作（包括查询、函数调用和 AIP 逻辑执行）都会统一暂存相应的编辑。这些暂存编辑会在函数成功完成后提交（即应用到本体）。如果函数抛出错误，本体将保持不变，并且所有暂存编辑都会在操作重试该函数之前被丢弃。

### `WriteableClient`

暂存写入函数使用 `WriteableClient`，而不是标准的 `Client`。`WriteableClient` 提供了直接创建、更新和删除对象的方法，无需构建编辑批处理。

## 定义暂存写入函数

暂存写入函数必须使用从 `@osdk/functions` 包导出的 `Edits` 类型明确声明将要编辑的实体。第一个参数必须是 `WriteableClient<T>`，其中 `T` 是该函数将执行的所有编辑类型的联合类型。返回值不再限定为编辑操作数组，因此可以返回任意值。以下示例声明了一个将编辑 `Employee` 对象类型的函数：

```typescript tab="TypeScript v2"
import { Employee } from "@ontology/sdk";
import { Edits, Integer } from "@osdk/functions";
import { WriteableClient } from "@osdk/functions/experimental";

type OntologyEdit = Edits.Object<Employee>;

export default async function assignTicket(
    client: WriteableClient<OntologyEdit>,
    employeeId: string,
    ticketId: string
): Promise<Integer> {
    // ...
}
```

## 创建对象

使用 `WriteableClient` 上的 `create` 方法创建新对象。必须指定对象类型并提供主键值，以及要初始化的任何其他属性。

```typescript tab="TypeScript v2"
import { Employee } from "@ontology/sdk";
import { Edits } from "@osdk/functions";
import { WriteableClient } from "@osdk/functions/experimental";

type OntologyEdit = Edits.Object<Employee>;

async function createEmployee(
    client: WriteableClient<OntologyEdit>,
    employeeId: string,
    firstName: string,
    lastName: string
): Promise<Integer> {
    await client.create(Employee, {
        employeeId: employeeId,
        firstName: firstName,
        lastName: lastName
    });

    return employeeId;
}

export default createEmployee;
```

### 使用生成的 ID 创建

当需要生成 ID 并立即使用时：

```typescript tab="TypeScript v2"
import { Ticket } from "@ontology/sdk";
import { Edits, Integer } from "@osdk/functions";
import { WriteableClient } from "@osdk/functions/experimental";
import { randomUUID } from "crypto";

type OntologyEdit = Edits.Object<Ticket>;

async function createTicket(
    client: WriteableClient<OntologyEdit>,
    title: string
): Promise<string> {
    const ticketId = randomUUID();

    await client.create(Ticket, {
        ticketId: ticketId,
        title: title,
        status: "open"
    });

    return ticketId;
}

export default createTicket;
```

## 更新对象

### 对象属性

使用 `WriteableClient` 上的 `update` 方法修改对象属性：

```typescript tab="TypeScript v2"
await client.update(employee, { lastName: newName });
```

也可以通过引用对象的 API 名称和主键来更新对象：

```typescript tab="TypeScript v2"
await client.update({ $apiName: "Employee", $primaryKey: 23 }, { lastName: newName });
```

暂存写入函数不支持接口编辑。

## 删除对象

可以调用 `WriteableClient` 上的 `delete` 方法删除对象：

```typescript tab="TypeScript v2"
await client.delete(ticket);
```

也可以使用主键而不是对象实例来删除对象：

```typescript tab="TypeScript v2"
await client.delete({ $apiName: "Ticket", $primaryKey: 12 });
```

## 创建或删除链接

使用 `WriteableClient` 上的 `link` 和 `unlink` 方法在对象之间添加或移除多对多链接：

```typescript tab="TypeScript v2"
// Assign a ticket to an employee
await client.link(employee, "assignedTickets", ticket);

// Unassign a ticket from an employee
await client.unlink(employee, "assignedTickets", ticket);
```

也可以通过 API 名称和主键引用链接的任意一侧：

```typescript tab="TypeScript v2"
await client.link(
    { $apiName: "Employee", $primaryKey: 23 },
    "assignedTickets",
    { $apiName: "Ticket", $primaryKey: 12 }
);
```

若要编辑一对多链接，请通过创建或更新对象编辑操作来修改外键属性。

## 暂存写入函数中的写后读

```typescript tab="TypeScript v2"
import { Employee, Ticket } from "@ontology/sdk";
import { Edits, Integer } from "@osdk/functions";
import { WriteableClient } from "@osdk/functions/experimental";
import { randomUUID } from "crypto";

type OntologyEdit = Edits.Object<Ticket> | Edits.Link<Employee, "assignedTickets">;

async function assignTicketAndCheckWorkload(
    client: WriteableClient<OntologyEdit>,
    employeeId: Integer,
    title: string
): Promise<{ ticketId: string, totalAssignedTickets: number }> {
    const ticketId = randomUUID();

    // Create the ticket
    await client.create(Ticket, {
        ticketId: ticketId,
        title: title,
        status: "open"
    });

    // Assign the ticket to the employee
    await client.link(
        { $apiName: "Employee", $primaryKey: employeeId },
        "assignedTickets",
        { $apiName: "Ticket", $primaryKey: ticketId }
    );

    // Query the employee's total workload including the newly assigned ticket.
    // This works because of the read-after-write guarantee.
    // A where clause filters an object type's own properties, so traverse the
    // assignedTickets link with pivotTo() before filtering on Ticket.
    const result = await client(Employee)
        .where({ employeeId: { $eq: employeeId } })
        .pivotTo("assignedTickets")
        .where({ status: { $eq: "open" } })
        .aggregate({ $select: { $count: "unordered" } });

    return {
        ticketId: ticketId,
        totalAssignedTickets: result.$count
    };
}

export default assignTicketAndCheckWorkload;
``` 的主要优势之一，是能够在同一次执行中读取刚刚写入的数据。这对于实现需要立即保持一致性的工作流非常有用。

```typescript tab="TypeScript v2"
import { Employee, Ticket } from "@ontology/sdk";
import { Edits, Integer } from "@osdk/functions";
import { WriteableClient } from "@osdk/functions/experimental";
import { randomUUID } from "crypto";

type OntologyEdit = Edits.Object<Ticket> | Edits.Link<Employee, "assignedTickets">;

async function assignTicketAndCheckWorkload(
    client: WriteableClient<OntologyEdit>,
    employeeId: Integer,
    title: string
): Promise<{ ticketId: string, totalAssignedTickets: number }> {
    const ticketId = randomUUID();

    // Create the ticket
    await client.create(Ticket, {
        ticketId: ticketId,
        title: title,
        status: "open"
    });

    // Assign the ticket to the employee
    await client.link(
        { $apiName: "Employee", $primaryKey: employeeId },
        "assignedTickets",
        { $apiName: "Ticket", $primaryKey: ticketId }
    );

    // Query the employee's total workload including the newly assigned ticket.
    // This works because of the read-after-write guarantee.
    // A where clause filters an object type's own properties, so traverse the
    // assignedTickets link with pivotTo() before filtering on Ticket.
    const result = await client(Employee)
        .where({ employeeId: { $eq: employeeId } })
        .pivotTo("assignedTickets")
        .where({ status: { $eq: "open" } })
        .aggregate({ $select: { $count: "unordered" } });

    return {
        ticketId: ticketId,
        totalAssignedTickets: result.$count
    };
}

export default assignTicketAndCheckWorkload;
```

## 从暂存写入函数调用其他函数

在暂存写入函数中调用其他函数或查询时，这些操作会参与同一组暂存编辑。任何读取操作都会反映本次执行中先前暂存的编辑，而被调用函数所做的任何编辑也会添加到同一组暂存编辑中。这适用于：

* 其他 TypeScript 暂存写入函数
* AIP 逻辑函数
* 本体查询

如果顶层函数成功完成，则嵌套调用中暂存的所有编辑都会一并提交。如果任何调用抛出异常，则整批编辑都会回滚。

在以下示例中，`assignTicket` 是从同一存储库发布的独立暂存写入函数。`bulkAssignTickets` 通过 OSDK 生成的 `$Queries` 导入调用它；每次调用都会将其编辑添加到同一组暂存编辑中。

```typescript tab="TypeScript v2"
import { Employee, Ticket, $Queries } from "@ontology/sdk";
import { Edits, Integer } from "@osdk/functions";
import { WriteableClient } from "@osdk/functions/experimental";

type OntologyEdit = Edits.Object<Ticket> | Edits.Link<Employee, "assignedTickets">;

async function bulkAssignTickets(
    client: WriteableClient<OntologyEdit>,
    employeeId: Integer,
    ticketIds: string[]
): Promise<Integer> {
    let assignedCount = 0;

    for (const ticketId of ticketIds) {
        // Each call to `assignTicket` stages its edits alongside those of
        // the calling function.
        await client($Queries.assignTicket).executeFunction({
            employeeId: employeeId,
            ticketId: ticketId,
        });

        assignedCount++;
    }

    // All staged edits across the nested calls will be committed together
    // when the top-level function completes.
    return assignedCount;
}

export default bulkAssignTickets;
```

## 执行生命周期

了解暂存编辑在何时提交，对于构建可靠的函数非常重要：

1. **函数执行：**所有操作（创建、更新、删除、读取、嵌套函数调用）都会暂存到 Palantir 本体（Ontology）中。函数本身及其所有嵌套函数均可看到这些操作，但在提交之前，这些操作不会出现在当前执行范围之外。
2. **提交：**如果函数成功完成，所有暂存的编辑都会在操作结束前提交。
3. **出错时回滚：**如果函数抛出错误，本体将保持不变，所有暂存的编辑都会被丢弃。随后，操作会重试该函数。

```typescript tab="TypeScript v2"
import { Employee } from "@ontology/sdk";
import { Edits, Integer } from "@osdk/functions";
import { WriteableClient } from "@osdk/functions/experimental";

async function updateEmployeeWithValidation(
    client: WriteableClient<Edits.Object<Employee>>,
    employeeId: Integer,
    newSalary: number
): Promise<Integer> {
    // Validate input
    if (newSalary < 0) {
        // Staged edits will be discarded
        throw new Error("Salary cannot be negative");
    }

    // Update the employee
    await client.update(
        { $apiName: "Employee", $primaryKey: employeeId },
        { salary: newSalary }
    );

    // If we reach here, all staged edits will be committed atomically
}

export default updateEmployeeWithValidation;
```
