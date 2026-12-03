<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/python-ontology-edits/
  原文标题: Documentation | Python > Ontology edits
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 本体编辑

除了编写从本体读取数据的函数外，您还可以编写用于创建对象以及编辑对象属性和对象之间链接的函数。
本页介绍可在函数中使用的对象编辑 API。
有关编辑函数的工作方式，请参阅[概览页面](/docs/foundry/functions/edits-overview/)。

Python 还支持[暂存写入](/docs/foundry/functions/python-staged-writes/)，它提供写后读保证，并允许嵌套调用其他暂存写入函数。当函数必须查询刚刚编辑的数据时，请使用暂存写入。

要使函数中创建的编辑实际生效，本体编辑函数*必须配置为[函数驱动的操作](/docs/foundry/action-types/function-actions-overview/)*。
以这种方式配置操作后，您就可以提供额外的元数据、配置权限，并在各种操作界面中访问该操作。
如[文档](/docs/foundry/functions/edits-overview/#when-edits-are-applied)所述，在操作之外运行编辑函数不会实际修改任何对象数据。

:::callout{theme="warning"}
编辑对象后立即搜索对象可能会返回意外结果。详情请参阅[注意事项部分](/docs/foundry/functions/edits-overview/#edits-and-object-search)。
:::

## 定义编辑函数

编辑本体的函数必须：

* 使用从 `functions.api` 导入的 `@function(edits=[MyObjectType])` 装饰器，以指定将编辑的对象类型。
* 使用同样从 `functions.api` 导入的 `OntologyLinkType(SourceObjectType, "linkApiName")` 装饰器，声明要编辑的所有多对多链接类型。有关更多信息，请参阅[声明要编辑的链接类型](#declare-edited-link-types)。
* 具有从 `functions.api` 导入的显式 `list[OntologyEdit]` 返回类型提示。

## 构建本体编辑容器

要在 Python 函数中执行本体编辑，请先基于 [OSDK 客户端](/docs/foundry/functions/python-functions-on-objects/) 构建本体编辑容器。例如：

```python
ontology_edits = FoundryClient().ontology.edits()
```

该容器用于跟踪函数中进行的所有编辑。

## 更新属性

默认情况下，Python 函数中的本体对象是只读的。尝试修改其属性会引发异常。

要编辑对象，请先使用本体编辑容器获取该对象的可编辑视图，可以从现有对象实例获取：

```python
editable_object = ontology_edits.objects.MyObjectType.edit(my_object)
```

也可以根据对象主键获取：

```python
editable_object = ontology_edits.objects.MyObjectType.edit(object_primary_key)
```

获取可编辑对象后，您可以通过重新赋值对象的属性值来编辑属性。例如：

```python
editable_employee.last_name = new_name
```

在同一次函数执行期间，稍后访问 `editable_employee` 的 `last_name` 属性值时，将会得到刚刚设置的新值。但是，原始的不可编辑对象*不会*反映这些更改。

可编辑对象上的数组属性是可变的 `list` 值，但只有对属性赋值才会记录此次编辑，因此原地修改列表会被静默忽略。要修改数组，请先创建其副本，修改副本，然后更新属性：

```python
# Copy to a new array
array_copy = list(editable_object.my_array_property)
# Now you can modify the copied array
array_copy.append(new_item)
# Then overwrite the property value
editable_object.my_array_property = array_copy
```

现有对象的主键属性值无法更新。

## 编辑结构体属性

:::callout{theme="neutral" title="测试版"}
结构体属性是 Python 函数的一项测试版功能。您可以通过 `beta` 参数在 `@function` 装饰器上启用结构体属性，并从对象专用的本体 SDK 模块导入自动生成的结构体属性类。
:::

创建对象时，请先调用 `create()`，然后将结构体属性赋给返回的可编辑对象。结构体属性不能直接作为关键字参数传递给 `create()`。

```python
from functions.api import function, OntologyEdit
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import MyObjectType
from ontology_sdk.ontology.objects.my_object_type import MyStructPropertyClass

@function(beta=True, edits=[MyObjectType])
def create_object(primary_key: str) -> list[OntologyEdit]:
    ontology_edits = FoundryClient().ontology.edits()

    new_object = ontology_edits.objects.MyObjectType.create(primary_key)
    new_object.my_struct_property = MyStructPropertyClass(
        first_field="Example value",
        second_field=True,
    )

    return ontology_edits.get_edits()
```

自动生成的结构体属性类会将 Python 字段名转换为相应的本体 API 名称。用户自定义类或 `dataclass` 不能代替该类使用。

要更新现有结构体属性中的字段，请先更改字段，然后将整个结构体属性重新赋给可编辑对象：

```python
editable_object = ontology_edits.objects.MyObjectType.edit(my_object)

struct_property = editable_object.my_struct_property
struct_property.first_field = "Updated value"
editable_object.my_struct_property = struct_property
```

直接更改字段（例如 `editable_object.my_struct_property.first_field = "Updated value"`）不会注册本体编辑。

## 更新链接

单链接属性和多链接属性有多种更新链接的方法：

```python
# Set an Employee's supervisor
editable_employee.supervisor.set(new_supervisor)

# Clear an Employee's supervisor
editable_employee.supervisor.clear()

# Add a new report to the given employee
editable_employee.reports.add(new_report)

# Remove an old report associated with the given employee
editable_employee.reports.remove(new_report)
```

与更新属性一样，在 `editable_employee` 的链接更新后访问这些链接时，将反映您所做的更新。

### 声明已编辑的链接类型

编辑多对多链接的函数必须使用 `OntologyLinkType`，在 `@function` 装饰器的 `edits` 参数中声明链接类型，以便操作接收完整的[溯源](/docs/foundry/action-types/function-actions-getting-started/#provenance) 信息。

从 `functions.api` 导入 `OntologyLinkType`，并指定遍历的起始对象类型以及链接类型的确切 API 名称。API 名称可能不同于自动生成的 Python `snake_case` 属性名。例如，使用 `OntologyLinkType(Employee, "assignedTickets")` 声明链接，以便在 Python 中通过 `editable_employee.assigned_tickets` 访问该链接。

声明链接类型后，Marketplace 在将函数打包到 Marketplace 产品中时，可以利用该信息将链接类型识别为依赖项。

有关添加和移除链接的完整示例，请参阅 [链接类型编辑](/docs/foundry/functions/edits-overview/#link-type-edits) 中的 Python 选项卡。

一对一链接和一对多链接均由两个对象类型之一上的外键属性提供支持，因此设置或清除这些链接会生成对象编辑，而非链接编辑。对于这些链接类型，应声明承载外键的对象类型，而非声明链接类型。

## 创建对象

您可以使用本体编辑容器上的 `MyObjectType.create()` 方法创建新对象。创建新对象时，必须为其主键指定一个值。

本示例使用给定的 ID 创建一个新的 Ticket 对象，设置其 `due_date` 属性，并通过修改 `assigned_tickets` 链接将其分配给给定的 Employee。

```python
from datetime import datetime, timedelta

from functions.api import function, Integer, OntologyEdit, OntologyLinkType
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Employee, Ticket

@function(edits=[Employee, Ticket, OntologyLinkType(Employee, "assignedTickets")])
def create_new_ticket_and_assign_to_employee(
    employee: Employee,
    ticket_id: Integer
) -> list[OntologyEdit]:
    ontology_edits = FoundryClient().ontology.edits()

    new_ticket = ontology_edits.objects.Ticket.create(ticket_id)
    new_ticket.due_date = datetime.now() + timedelta(days=7)

    editable_employee = ontology_edits.objects.Employee.edit(employee)
    editable_employee.assigned_tickets.add(new_ticket)

    return ontology_edits.get_edits()
```

除了主键之外，还可以将非 struct 属性值直接传递给 create 方法。例如：

```python
new_due_date = datetime.now() + timedelta(days=7)
new_ticket = ontology_edits.objects.Ticket.create(ticket_id, due_date=new_due_date)
```

## 删除对象

你可以在本体编辑容器上调用 `MyObjectType.delete()` 方法来删除对象。

本示例删除分配给给定 employee 的所有工单：

```python
for ticket in employee.tickets:
    ontology_edits.objects.Ticket.delete(ticket)
```

也可以使用主键而非对象实例来删除对象：

```python
ontology_edits.objects.Ticket.delete(ticket_id)
```
