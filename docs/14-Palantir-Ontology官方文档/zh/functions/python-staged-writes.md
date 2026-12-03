<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/python-staged-writes/
  原文标题: Documentation | Python > Staged writes
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# Python 中的暂存写入 \[测试版\]

:::callout{theme="neutral" title="Beta"}
暂存写入仍处于 [测试版](/docs/foundry/platform-overview/development-life-cycle/)开发阶段。在开发期间，功能可能会发生变化。 <br><br>
实时预览和已发布函数预览仅受 Code Repositories 支持，不能用于本地开发或 VS Code 工作区环境。
:::

暂存写入为用于编辑 Palantir 本体（Ontology）中对象的 Python 函数提供了一种额外的执行模型。与常规的 [Python 本体编辑函数](/docs/foundry/functions/python-ontology-edits/)不同，暂存写入函数：

* 为函数中应用的本编辑提供写后读保证。函数内应用的所有编辑都会被暂存，并反映在函数后续的本体查询和聚合中。
* 允许嵌套调用其他会对本体进行编辑的暂存写入函数。

本页介绍如何在 Python 中编写暂存写入函数，并说明其特有属性。有关 TypeScript v2，请参阅 [TypeScript v2 函数中的暂存写入](/docs/foundry/functions/typescript-v2-staged-writes/)。有关编辑函数工作方式的更多详细信息，请参阅 [本体编辑概述](/docs/foundry/functions/edits-overview/)。

## 与常规本体编辑函数的主要区别

暂存写入函数在几个重要方面不同于常规编辑函数。

### 写后读保证

在暂存写入函数内读取的任何本体数据，都会反映此前在函数中完成的所有编辑，以及同一次操作执行中调用方暂存写入函数所做的所有编辑。这些编辑仅处于暂存状态，对执行上下文之外的其他用户或函数不可见。你可以在函数内使用搜索请求和聚合来查询本体，结果将反映所有此前暂存的编辑。

### 无需返回编辑

常规 Python 本体编辑函数必须返回一批本体编辑，才能应用这些编辑。暂存写入函数会自动暂存其编辑，并在操作完成时将其应用到本体。函数可以返回任意受支持的函数类型，而无需返回编辑。

### 原子执行

暂存写入函数内的所有操作（包括查询、函数调用和 AIP 逻辑执行）会共同暂存其编辑。函数成功完成后，这些编辑会提交至本体。如果函数抛出错误，本体将保持不变；在操作重试该函数之前，所有暂存编辑都会被丢弃。

### `WriteableClient`

Python 暂存写入函数使用生成的 `WriteableClient`，而不是标准的 `FoundryClient`。使用 `WriteableClient` 构造暂存写入容器。该容器提供与常规 Python 编辑容器相同的对象编辑和链接编辑 API，但你无需从函数中返回其编辑。

## 定义暂存写入函数

要定义 Python 暂存写入函数：

* 在 `@function` 装饰器中设置 `beta=True`。
* 使用装饰器的 `edits` 参数声明函数可以编辑的每一种对象类型和链接类型，包括通过嵌套函数调用间接编辑的类型。要声明链接编辑，请使用 `OntologyLinkType(SourceObjectType, "linkApiName")`。
* 使用生成的 `WriteableClient` 类型为第一个参数添加类型标注。函数运行时会注入一个客户端，其中包含操作执行的事务上下文，因此不要在函数中构造该客户端。
* 返回任意受支持的函数类型。

以下函数声明并应用对 `Employee` 对象类型的一次编辑：

```python
from functions.api import Integer, function
from ontology_sdk import WriteableClient
from ontology_sdk.ontology.objects import Employee

@function(beta=True, edits=[Employee])
def update_employee_last_name(
    client: WriteableClient,
    employee_id: Integer,
    new_last_name: str,
) -> Integer:
    staged_writes = client.ontology.staged_writes()
    editable_employee = staged_writes.objects.Employee.edit(employee_id)
    editable_employee.last_name = new_last_name
    return employee_id
```

将暂存写入函数配置为[基于函数的操作](/docs/foundry/action-types/function-actions-overview/)]，以应用其中的编辑。

## 创建对象

在暂存写入容器上调用对象类型的 `create` 方法。您必须提供对象的主键，并且可以在同一次调用中初始化其他属性：

```python
from functions.api import function
from ontology_sdk import WriteableClient
from ontology_sdk.ontology.objects import Employee

@function(beta=True, edits=[Employee])
def create_employee(
    client: WriteableClient,
    employee_id: str,
    first_name: str,
    last_name: str,
) -> str:
    staged_writes = client.ontology.staged_writes()
    staged_writes.objects.Employee.create(
        employee_id=employee_id,
        first_name=first_name,
        last_name=last_name,
    )
    return employee_id
```

### 创建带有生成 ID 的对象

您可以生成主键、创建对象，并返回该键，或在同一次执行的后续步骤中使用该键：

```python
from uuid import uuid4

from functions.api import function
from ontology_sdk import WriteableClient
from ontology_sdk.ontology.objects import Ticket

@function(beta=True, edits=[Ticket])
def create_ticket(client: WriteableClient, title: str) -> str:
    ticket_id = str(uuid4())
    staged_writes = client.ontology.staged_writes()
    staged_writes.objects.Ticket.create(
        ticket_id=ticket_id,
        title=title,
        status="open",
    )
    return ticket_id
```

## 更新对象

在暂存写入容器上调用对象类型的 `edit` 方法。您可以传入对象或其主键，然后为可编辑对象赋予新的属性值：

```python
staged_writes = client.ontology.staged_writes()
editable_employee = staged_writes.objects.Employee.edit(employee)
editable_employee.last_name = new_name

editable_employee = staged_writes.objects.Employee.edit(23)
editable_employee.last_name = new_name
```

暂存写入函数不支持接口编辑。

## 删除对象

使用对象或其主键调用对象类型的 `delete` 方法：

```python
staged_writes = client.ontology.staged_writes()
staged_writes.objects.Ticket.delete(ticket)
staged_writes.objects.Ticket.delete(12)
```

## 创建或删除链接

通过暂存写入容器编辑对象，然后使用链接属性的 `add` 或 `remove` 方法编辑多对多链接：

```python
staged_writes = client.ontology.staged_writes()
editable_employee = staged_writes.objects.Employee.edit(employee)
editable_employee.assigned_tickets.add(ticket)
editable_employee.assigned_tickets.remove(ticket)
```

若要编辑一对多链接，请通过创建或更新对象的编辑操作来编辑外键属性。

## 暂存写入函数中的写后读

通过 `WriteableClient` 进行的读取会反映同一次执行中先前写入的数据。在读取本体之前，客户端会将待处理编辑发送到暂存事务中，以便查询或聚合包含这些编辑。

以下函数先创建一个工单，然后统计未关闭的工单。结果中包含新创建的工单：

```python
from functions.api import Integer, function
from ontology_sdk import WriteableClient
from ontology_sdk.ontology.objects import Ticket

@function(beta=True, edits=[Ticket])
def create_ticket_and_count_open(
    client: WriteableClient,
    ticket_id: str,
    title: str,
) -> Integer:
    staged_writes = client.ontology.staged_writes()
    staged_writes.objects.Ticket.create(
        ticket_id=ticket_id,
        title=title,
        status="open",
    )
    return (
        client.ontology.objects.Ticket.where(
            Ticket.object_type.status == "open"
        )
        .count()
        .compute()
    )
```

## 从暂存写入函数调用其他函数

当你通过 `WriteableClient` 调用另一个函数或查询时，这些操作会参与同一组暂存编辑。被调用函数中的读取操作会反映执行过程中此前已暂存的编辑，而被调用函数所做的编辑也会并入同一组暂存编辑。这适用于：

* 其他 Python 或 TypeScript v2 暂存写入函数
* AIP 逻辑函数
* 本体查询

如果顶层函数成功完成，则所有嵌套调用中暂存的编辑会一并提交。如果任何调用抛出错误，则整组编辑都会被丢弃。

在下面的示例中，`assign_ticket` 是从同一代码仓库发布的另一个暂存写入函数。`bulk_assign_tickets` 通过 OSDK 生成的查询 API 调用它，每次调用都会将其编辑添加到同一组暂存编辑中：

```python
from functions.api import Integer, OntologyLinkType, function
from ontology_sdk import WriteableClient
from ontology_sdk.ontology.objects import Employee, Ticket

@function(
    beta=True,
    edits=[Ticket, OntologyLinkType(Employee, "assignedTickets")],
)
def bulk_assign_tickets(
    client: WriteableClient,
    employee_id: Integer,
    ticket_ids: list[str],
) -> Integer:
    for ticket_id in ticket_ids:
        client.ontology.queries.assign_ticket(
            employee_id=employee_id,
            ticket_id=ticket_id,
        )
    return len(ticket_ids)
```

## 执行生命周期

暂存写入函数采用以下执行生命周期：

1. **函数执行：** 创建、更新、删除、读取以及嵌套函数调用都参与同一个暂存事务。这些编辑对该函数和嵌套函数可见，但在提交之前不会出现在执行之外。
2. **提交：** 如果函数成功完成，所有暂存编辑都会在操作结束前提交。
3. **出错时回滚：** 如果函数抛出错误，本体保持不变，所有暂存编辑都会被丢弃。该操作随后可以重试该函数。

```python
from functions.api import Integer, function
from ontology_sdk import WriteableClient
from ontology_sdk.ontology.objects import Employee

@function(beta=True, edits=[Employee])
def update_employee_with_validation(
    client: WriteableClient,
    employee_id: Integer,
    new_salary: float,
) -> Integer:
    if new_salary < 0:
        raise ValueError("Salary cannot be negative")
    staged_writes = client.ontology.staged_writes()
    editable_employee = staged_writes.objects.Employee.edit(employee_id)
    editable_employee.salary = new_salary
    return employee_id
```
