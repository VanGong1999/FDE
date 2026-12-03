<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/typescript-v2-ontology-edits/
  原文标题: Documentation | TypeScript v2 > Ontology edits
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# Palantir 本体（Ontology）编辑

除了编写从本体读取数据的函数外，您还可以编写用于创建对象以及编辑对象属性和对象之间链接的函数。
本页介绍可在函数中使用的对象编辑 API。
有关编辑函数的工作方式，请参阅[概览页面](/docs/foundry/functions/edits-overview/)]。

要让函数中创建的编辑实际生效，本体编辑函数*必须配置为[基于函数的操作](/docs/foundry/action-types/function-actions-overview/)]*。
以这种方式配置操作后，您可以提供额外的元数据、配置权限，并在各种操作界面中访问该操作。
如[文档](/docs/foundry/functions/edits-overview/#when-edits-are-applied)]所述，在操作之外运行编辑函数不会实际修改任何对象数据。

标准本体编辑使用编辑批次。TypeScript v2 还支持[暂存写入](/docs/foundry/functions/typescript-v2-staged-writes/)]，可在函数内提供写后读保证：编辑会立即对同一次执行中的后续查询可见，嵌套的暂存写入函数调用也会共享这些编辑。当函数必须读取其刚刚写入的数据时，请使用暂存写入。暂存写入仍处于[测试版](/docs/foundry/platform-overview/development-life-cycle/)]开发阶段，可能尚不适用于您的环境。

:::callout{theme="warning" title="非预期的搜索结果会影响编辑批次，但不会影响暂存写入"}
使用编辑批次时，编辑对象后立即对其进行搜索可能会返回非预期结果。此注意事项不适用于暂存写入。有关详细信息，请参阅[注意事项](/docs/foundry/functions/edits-overview/#edits-and-object-search)]一节。
:::

## 定义编辑函数

编辑本体的函数必须使用 `@osdk/functions` 包导出的 `Edits` 类型，明确声明将要编辑的实体。以下示例声明了一个新类型，用于表示对 `Employee` 和 `Ticket` 对象类型的编辑，以及对 `Employee` 与 `Ticket` 之间链接类型的编辑。对多个实体的编辑需要使用 `|` 运算符连接。

```typescript tab="TypeScript v2"
import { Employee, Person, Ticket } from "@ontology/sdk";
import { Edits } from "@osdk/functions";

type OntologyEdit = Edits.Object<Employee> | Edits.Interface<Person> | Edits.Object<Ticket> | Edits.Link<Employee, "assignedTickets">;
```

随后，您必须声明该函数返回一个数组，其元素为新类型的编辑项。

```typescript tab="TypeScript v2"
export default function createNewTicketAndAssignToEmployee(): OntologyEdit[] {
    // ...
}
```

## 构造本体编辑批次

要在 TypeScript v2 函数中执行本体编辑，请先使用从 `@osdk/functions` 导出的 `createEditBatch` 函数构造本体编辑批次，并将先前声明的类型作为类型实参传入：

```typescript tab="TypeScript v2"
import { Employee, Ticket } from "@ontology/sdk";
import { Client } from "@osdk/client";
import { createEditBatch, Edits } from "@osdk/functions";

type OntologyEdit = Edits.Object<Employee> | Edits.Object<Ticket> | Edits.Link<Employee, "assignedTickets">;

export default function createNewTicketAndAssignToEmployee(client: Client): OntologyEdit[] {

    const batch = createEditBatch<OntologyEdit>(client);
    // ...
}
```

该批次用于跟踪函数中进行的所有编辑。

## 更新属性

### 对象属性

使用已创建的批次上可用的 `update` 方法来修改一个或多个对象属性：

```typescript tab="TypeScript v2"
batch.update(employee, { lastName: newName });
```

如果您尚未将 `employee` 对象实例加载到内存中，也可以通过引用该对象的 API 名称和主键来更新该对象实例：

```typescript tab="TypeScript v2"
batch.update({ $apiName: "Employee", $primaryKey: 23 }, { lastName: newName });
```

在同一次函数执行过程中，稍后访问 `employee` 的 `lastName` 属性值时，将*不会*反映您在编辑批处理上调用 `update` 时所做的更改。

有时，将一个对象类型实例的所有属性值复制到另一个实例会很有用。以下示例将 `employee2` 的属性值赋值给 `employee1`：

```typescript tab="TypeScript v2"
batch.update(employee1, employee2);
```

现有对象的主键属性值无法更新。

### 接口属性

您可以使用 `update` 方法，通过本体接口修改对象的接口属性。在以下示例中，`person` 的类型是本体接口，但其底层实例是一个实现了 `Person` 接口的对象。

`update` 方法对于对象类型和接口均接受两个参数。对于接口而言，这两个参数分别是要修改的接口和要修改的接口属性。

```typescript tab="TypeScript v2"
batch.update(person, { firstName: newFirstName });
```

由底层对象的主键属性实现的接口属性无法更新。

## 更新链接

对于多对多链接，可在已创建的批处理上使用 `link` 和 `unlink` 方法，在对象之间添加或删除链接。

```typescript tab="TypeScript v2"
// Assign an employee to an office.
batch.link(employee, "office", office);

// Unassign an office from an employee.
batch.unlink(employee, "office", office);
```

使用 `Edits.Link` 声明以这种方式编辑的每一种链接类型。第一个类型参数是您开始遍历的对象类型，第二个参数是在该对象类型上定义的链接类型 API 名称。有关添加和删除链接的完整示例，请参阅 [链接类型编辑](/docs/foundry/functions/edits-overview/#link-type-edits) 中的 TypeScript v2 标签页。

当链接类型可以有多个目标时，向 `link` 和 `unlink` 传入数组，以一次编辑多个链接。数组中的每个元素都会生成一项独立的链接编辑。

对于一对一链接和一对多链接，请使用已创建的批处理上提供的 `update` 方法来修改源对象的外键属性。在以下示例中，一对多链接由 `Ticket` 对象类型上的 `assignedEmployeeId` 外键属性提供支持，因此链接编辑属于对象编辑。在这种情况下，您只需声明 `Edits.Object<Ticket>`。

```typescript tab="TypeScript v2"
// Assign a ticket to an employee.
batch.update({ $apiName: "Ticket", $primaryKey: 13 }, { assignedEmployeeId: 52 });

// Unassign a ticket.
batch.update({ $apiName: "Ticket", $primaryKey: 13 }, { assignedEmployeeId: undefined });
```

与更新属性时一样，如果您之前未加载对象类型的具体实例，也可以使用 API 名称和主键引用链接的任一端。

```typescript tab="TypeScript v2"
// Assign a ticket to an employee.
batch.link({ $apiName: "Employee", $primaryKey: 23 }, "assignedTickets", { $apiName: "Ticket", $primaryKey: 12 });

// Unassign a ticket from an employee.
batch.unlink({ $apiName: "Employee", $primaryKey: 23 }, "assignedTickets", { $apiName: "Ticket", $primaryKey: 12 });
```

## 创建对象

### 对象

您可以使用编辑批处理上的 `create` 方法创建新对象。创建新对象时，必须为其主键指定一个值，也可以选择初始化其他属性。

在此示例中，我们创建一个具有指定 ID 的新 `Ticket` 对象，设置其 `dueDate` 属性，并通过修改 `assignedTickets` 链接将其分配给指定的 `Employee`。为简化 `dueDate` 新值的计算，我们使用 `luxon` 库。

```typescript tab="TypeScript v2"
import { Employee, Ticket } from "@ontology/sdk";
import { Client, Osdk } from "@osdk/client";
import { createEditBatch, Edits, Integer } from "@osdk/functions";
import { DateTime } from "luxon";

type OntologyEdit = Edits.Object<Employee> | Edits.Object<Ticket> | Edits.Link<Employee, "assignedTickets">;

export default function createNewTicketAndAssignToEmployee(
    client: Client,
    employee: Osdk.Instance<Employee>,
    ticketId: Integer,
): OntologyEdit[] {
    const batch = createEditBatch<OntologyEdit>(client);

    batch.create(Ticket, {
        ticketId,
        dueDate: DateTime.now().plus({ days: 7 }).toFormat('yyyy-MM-dd'),
    });

    // The new ticket does not exist in the Ontology as a concrete instance, but we can link it
    // by referencing its API name and primary key.
    batch.link(employee, "assignedTickets", { $apiName: "Ticket", $primaryKey: ticketId });

    return batch.getEdits();
}
```

### 接口

您可以通过接口创建新的对象实例：调用 `create` 方法，并指定接口、底层对象类型和一组接口属性。底层对象类型的主键属性必须实现所提供接口属性中的一项。

```typescript tab="TypeScript v2"
editBatch.create(Person, {
    $objectType: "Employee",
    firstName: "John",
    lastName: "Doe",
});
```

## 删除对象

### 对象

您可以在编辑批处理上调用 `delete` 方法来删除对象。

在此示例中，我们删除分配给指定员工的所有工单：

```typescript tab="TypeScript v2"
for await (const ticket of employee.$link.assignedTickets.asyncIter()) {
    batch.delete(ticket);
}
```

也可以使用主键而非对象实例来删除对象：

```typescript tab="TypeScript v2"
batch.delete({ $apiName: "Ticket", $primaryKey: 12 });
```

### 接口

您可以通过接口调用 `delete` 方法来删除对象。

```typescript tab="TypeScript v2"
batch.delete(person);
```

## 编辑结构体属性

对象类型和接口类型的本体结构体属性均可使用 TypeScript v2 函数进行编辑。[TypeScript v2 中的结构体类型](/docs/foundry/functions/types-reference/#structcustom-type) 使用 TypeScript 接口定义。函数中的结构体类型可用于编辑本体结构体属性，前提是其包含与该结构体属性相同的字段，且字段名称与本体结构体属性字段的 API 名称相匹配。

```typescript tab="TypeScript v2"
interface Address {
    street: string,
    city: string,
    state: string,
    country: string,
    zipcode: string,
}

export default function updateEmployeeAddress(
    client: Client,
    employee: Osdk.Instance<Employee>,
    newAddress: Address
): OntologyEdit[] {
    const batch = createEditBatch<OntologyEdit>(client);
    batch.update(employee, { address: newAddress });
    return batch.getEdits();
}
```
