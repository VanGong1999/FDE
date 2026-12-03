<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/api-ontology-edits/
  原文标题: Documentation | TypeScript v1 > Ontology edits
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 本体编辑

:::callout{theme="success"}
以下文档专适用于 TypeScript v1 函数。有关此页面的 TypeScript v2 版本，请参阅[本体编辑](/docs/foundry/functions/typescript-v2-ontology-edits/)。如需更多[强大的功能](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)（包括对 Ontology SDK 和可配置资源请求的支持），建议[迁移到 TypeScript v2](/docs/foundry/functions/typescript-v2-migration/)。
:::

除了编写基于本体返回派生值的函数外，您还可以编写用于编辑本体中对象之间属性和链接的函数。本页面介绍函数中可用的对象编辑 API。有关编辑函数的工作原理，请参阅[概述页面](/docs/foundry/functions/edits-overview/)。

若要在实际业务场景中使用，**本体编辑函数必须配置为操作**，即[函数支持的操作](/docs/foundry/action-types/function-actions-overview/)。以此方式配置操作后，您可以提供额外的元数据、配置权限，并在各种业务界面中访问该操作。如[文档](/docs/foundry/functions/edits-overview/#when-edits-are-applied)所述，在操作之外运行编辑函数不会实际修改任何对象数据。

:::callout{theme="warning"}
编辑对象后对其进行搜索可能会返回意外结果。有关详细信息，请参阅[注意事项](/docs/foundry/functions/edits-overview/#edits-and-object-search)部分。
:::

## 声明编辑函数

编辑本体的函数必须满足以下条件：

* 使用从 `@foundry/functions-api` 导入的 `@OntologyEditFunction()` 装饰器进行装饰
* 使用从 `@foundry/functions-api` 导入的 `@Edits([object type])` 装饰器进行装饰，以指定将要编辑的对象类型
* 具有明确的 `void` 返回类型

## 更新属性

只需为对象重新赋值属性值，即可编辑属性值。例如：

```typescript
employee.lastName = newName;
```

如果稍后在同一次函数执行中访问 `lastName` 属性值，将返回您刚设置的新值。

对象的[数组属性](/docs/foundry/functions/api-objects-links/#array-properties)使用 `ReadOnlyArray` 类型生成。要修改数组，请先创建该数组的副本，修改副本，然后更新属性：

```typescript
// Copy to a new array
let arrayCopy = [...myObject.myArrayProperty];
// Now you can modify the copied array
arrayCopy.push(newItem);
// Then overwrite the property value
myObject.myArrayProperty = arrayCopy;
```

您无法更新现有对象的主键属性值。

## 更新链接

`SingleLink` 和 `MultiLink` 接口提供了多种可用于更新链接的方法：

```typescript
// Set an Employee's supervisor
employee.supervisor.set(newSupervisor);

// Clear an Employee's supervisor
employee.supervisor.clear();

// Add a new report to the given employee
employee.reports.add(newReport);

// Remove an old report associated with the given employee
employee.reports.remove(oldReport);
```

与更新属性一样，在链接更新后访问这些链接时，将反映您所做的更新。

## 创建对象

您可以使用从 `@foundry/ontology-api` 获取的 `Objects.create()` 接口创建新对象。创建新对象时，必须为其主键指定一个值。

在此示例中，我们创建一个具有给定 ID 的新 Ticket 对象，设置其 `dueDate` 属性，并通过修改 `assignedTickets` 链接将其分配给给定的 Employee。

```typescript
import { OntologyEditFunction, Edits } from "@foundry/functions-api";
import { Employee, Objects, Tickets } from "@foundry/ontology-api";

export class TicketActionFunctions {
    @Edits(Employee, Tickets)
    @OntologyEditFunction()
    public createNewTicketAndAssignToEmployee(employee: Employee, ticketId: Integer): void {
        const newTicket = Objects.create().ticket(ticketId);

        newTicket.dueDate = LocalDate.now().plusDays(7);

        employee.assignedTickets.add(newTicket);
    }
}
```

## 删除对象

您可以调用 `.delete()` 方法来删除对象。

在此示例中，我们删除分配给指定员工的所有工单。

```typescript
const tickets = employee.tickets.all();
tickets.forEach(ticket => ticket.delete());
```

## 如何捕获编辑

执行本体编辑函数时，对对象的所有更新都会由函数基础设施捕获，并在函数执行结束时返回。这包括通过 `Objects.create()` API 新建对象、对所有属性的更新以及对对象的删除。

系统会智能合并编辑，以便在操作中应用最少量的编辑。例如，如果您创建一个新对象并随后更新其属性，则只会返回一个包含属性更新的 **创建对象** 编辑。同样，更新现有对象的多个属性时，只会返回一个包含所有属性编辑的 **更新对象** 编辑。删除对象会清除删除之前进行的所有其他属性编辑。整个函数必须成功执行，才能生成编辑列表，并将其传递给执行原子事务的操作服务。

捕获的本体编辑会作为列表从函数执行结果中返回，因此本体编辑函数的返回类型必须是 `void` 或 `Promise<void>`。函数执行时，其实际返回类型是本体编辑列表，因此无法同时返回其他值。

在单次函数执行的整个生命周期内，所有编辑都会捕获到同一个编辑存储中。这意味着，即使辅助函数未发布为本体编辑函数，也可以调用这些函数来创建、更新或删除对象。例如：

```typescript
export class HelperEditFunctions {
    @Edits(ObjectA, ObjectB)
    @OntologyEditFunction()
    public createAndLink(): void {
        const objectA = this.createObjectA();
        const objectB = this.createObjectB();
        objectA.linkToB.set(objectB);
    }

    /**
     * Even though these helper functions are not annotated with @OntologyEditFunction(),
     * they can create new objects for use in other edit functions.
     */
    private createObjectA(): ObjectA {
        const objectA = Objects.create().objectA(this.generateRandomId());
        objectA.prop1 = "example";
        objectA.prop2 = 42;
        return objectA;
    }

    private createObjectB(): ObjectB {
        const objectB = Objects.create().objectB(this.generateRandomId());
        objectB.prop1 = "another example";
        return objectB;
    }

    /* Generate your primary keys as needed. For example,
    import { Uuid } from "@foundry/functions-utils";
    private generateRandomId(){
       return Uuid.random();
    }
    */
}
```

## 读取已编辑的值

在函数中进行编辑后，函数基础设施会在您读取值时返回编辑后的值。例如，设置对象的某个属性后再读取该属性，将返回新值：

```
airplane.departureTime = newDepartureTime;
console.log(airplane.departureTime); // Will log newDepartureTime
```

删除对象会将其从搜索结果中移除，并阻止对该对象属性的访问。

## `@Edits` 装饰器

操作可能需要溯源信息来执行权限控制。为了向操作提供这些信息，可以使用 `@Edits` 装饰器，并指定函数为其返回编辑的对象类型。

使用 `@Edits` 装饰器时，请注意以下几点：

* 编辑属性时，应声明被编辑对象的类型。
* 编辑一对一或一对多链接时，应声明包含外键属性的对象类型。
* 编辑连接表链接时，应同时声明源对象类型和目标对象类型。

:::callout{theme="warning"}
函数会对代码执行静态分析，以自动检测引用的对象类型。然而，静态分析*可能无法*正确检测到引用。我们强烈建议始终使用 `@Edits` 装饰器，提供有关所引用对象类型的溯源信息。
:::

对于以下示例，函数会编辑对象类型 `Employee` 和 `Aircraft`：

```typescript
import { OntologyEditFunction } from "@foundry/functions-api";
import { Employee, Aircraft, Objects } from "@foundry/ontology-api";

export class MyOntologyEditFunction {
    @Edits(Aircraft, Employee)
    @OntologyEditFunction()
    public myFunction(): void {
        const x = Objects.search().aircraft().all()[0];
        x.businessCapacity = 3;
        const y = Objects.search().employee().all()[0];
        y.department = "HR";
    }
}
```

如果通过 `Objects.search()` API，使用编辑操作未更改的标识符（例如主键）检索（或物化）先前编辑的对象，将返回编辑后的值。这是因为 Functions 基础设施会在对象物化时将待处理的编辑应用到该对象上。相比之下，对所编辑的值进行过滤、周边搜索或聚合时，在函数执行完成之前不会反映该编辑。有关详细信息，请参阅 [编辑与对象搜索](/docs/foundry/functions/edits-overview/#edits-and-object-search)]。

```typescript
import { OntologyEditFunction } from "@foundry/functions-api";
import { Employee, Objects } from "@foundry/ontology-api";

export class CaveatEditFunctions {
    @Edits(Employee)
    @OntologyEditFunction()
    public async editAndSearch(): Promise<void> {
        const employeeOne = Objects.search().employee().filter(e => e.id.exactMatch(1)).all()[0];
        employeeOne.name = "Bob";

        // Retrieve the already edited object
        const employeeOneAgain = Objects.search().employee().filter(e => e.id.exactMatch(1)).all()[0];
        console.log(employeeOneAgain.name); // Prints "Bob"
    }
}
```
