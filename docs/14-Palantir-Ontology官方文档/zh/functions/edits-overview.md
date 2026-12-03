<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/edits-overview/
  原文标题: Documentation | Language-agnostic features > Ontology edits
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 本体编辑

**本体编辑**是创建、修改或删除对象的操作。函数支持返回[本体编辑](/docs/foundry/functions/types-reference/#ontology-edit)，供[基于函数的操作](/docs/foundry/action-types/function-actions-overview/)使用。

* TypeScript v1 函数使用 `@OntologyEditFunction` 装饰器编写，该装饰器提供特殊语义以简化代码。TypeScript v1 函数还使用 [`@Edits` 装饰器](/docs/foundry/functions/api-ontology-edits/#the-edits-decorator)，为操作提供溯源信息，操作可以使用这些信息来[执行权限检查](/docs/foundry/action-types/permissions/)。您可以使用[验证本体编辑](/docs/foundry/functions/unit-test-ontology-edits/)提供的 API，为 TypeScript v1 本体编辑函数编写单元测试。
* TypeScript v2 函数使用从 `@osdk/functions` 包导出的 [`createEditBatch`](/docs/foundry/functions/typescript-v2-ontology-edits/#construct-an-ontology-edits-batch) 函数编写。这些函数依赖 `Edits` 类型为操作提供溯源信息。
* Python 函数通过使用从本体 SDK 导出的 [`FoundryClient`](/docs/foundry/functions/python-ontology-edits/#construct-an-ontology-edits-container) 创建编辑容器来编写。这些函数依赖 [`@function`](/docs/foundry/functions/python-ontology-edits/#define-an-edit-function) 装饰器的 `edits` 参数为操作提供溯源信息。

### 链接类型编辑

在两个对象之间添加或移除链接属于本体编辑，与创建对象或更改属性值一样。若要获得完整的溯源信息，请声明多对多链接编辑；对于一对一和一对多链接，则声明对持有外键的对象类型的编辑。

在以下示例中，`assignedTickets` 是从 `Employee` 对象类型指向 `Ticket` 对象类型的多对多链接类型。该函数为一个工单添加链接，并移除另一个工单的链接。

```typescript tab="TypeScript v1"
import { Edits, OntologyEditFunction } from "@foundry/functions-api";
import { Employee, Ticket } from "@foundry/ontology-api";

export class TicketLinkFunctions {
    @Edits(Employee, Ticket)
    @OntologyEditFunction()
    public reassignTicket(employee: Employee, ticketToAssign: Ticket, ticketToUnassign: Ticket): void {
        employee.assignedTickets.add(ticketToAssign);
        employee.assignedTickets.remove(ticketToUnassign);
    }
}
```

```typescript tab="TypeScript v2"
import { Employee, Ticket } from "@ontology/sdk";
import { Client, Osdk } from "@osdk/client";
import { createEditBatch, Edits } from "@osdk/functions";

type OntologyEdit = Edits.Link<Employee, "assignedTickets">;

export default function reassignTicket(
    client: Client,
    employee: Osdk.Instance<Employee>,
    ticketToAssign: Osdk.Instance<Ticket>,
    ticketToUnassign: Osdk.Instance<Ticket>,
): OntologyEdit[] {
    const batch = createEditBatch<OntologyEdit>(client);

    batch.link(employee, "assignedTickets", ticketToAssign);
    batch.unlink(employee, "assignedTickets", ticketToUnassign);

    return batch.getEdits();
}
```

```python tab="Python"
from functions.api import OntologyEdit, OntologyLinkType, function
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Employee, Ticket

@function(edits=[OntologyLinkType(Employee, "assignedTickets")])
def reassign_ticket(
    employee: Employee,
    ticket_to_assign: Ticket,
    ticket_to_unassign: Ticket,
) -> list[OntologyEdit]:
    ontology_edits = FoundryClient().ontology.edits()

    editable_employee = ontology_edits.objects.Employee.edit(employee)
    editable_employee.assigned_tickets.add(ticket_to_assign)
    editable_employee.assigned_tickets.remove(ticket_to_unassign)

    return ontology_edits.get_edits()
```

本文档其余部分将介绍 Palantir 本体（Ontology）编辑函数在幕后如何工作，以帮助你更好地理解底层基础设施。

### 编辑何时生效

关于本体编辑函数，常见的一个误解是：运行它们是否会更新本体中的对象。在 **Authoring** 的函数助手中运行本体编辑函数时，编辑不会应用到实际对象上。使用函数更新对象的唯一方式，是配置一个操作来使用该函数，如[由函数支持的操作](/docs/foundry/action-types/function-actions-overview/)文档所述。

这意味着，你可以在函数助手中自由运行本体编辑函数，针对各种输入验证结果，而无需担心对象本身会被更新。


### 注意事项

#### 编辑与对象搜索

对对象和链接的更改会在函数执行完毕*之后*传播到对象集 API。这意味着，任何结果依赖于已编辑值的 `Objects.search()` 查询（例如对您编辑的属性或链接进行过滤、周边搜索或聚合）都会使用旧的对象、属性和链接，因此可能无法反映对本体所做的编辑，包括创建和删除。您的函数需要手动处理这种情况。

这不同于获取您已经编辑过的特定对象，例如按主键获取。在这种情况下，函数基础设施会在对象实例化时应用待处理的编辑，因此会返回编辑后的属性值和链接值。示例请参阅[@Edits 装饰器](/docs/foundry/functions/api-ontology-edits/#the-edits-decorator)。

在以下示例中，假设存在一个 ID 为 1 的 Employee。

```typescript tab="TypeScript v1"
import { OntologyEditFunction, Edits } from "@foundry/functions-api";
import { Employee, Objects } from "@foundry/ontology-api";

export class CaveatEditFunctions {
    @Edits(Employee)
    @OntologyEditFunction()
    public async editAndSearch(): Promise<void> {
        const employeeOne = Objects.search().employee().filter(e => e.id.exactMatch(1)).all()[0];
        employeeOne.name = "Bob";

        const count = await Objects.search().employee().filter(e => e.name.exactMatch("Bob")).count() ?? -1;
        console.log(count);
        // Expected: 1, Actual: 0
    }
}
```

```typescript tab="TypeScript v2"
import { Client } from "@osdk/client";
import { Employee } from "@ontology/sdk";
import { Edits, createEditBatch } from "@osdk/functions";

type OntologyEdit = Edits.Object<Employee>;

async function editAndSearch(client: Client): Promise<OntologyEdit[]> {
    const batch = createEditBatch<OntologyEdit>(client);

    const employeeOne = await client(Employee).fetchOne(1);
    batch.update(employeeOne, { name: "Bob" });

    const count = await client(Employee)
        .where({
            name: {
                $eq: "Bob"
            }
        })
        .aggregate({
            $select: {
                $count: "unordered"
            }
        })
        .then(response => response.$count);
    console.log(count);
    // Expected: 1, Actual: 0

    return batch.getEdits();
}

export default editAndSearch;
```

```python tab="Python"
from functions.api import function, OntologyEdit
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Employee

@function(edits=[Employee])
def edit_and_search() -> list[OntologyEdit]:
    client = FoundryClient()
    ontology_edits = client.ontology.edits()

    employee = client.ontology.objects.Employee.get(1)
    editable_employee = ontology_edits.objects.Employee.edit(employee)
    editable_employee.name = "Bob"

    count = client.ontology.objects.Employee.where(Employee.object_type.name == "Bob").count().compute()
    print(count)
    # Expected: 1, Actual: 0

    return ontology_edits.get_edits()
```

#### 在 Automate 中应用本体编辑

[Automate](/docs/foundry/automate/overview/) 不会应用用作 effect 的函数所返回的编辑。要通过自动化应用本体编辑，请改用由函数支持的操作。有关详细信息，请参阅[函数 effect](/docs/foundry/automate/effect-function/)。

#### 由函数支持的操作中的可选数组

在代码存储库中运行 `@OntologyEditFunction` 时，省略的可选数组会被处理为 `undefined`；但通过操作执行函数时，这些数组会作为空数组传入。
