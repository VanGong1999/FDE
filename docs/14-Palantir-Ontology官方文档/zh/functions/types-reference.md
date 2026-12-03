<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/types-reference/
  原文标题: Documentation | Functions > Types reference
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 类型参考

若要发布到注册表，TypeScript 函数必须为所有输入参数提供显式类型注解，并指定显式返回类型。以下是当前支持的全部函数注册表类型及其对应的语言类型。

:::callout{theme="neutral"}
在 Pipeline Builder 中将 Python 函数用作用户定义函数（UDF）？下面的标量类型（例如 `str` 或 `int`）是 UDF 返回的值，因为该函数会对每一行运行一次，其返回值将成为一个新列。你无需返回 DataFrame。有关详细信息，请参阅 [Python 函数如何在 Pipeline Builder 中处理数据](/docs/foundry/functions/python-functions-builder/#how-python-functions-process-data)]。
:::

| 函数注册表类型 | TypeScript v1 类型 | TypeScript v2 类型 | Python 类型 |  |
|------------------------------------|------------------------------------------|-------------------------------------------|-------------------------------------------|-------------------------------------------|
| 附件 | `Attachment` | `Attachment` | `Attachment` | [示例](#attachment) |
| 布尔值 | `boolean` | `boolean` | `bool` | [示例](#boolean) |
| 二进制 | 不支持 | 不支持 | `bytes` | [示例](#binary) |
| 字节 | 不支持 | 不支持 | `int*` | [示例](#byte) |
| 分类标记 | `ClassificationMarking` | `ClassificationMarking` | `ClassificationMarking` | [示例](#classification-marking) |
| 日期 | `LocalDate` | `DateISOString` | `datetime.date` | [示例](#date) |
| 十进制数 | 不支持 | 不支持 | `decimal.Decimal` | [示例](#decimal) |
| 双精度数 | `Double` | `Double` | `float*` | [示例](#double) |
| 单精度数 | `Float` | `Float` | `float` | [示例](#float) |
| 地理点 | `GeoPoint` | `Point` | `GeoPoint` | [示例](#geopoint) |
| 地理形状 | `GeoShape` | `Geometry` | `GeoShape` | [示例](#geoshape) |
| 群组 | `Group` | `GroupId` | `GroupId` | [示例](#group) |
| 整数 | `Integer` | `Integer` | `int` | [示例](#integer) |
| 接口 | 不支持 | `Osdk.Instance<MyInterface>` | 不支持 | [示例](#interface) |
| 接口对象集 | 不支持 | `ObjectSet<MyInterface>` | 不支持 | [示例](#interface-object-set) |
| 列表 | `T[]` 或 `Array<T>` | `T[]` 或 `Array<T>` | `list[T]` | [示例](#list) |
| 长整数 | `Long` | `Long` | `int*` | [示例](#long) |
| 强制标记 | `MandatoryMarking` | `MandatoryMarking` | `MandatoryMarking` | [示例](#mandatory-marking) |
| 地图 | `FunctionsMap<K, V>` | `Record<K, V>` | `dict[K, V]` | [示例](#map) |
| 媒体引用 | `MediaItem` | `Media` | `Media` | [示例](#media) |
| 通知 | `Notification` | `Notification` | `Notification` | [示例](#notification) |
| 对象 | `MyObjectType` | `Osdk.Instance<MyObjectType>` | `MyObjectType` | [示例](#object) |
| 对象集 | `ObjectSet<MyObjectType>` | `ObjectSet<MyObjectType>` | `MyObjectTypeObjectSet` | [示例](#object-set) |
| 本体编辑 | `void` | `Edits` | `OntologyEdit` | [示例](#ontology-edit) |
| 可选 | `T \| undefined` | `T \| undefined` | `typing.Optional` 或 `T \| None` | [示例](#optional) |
| 主体 | `Principal` | `Principal` | `Principal` | [示例](#principal) |
| 范围 | `IRange<T>` | `Range<T>` | `Range[T]` | [示例](#range) |
| 集合 | `Set<T>` | 不支持 | `set[T]` | [示例](#set) |
| 短整数 | 不支持 | 不支持 | `int*` | [示例](#short) |
| 字符串 | `string` | `string` | `str` | [示例](#string) |
| 结构体/自定义类型 | `interface` | `interface` | `dataclasses.dataclass` | [示例](#structcustom-type) |
| 时间戳 | `Timestamp` | `TimestampISOString` | `datetime.datetime` | [示例](#timestamp) |
| 二维聚合 | `TwoDimensionalAggregation<K, V>` | `TwoDimensionalAggregation<K, V>` | `TwoDimensionalAggregation[K, V]` | [示例](#two-dimensional-aggregation) |
| 三维聚合 | `ThreeDimensionalAggregation<K, S, V>` | `ThreeDimensionalAggregation<K, S, V>` | `ThreeDimensionalAggregation[K, S, V]` | [示例](#three-dimensional-aggregation) |
| 用户 | `User` | `UserId` | `UserId` | [示例](#user) |

:::callout{theme="success"}
尽管 `Integer` 和 `Long` 都对应 Python 类型 `int`，但函数签名中直接标记为 `int` 的任何字段都会注册为 `Integer` 类型。因此，我们建议改用 API 提供的 `Integer` 或 `Long` 类型来注册数值数据类型。对于 `Float` 和 `Double`，类似原则同样适用；如果函数签名中直接使用 Python 类型 `float`，则默认会将其注册为 `Float`。
:::

## 标量类型

标量类型表示单个值，通常用于保存文本、数值或时间数据。

在 JavaScript 和 TypeScript 中，通常使用一种 `number` 类型来表示整数和浮点值。为了提供更严格的类型验证和结构约束，对于 TypeScript v1 函数，我们仅支持 `@foundry/functions-api` 包导出的数值类型别名；对于 TypeScript v2 函数，仅支持 `@osdk/functions` 包导出的数值类型别名。类似地，在 Python 函数中处理数值类型时，我们建议使用 `functions.api` 模块导出的类型别名。

### Boolean

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public isEven(num: Integer): boolean {
        return num % 2 === 0;
    }
}
```

```typescript tab="TypeScript v2"
import { Integer } from "@osdk/functions";

function isEven(num: Integer): boolean {
    return num % 2 === 0;
}

export default isEven;
```

```python tab="Python"
from functions.api import function, Integer

@function
def is_even(num: Integer) -> bool:
    return n % 2 == 0
```

### String

```typescript tab="TypeScript v1"
import { Function } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public greet(name: string): string {
        return `Hello, ${name}!`;
    }
}
```

```typescript tab="TypeScript v2"
function greet(name: string): string {
    return `Hello, ${name}!`;
}

export default greet;
```

```python tab="Python"
from functions.api import function

@function
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

### Short

表示 -32,768 到 32,767 之间的整数值。

在 Python 函数中，`Short` 类型是内置 `int` 类型的别名。

```python tab="Python"
from functions.api import function, Short

@function
def increment(num: Short) -> Short:
    return num + 1
```

### Integer

表示 (-2<sup>31</sup>) 到 `int`26`int`27⟧ - 1) 之间的整数值。

* 在 TypeScript v1 和 v2 函数中，`Integer` 类型都是内置 `number` 类型的别名。
* 在 Python 函数中，`Integer` 类型是内置 `int` 类型的别名。

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public sum(a: Integer, b: Integer): Integer {
        return a + b;
    }
}
```

```typescript tab="TypeScript v2"
import { Integer } from "@osdk/functions";

function sum(a: Integer, b: Integer): Integer {
    return a + b;
}

export default sum;
```

```python tab="Python"
from functions.api import function, Integer

@function
def sum(a: Integer, b: Integer) -> Integer:
    return a + b
```

### Long

表示 -(2<sup>53</sup> - 1) 到 (2<sup>53</sup> - 1) 之间的整数值。这些边界分别等同于 JavaScript 中的 `Number.MIN_SAFE_INTEGER` 和 `Number.MAX_SAFE_INTEGER`，以防止从浏览器上下文调用函数时发生精度丢失。

* 在 TypeScript v1 函数中，`Long` 类型是内置 `number` 类型的别名。在 TypeScript v2 函数中，`Long` 类型是内置 `string` 类型的别名。
* 在 Python 函数中，`Long` 类型是内置 `int` 类型的别名。

```typescript tab="TypeScript v1"
import { Function, Long } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public subtract(a: Long, b: Long): string {
        return (BigInt(a) - BigInt(b)).toString();
    }
}
```

```typescript tab="TypeScript v2"
import { Long } from "@osdk/functions";

function subtract(a: Long, b: Long): string {
    return (BigInt(a) - BigInt(b)).toString();
}

export default subtract;
```

```python tab="Python"
from functions.api import function, Long

@function
def subtract(a: Long, b: Long) -> str:
    return str(a - b)
```

### Float

表示一个 32 位浮点数。

* 在 TypeScript v1 和 v2 函数中，`Float` 类型是内置 `number` 类型的别名。
* 在 Python 函数中，`Float` 类型是内置 `float` 类型的别名。

```typescript tab="TypeScript v1"
import { Float, Function } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public multiply(a: Float, b: Float): Float {
        return a * b;
    }
}
```

```typescript tab="TypeScript v2"
import { Float } from "@osdk/functions";

function multiply(a: Float, b: Float): Float {
    return a * b;
}

export default multiply;
```

```python tab="Python"
from functions.api import function, Float

@function
def multiply(a: Float, b: Float) -> Float:
    return a * b
```

### Double

表示一个 64 位浮点数。

* 在 TypeScript v1 和 v2 函数中，`Double` 类型是内置 `number` 类型的别名。
* 在 Python 函数中，`Double` 类型是内置 `float` 类型的别名。

```typescript tab="TypeScript v1"
import { Double, Function } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public divide(a: Double, b: Double): Double {
        return a / b;
    }
}
```

```typescript tab="TypeScript v2"
import { Double } from "@osdk/functions";

function divide(a: Double, b: Double): Double {
    return a / b;
}

export default divide;
```

```python tab="Python"
from functions.api import function, Double

@function
def divide(a: Double, b: Double) -> Double:
    return a / b
```

### Decimal

```python tab="Python"
from decimal import Decimal
from functions.api import function

@function
def return_pi() -> Decimal:
    return Decimal('3.1415926535')
```

### Date

表示日历日期。

```typescript tab="TypeScript v1"
import { Function, LocalDate } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public returnDate(): LocalDate {
        return LocalDate.fromISOString("1999-10-17");
    }
}
```

```typescript tab="TypeScript v2"
import { DateISOString } from "@osdk/functions";

function returnDate(): DateISOString {
    return "1999-10-17";
}

export default returnDate;
```

```python tab="Python"
from datetime import date
from functions.api import function, Date

@function
def return_date() -> Date:
    return date.fromisoformat('1999-10-17')
```

### Timestamp

表示时间中的一个瞬间。

```typescript tab="TypeScript v1"
import { Function, Timestamp } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public getCurrentTimestamp(): Timestamp {
        return Timestamp.now();
    }
}
```

```typescript tab="TypeScript v2"
import { TimestampISOString } from "@osdk/functions";

function getCurrentTimestamp(): TimestampISOString {
    const now = new Date();
    return now.toISOString();
}

export default getCurrentTimestamp;
```

```python tab="Python"
from datetime import datetime
from functions.api import function, Timestamp

@function
def get_current_timestamp() -> Timestamp:
    return datetime.now()
```

### Binary

在 Python 函数中，`Binary` 类型是内置 `bytes` 类型的别名。

```python tab="Python"
from functions.api import function

@function
def encode_utf8(param: str) -> bytes:
    return param.encode('utf-8')
```

### Byte

在 Python 函数中，`Byte` 类型是内置 `int` 类型的别名。

```python tab="Python"
from functions.api import function, Byte

@function
def get_first_byte(param: str) -> Byte:
    if len(param) == 0:
        raise Exception("String length cannot be zero.")
    return param.encode('utf-8')[0]
```

### 强制标记

标记是强制性控制措施，要求用户具备特定标记才能访问数据。

```typescript tab="TypeScript v1"
import { OntologyEditFunction, MandatoryMarking } from "@foundry/functions-api";
import { Employee, Objects } from "@foundry/ontology-api";

export class MyFunctions {
    @Edits(Employee)
    @OntologyEditFunction()
    public async editMandatoryMarkings(markings: MandatoryMarking[]): Promise<void> {
        const employeeOne = Objects.search().employee().filter(e => e.id.exactMatch(1)).all()[0];
        employeeOne.markingsProperty = markings;
    }
}
```

```typescript tab="TypeScript v2"
import { Client } from "@osdk/client";
import { Employee } from "@ontology/sdk";
import { Edits, createEditBatch, MandatoryMarking } from "@osdk/functions";

type OntologyEdit = Edits.Object<Employee>;

function editMandatoryMarkings(markings: MandatoryMarking[]): OntologyEdit[] {
    const batch = createEditBatch<OntologyEdit>(client);

    const employeeOne = await client(Employee).fetchOne(1);
    batch.update(employeeOne, { markingsProperty: markings });

    return batch.getEdits();
}

export default editMandatoryMarkings;
```

```python tab="Python"
from foundry_sdk_runtime import Marking
from functions.api import function, MandatoryMarking, OntologyEdit
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Employee

@function
def edit_mandatory_markings(markings: list[MandatoryMarking]) -> list[OntologyEdit]:
    ontology_edits = FoundryClient().ontology.edits()
    employee: Optional[Employee] = client.ontology.objects.Employee.get("primary_key")
    if employee is None:
        return []
    editable_employee = ontology_edits.objects.Employee.edit(employee)

    editable_employee.markings_property = [Marking(m) for m in markings]
    # Assigning type "list[MandatoryMarking]" also works, but gives an LSP warning:
    # editable_employee.markings_property = markings

    return ontology_edits.get_edits()
```

### 分类标记

基于分类的访问控制（CBAC）是用于保护敏感政府信息的强制性控制措施。它们要求用户具备特定分类标记才能访问信息。

```typescript tab="TypeScript v1"
import { OntologyEditFunction, ClassificationMarking } from "@foundry/functions-api";
import { Employee, Objects } from "@foundry/ontology-api";

export class MyFunctions {
    @Edits(Employee)
    @OntologyEditFunction()
    public async editClassificationMarkings(markings: ClassificationMarking[]): Promise<void> {
        const employeeOne = Objects.search().employee().filter(e => e.id.exactMatch(1)).all()[0];
        employeeOne.markingsProperty = markings;
    }
}
```

```typescript tab="TypeScript v2"
import { Client } from "@osdk/client";
import { Employee } from "@ontology/sdk";
import { Edits, createEditBatch, ClassificationMarking } from "@osdk/functions";

type OntologyEdit = Edits.Object<Employee>;

function editClassificationMarkings(markings: ClassificationMarking[]): OntologyEdit[] {
    const batch = createEditBatch<OntologyEdit>(client);

    const employeeOne = await client(Employee).fetchOne(1);
    batch.update(employeeOne, { markingsProperty: markings });

    return batch.getEdits();
}

export default editClassificationMarkings;
```

```python tab="Python"
from foundry_sdk_runtime import Marking
from functions.api import ClassificationMarking, function, OntologyEdit
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Employee

@function
def edit_classification_markings(markings: list[ClassificationMarking]) -> list[OntologyEdit]:
    ontology_edits = FoundryClient().ontology.edits()
    employee: Optional[Employee] = client.ontology.objects.Employee.get("primary_key")
    if employee is None:
        return []
    editable_employee = ontology_edits.objects.Employee.edit(employee)

    editable_employee.markings_property = [Marking(m) for m in markings]
    # Assigning type "list[ClassificationMarking]" also works, but gives an LSP warning:
    # editable_employee.markings_property = markings

    return ontology_edits.get_edits()
```

## 集合类型

集合类型可由其他类型参数化。例如，Array\[String] 是字符串列表，Map\[String, Integer] 是以字符串为键、整数为值的字典。必须指定参数化类型，且该类型必须是另一种受支持的类型。Map 的键只能是标量类型或本体对象类型。

### 列表

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public filterForEvenIntegers(nums: Integer[]): Integer[] {
        return nums.filter(num => num % 2 === 0);
    }
}
```

```typescript tab="TypeScript v2"
import { Integer } from "@osdk/functions";

function filterForEvenIntegers(nums: Integer[]): Integer[] {
    return nums.filter(num => num % 2 === 0);
}

export default filterForEvenIntegers;
```

```python tab="Python"
from functions.api import function, Integer

@function
def filter_for_even_integers(nums: list[Integer]) -> list[Integer]:
    return [n for n in nums if n % 2 == 0]
```

### 映射

映射通常用于以标量类型为键，并访问关联值；该值可以是函数注册表中的任何其他类型。

```typescript tab="TypeScript v1"
import { Function, FunctionsMap } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public getMap(): FunctionsMap<string, string> {
        const myMap = new FunctionsMap<string, string>();

        myMap.set("Name", "Phil");
        myMap.set("Favorite Color", "Blue");

        return myMap;
    }
}
```

```typescript tab="TypeScript v2"
function getMap(): Record<string, string> {
    const myMap: Record<string, string> = {};

    myMap["Name"] = "Phil";
    myMap["Favorite Color"] = "Blue";

    return myMap;
}

export default getMap;
```

```python tab="Python"
from functions.api import function

@function
def get_map() -> dict[str, str]:
    my_map = {}

    my_map["Name"] = "Phil"
    my_map["Favorite Color"] = "Blue"

    return my_map
```

此外，映射支持将本体对象用作键。

```typescript tab="TypeScript v1"
import { Function, FunctionsMap } from "@foundry/functions-api";
import { Airplane } from "@foundry/ontology-api";

export class MyFunctions {
    @Function()
    public getObjectMap(aircraft: Airplane[]): FunctionsMap<Airplane, Integer | undefined> {
        const myMap = new FunctionsMap<Airplane, Integer | undefined>();

        aircraft.forEach(obj => {
            myMap.set(obj, obj.capacity);
        });

        return myMap;
    }
}
```

```typescript tab="TypeScript v2"
import { ObjectSpecifier, Osdk } from "@osdk/client";
import { Integer } from "@osdk/functions";
import { Airplane } from "@ontology/sdk";

function getObjectMap(aircraft: Osdk.Instance<Airplane>[]): Record<ObjectSpecifier<Airplane>, Integer | undefined> {
    const myMap: Record<ObjectSpecifier<Airplane>, Integer | undefined> = {};

    aircraft.forEach(obj => {
        myMap[obj.$objectSpecifier] = obj.capacity;
    });

    return myMap;
}

export default getObjectMap;
```

```python tab="Python"
from functions.api import function, Integer
from ontology_sdk.ontology.objects import Airplane

@function
def get_object_map(aircraft: list[Airplane]) -> dict[Airplane, Integer | None]:
    my_map = {}

    for a in aircraft:
        my_map[a] = a.capacity

    return my_map
```

### 集合

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public getSizeOfSet(mySet: Set<Integer>): Integer {
        return mySet.size;
    }
}
```

```python tab="Python"
from functions.api import function, Integer

@function
def get_size_of_set(my_set: set[Integer]) -> Integer:
    return len(my_set)
```

### 可选

* 在 TypeScript 函数中，可选参数声明为 `varName?: T` 或 `varName: T | undefined`。例如，一个包含名为 `value` 的可选整数参数的函数，可以声明为 `value?: Integer` 或 `value: Integer | undefined`。TypeScript 函数还可以通过指定 `T | undefined` 类型来声明可选返回类型。例如，一个可能返回 `Integer` 或不返回值的函数，其返回类型为 `Integer | undefined`。
* 在 Python 函数中，可以使用 `typing.Optional[T]` 或 `T | None` 声明可选参数和返回值。`T | None` 语法要求使用 Python 3.10 或更高版本。
* 在 TypeScript 和 Python 函数中，都必须指定泛型类型 `T`，且该类型必须是另一种受支持的类型。

```typescript tab="TypeScript v1"
import { Function } from "@foundry/functions-api";

export class MyFunction {
    @Function()
    public greet(name?: string): string | undefined {
        if (name === undefined) {
            return undefined;
        }
        return `Hello, ${name}!`;
    }
}
```

```typescript tab="TypeScript v2"
function greet(name?: string): string | undefined {
    if (name === undefined) {
        return undefined;
    }
    return `Hello, ${name}!`;
}

export default greet;
```

```python tab="Python"
from functions.api import function

@function
def greet(name: str | None) -> str | None:
    if name is None:
        return None
    return f"Hello, {name}!"
```

函数签名还支持默认值。

```typescript tab="TypeScript v1"
import { Double, Function } from "@foundry/functions-api";
import { Customer } from "@foundry/ontology-api";

export class MyFunctions {
    @Function()
    public computeRiskFactor(customer: Customer, weight: Double = 0.75): Double {
        // ...
    }
}
```

```typescript tab="TypeScript v2"
import { Double } from "@osdk/functions";
import { Osdk } from "@osdk/client";
import { Customer } from "@ontology/sdk";

function computeRiskFactor(customer: Osdk.Instance<Customer>, weight: Double = 0.75): Double {
    // ...
}

export default computeRiskFactor;
```

```python tab="Python"
from functions.api import function, Double
from ontology_sdk.ontology.objects import Customer

@function
def compute_risk_factor(customer: Customer, weight: Double = 0.75) -> Double:
    # ...
```

### 结构体/自定义类型

自定义类型由其他受支持的类型（包括其他自定义类型）组成，可在函数签名中使用。

:::callout{theme="neutral"}
函数签名中使用的自定义类型不同于为本体结构体属性生成的类。要在 Python 函数中编辑本体结构体属性，请按照[编辑结构体属性](/docs/foundry/functions/python-ontology-edits/#edit-struct-properties)中所述的方法使用生成的结构体属性类。
:::

* 在 TypeScript 函数中，自定义类型是使用 `interface` 关键字定义的用户自定义 TypeScript 接口。
  * 可选字段可以通过 `?` 可选标记，或与 `undefined` 构成的联合类型来表示。

* 在 Python 函数中，自定义类型是用户定义的 Python 类。
  * 若要成为有效的自定义类型，该类必须符合以下要求：
    * 该类的所有字段都必须具有类型注解。
    * 字段类型必须是受支持的类型；可以使用原始 API 类型或原生 Python 类型（如上表所定义）。
    * `__init__` 方法必须仅接受关键字参数，且参数的名称和类型注解必须与字段相同。
  * 可使用 [`dataclasses.dataclass` ↗](https://docs.python.org/3/library/dataclasses.html) 装饰器自动生成符合这些要求的 `__init__` 方法。

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";
import { Passenger } from "@foundry/ontology-api";

interface PassengerInfo {
    name?: string;
    age?: Integer;
}

export class MyFunctions {
    @Function()
    public getPassengerInfo(passenger: Passenger): PassengerInfo {
        return {
            name: passenger.name,
            age: passenger.age,
        };
    }
}
```

```typescript tab="TypeScript v2"
import { Osdk } from "@osdk/client";
import { Integer } from "@osdk/functions";
import { Passenger } from "@ontology/sdk";

interface PassengerInfo {
    name?: string;
    age?: Integer;
}

function getPassengerInfo(passenger: Osdk.Instance<Passenger>): PassengerInfo {
    return {
        name: passenger.name,
        age: passenger.age,
    };
}

export default getPassengerInfo;
```

```python tab="Python"
from dataclasses import dataclass
from functions.api import function, Integer
from ontology_sdk.ontology.objects import Passenger

@dataclass
class PassengerInfo:
    name: str | None
    age: Integer | None

@function
def get_passenger_info(passenger) -> PassengerInfo:
    return PassengerInfo(
        name=passenger.name,
        age=passenger.age
    )
```

## 聚合类型

函数可以返回聚合类型，以供平台的其他部分使用，例如 [Workshop（低代码应用构建器）](/docs/foundry/workshop/overview/) 中的图表。

支持两种聚合类型：

* [二维聚合](#two-dimensional-aggregation) 将单个分桶键映射到一个数值。例如，可用于表示按特定职位统计的员工人数等聚合。
* [三维聚合](#three-dimensional-aggregation) 将两个分桶键映射到一个数值。例如，可用于表示按每位员工的职位和办公地点统计员工人数等聚合。

聚合可以使用多种类型的键：

* [Boolean](#boolean) 分桶表示取值为 `true` 或 `false` 的值。
* [String](#string) 分桶可用于表示分类值。
* [Range](#range) 分桶表示以一段值域作为分桶键的聚合。这类分桶可用于表示图表中的直方图或日期轴。
  * 数值范围（包括 [Integer](#integer) 和 [Double](#double)）表示针对数值进行分桶的聚合。
  * 日期和时间范围（包括基于 [Date](#date) 和 [Timestamp](#timestamp) 的范围）表示针对日期范围进行分桶的聚合。

### Range

不同版本中的字段名称有所不同。TSv1 `IRange<T>` 和 Python `Range[T]` 使用 `min` 和 `max`；TSv2 `Range<T>` 使用 `startValue` 和 `endValue`，对于开放式范围，可以省略其中一个。

```typescript tab="TypeScript v1"
import { Function, Integer, IRange } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public getRange(min: Integer, max: Integer): IRange<Integer> {
        return {
            min,
            max,
        };
    }
}
```

```typescript tab="TypeScript v2"
import { Integer, Range } from "@osdk/functions";

function getRange(min: Integer, max: Integer): Range<Integer> {
    return {
        startValue: min,
        endValue: max,
    };
}

export default getRange;
```

```python tab="Python"
from functions.api import function, Integer, Range

@function
def get_range(min: Integer, max: Integer) -> Range[Integer]:
    return Range(
        min=min,
        max=max
    )
```

### 二维聚合

```typescript tab="TypeScript v1"
import { Double, Function, TwoDimensionalAggregation } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public myTwoDimensionalAggregation(): TwoDimensionalAggregation<string, Double> {
        return {
            buckets: [
                { key: "bucket1", value: 5.0 },
                { key: "bucket2", value: 6.0 },
            ],
        };
    }
}
```

```typescript tab="TypeScript v2"
import { Double, TwoDimensionalAggregation } from "@osdk/functions";

function myTwoDimensionalAggregationFunction(): TwoDimensionalAggregation<string, Double> {
    return [
        { key: "bucket1", value: 5.0 },
        { key: "bucket2", value: 6.0 },
    ];
}

export default myTwoDimensionalAggregationFunction;
```

```python tab="Python"
from functions.api import (
    function,
    Double,
    TwoDimensionalAggregation,
    SingleBucket
)

@function
def my_two_dimensional_aggregation_function() -> TwoDimensionalAggregation[str, Double]:
    return TwoDimensionalAggregation(
        buckets=[
            SingleBucket(key="bucket1", value=Double(5.0)),
            SingleBucket(key="bucket2", value=Double(6.0)),
        ]
    )
```

### 三维聚合

不同版本中的桶结构有所不同。TSv1 将外层桶嵌套在 `buckets` 键下，内层以 `value` 为键。TSv2 返回一个裸数组，其中内层位于 `groups` 之下，因此 `ThreeDimensionalAggregation<T, U, V>` 解析为 `{ key: T; groups: { key: U; value: V }[] }[]`。Python 会像 TSv1 一样包装外层桶，使用 `NestedBucket` 和 `SingleBucket` 类构建这些桶。

```typescript tab="TypeScript v1"
import { Double, Function, ThreeDimensionalAggregation } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public myThreeDimensionalAggregation(): ThreeDimensionalAggregation<string, string, Double> {
        return {
            buckets: [
                {
                    key: "group-by-1",
                    value: [
                        { key: "partition-by-1", value: 5.0 },
                        { key: "partition-by-2", value: 6.0 },
                    ],
                },
                {
                    key: "group-by-2",
                    value: [
                        { key: "partition-by-1", value: 7.0 },
                        { key: "partition-by-2", value: 8.0 },
                    ],
                },
            ]
        };
    }
}
```

```typescript tab="TypeScript v2"
import { Double, ThreeDimensionalAggregation } from "@osdk/functions";

function myThreeDimensionalAggregation(): ThreeDimensionalAggregation<string, string, Double> {
    return [
        {
            key: "group-by-1",
            groups: [
                { key: "partition-by-1", value: 5.0 },
                { key: "partition-by-2", value: 6.0 },
            ],
        },
        {
            key: "group-by-2",
            groups: [
                { key: "partition-by-1", value: 7.0 },
                { key: "partition-by-2", value: 8.0 },
            ],
        },
    ];
}

export default myThreeDimensionalAggregation;
```

```python tab="Python"
from functions.api import (
    function,
    Double,
    ThreeDimensionalAggregation,
    SingleBucket,
    NestedBucket,
)

@function
def my_three_dimensional_aggregation_function() -> (
    ThreeDimensionalAggregation[str, str, Double]
):
    return ThreeDimensionalAggregation(
        buckets=[
            NestedBucket(key="group-by-1", buckets=[
                SingleBucket(key="partition-by-1", value=Double(5.0)),
                SingleBucket(key="partition-by-2", value=Double(6.0)),
            ]),
            NestedBucket(key="group-by-2", buckets=[
                SingleBucket(key="partition-by-1", value=Double(7.0)),
                SingleBucket(key="partition-by-2", value=Double(8.0)),
            ])
        ]
    )
```

## 本体类型

必须将对象类型导入您的仓库，才能在函数签名中使用它们。[详细了解本体导入。](/docs/foundry/functions/ontology-imports/)

### 对象

函数签名中可以将本体中的对象类型同时用作输入和输出。若要接受或返回某个对象类型的单个实例，请从您的本体 SDK 中导入该对象类型，并使用该类型标注您的函数。

```typescript tab="TypeScript v1"
import { Function, Integer } from "@foundry/functions-api";
import { Airplane } from "@foundry/ontology-api";

export class MyFunctions {
    @Function()
    public getCapacity(airplane: Airplane): Integer {
        return airplane.capacity;
    }
}
```

```typescript tab="TypeScript v2"
import { Osdk } from "@osdk/client";
import { Integer } from "@osdk/functions";
import { Airplane } from "@ontology/sdk";

function getCapacity(airplane: Osdk.Instance<Airplane>): Integer {
    return airplane.capacity;
}

export default getCapacity;
```

```python tab="Python"
from functions.api import function, Integer
from ontology_sdk.ontology.objects import Airplane

@function
def get_capacity(airplane: Airplane) -> Integer:
    return airplane.capacity
```

在 TypeScript v2 中，可以将对象类型的引用用作 [struct](#structcustom-type) 参数字段。若要接受包含对象类型实例的 struct 或 struct 列表，请创建一个自定义类型输入，其中包含来自本体 SDK 的对象类型字段。可以将其与 [Ontology Edits](#ontology-edit) 配合使用，以支持诸如此类的工作流：从其他对象类型派生并创建某个对象类型的多个实例。

```typescript tab="TypeScript v2"
import { Osdk } from "@osdk/client";
import { Integer } from "@osdk/functions";
import { Airplane, Passenger, Ticket } from "@ontology/sdk";

type TicketEdit = Edits.Object<Ticket>

interface TicketInfo {
    airplane?: Osdk.Instance<Airplane>;
    passenger?: Osdk.Instance<Passenger>;
    seat?: String;
}

function createTickets(ticketInfo: TicketInfo[]): TicketEdit[] {
    const batch = createEditBatch<TicketEdit>(client);

    ticketInfo.forEach(i => batch.create(TicketEdit, {
        flightNumber: i.airplane.flightNumber,
        passengerName: i.passenger.name,
        seat: i.seat}))

    return batch.getEdits();
}

export default createTickets;
```

#### 为对象参数加载的属性

当函数将对象类型声明为参数时，平台会在函数运行前加载该对象。以下版本会加载对象及其所有属性，包括[本体定义的派生属性](/docs/foundry/ontology/derived-properties/#ontology-defined-and-runtime-defined-derived-properties)：

* **TypeScript v2:** TypeScript 函数运行时 (`@foundry/functions-typescript-runtime`) `0.367.0` 或更高版本。
* **Python:** 使用 Python OSDK 生成器 (`foundry-sdk-generator`) `2.246.0` 或更高版本生成的本体 SDK。

早期版本加载对象时不包含本体定义的派生属性，因此读取这些属性不会返回任何值。若要从对象参数中读取本体定义的派生属性，请升级到上述版本；无需更改代码。

TypeScript v1 函数不会加载由本体定义的派生属性，无论对象是作为参数传入，还是在函数内部加载。要读取由本体定义的派生属性，请使用 [TypeScript v2](/docs/foundry/functions/typescript-v2-getting-started/) 或 [Python](/docs/foundry/functions/python-getting-started/) 函数。

由本体定义的派生属性在查询时计算，因此加载这些属性可能会增加每次函数调用的延迟和计算成本。如果函数只读取少量属性，请改为将主键作为参数传入，并在函数内部加载对象，同时显式选择属性。在以下示例中，`passengerCount`（Python 中为 `passenger_count`）是由本体定义的派生属性：

```typescript tab="TypeScript v2"
import { Client } from "@osdk/client";
import { Integer } from "@osdk/functions";
import { Airplane } from "@ontology/sdk";

async function getPassengerCount(client: Client, airplaneId: string): Promise<Integer> {
    const airplane = await client(Airplane).fetchOne(airplaneId, {
        $select: ["passengerCount"],
    });
    return airplane.passengerCount;
}

export default getPassengerCount;
```

```python tab="Python"
from functions.api import function, Integer
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Airplane

@function
def get_passenger_count(airplane_id: str) -> Integer:
    client = FoundryClient()
    airplane = client.ontology.objects.Airplane.get(
        airplane_id,
        properties=[Airplane.object_type.passenger_count],
    )
    return airplane.passenger_count
```

在函数内部加载的对象遵循与任何其他本体 SDK 请求相同的选择规则。请参阅 [TypeScript OSDK](/docs/foundry/ontology-sdk/typescript-osdk/#select-properties) 和 [Python OSDK](/docs/foundry/ontology-sdk/python-osdk/#select-properties) 的选择规则。

### 对象集

将对象集合传入函数以及从函数返回对象集合有两种方式：使用具体的对象集合（如数组），或使用对象集。

将对象数组传入函数后，可以对具体的对象列表执行逻辑，但代价是必须预先将对象加载到函数执行环境中。相比之下，对象集允许您执行过滤、周边搜索和聚合操作，并且只在请求时加载最终结果。

:::callout{theme="success"}
我们建议使用对象集而非数组，因为对象集通常能够获得更好的性能，并且允许将超过 10,000 个对象传入函数。
:::

以下示例展示了如何在不将对象加载到内存的情况下过滤对象集，从而允许您将过滤后的对象集返回给应用程序的其他部分。

```typescript tab="TypeScript v1"
import { Function } from "@foundry/functions-api";
import { Airplane, ObjectSet } from "@foundry/ontology-api";

export class MyFunctions {
    @Function()
    public filterAircraft(aircraft: ObjectSet<Airplane>): ObjectSet<Airplane> {
        return aircraft.filter(a => a.capacity.range().gt(200));
    }
}
```

```typescript tab="TypeScript v2"
import { ObjectSet } from "@osdk/client";
import { Airplane } from "@ontology/sdk";

function filterAircraft(aircraft: ObjectSet<Airplane>): ObjectSet<Airplane> {
    return aircraft
        .where({
            capacity: {
                $gt: 200,
            }
        });
}

export default filterAircraft;
```

```python tab="Python"
from functions.api import function
from ontology_sdk.ontology.objects import Airplane
from ontology_sdk.ontology.object_sets import AirplaneObjectSet

@function
def filter_aircraft(aircraft: AirplaneObjectSet) -> AirplaneObjectSet:
    return aircraft.where(Airplane.object_type.capacity > 200)
```

### 接口

来自您的本体（Ontology）的接口类型既可以用作 TypeScript v2 函数签名中的输入，也可以用作输出。在 TypeScript v1 或 Python 中不支持使用这些类型。

```typescript tab="TypeScript v2"
import { Osdk } from "@osdk/client";
import { Integer } from "@osdk/functions";
import { Person } from "@ontology/sdk";

function getAge(person: Osdk.Instance<Person>): Integer {
    return person.age;
}

export default getAge;
```

### 接口对象集

接口对象集既可以用作 TypeScript v2 函数签名中的输入，也可以用作输出。

```typescript tab="TypeScript v2"
import { ObjectSet } from "@osdk/client";
import { Person } from "@ontology/sdk";

function filterPeople(people: ObjectSet<Person>): ObjectSet<Person> {
    return people
        .where({
            age: {
                $gt: 200,
            }
        });
}

export default filterPeople;
```

### 本体编辑

除了编写从本体读取数据的函数外，您还可以编写用于创建对象以及编辑对象之间属性和链接的函数。有关编辑函数工作方式的更多详细信息，请参阅[概述页面](/docs/foundry/functions/edits-overview/)。

要注册为编辑函数，TypeScript v1 函数必须在签名中具有 `void` 返回类型。而 TypeScript v2 和 Python 函数则需要显式返回本体编辑的列表。

```typescript tab="TypeScript v1"
import { Edits, OntologyEditFunction } from "@foundry/functions-api";
import { Employee, LaptopRequest, Objects } from "@foundry/ontology-api";

export class MyFunctions {

    @Edits(Employee, LaptopRequest)
    @OntologyEditFunction()
    public assignEmployee(newEmployee: Employee, leadEmployee: Employee): void {

        const newLaptopRequest = Objects.create().laptopRequest(Date.now().toString());
        newLaptopRequest.employeeName = newEmployee.name;

        newEmployee.lead.set(leadEmployee);
    }
}
```

```typescript tab="TypeScript v2"
import { Client } from "@osdk/client";
import { createEditBatch, Edits } from "@osdk/functions";
import { Employee, LaptopRequest } from "@ontology/sdk";

type EmployeeEdit =
    | Edits.Object<Employee>
    | Edits.Object<LaptopRequest>
    | Edits.Link<Employee, "lead">;

function assignEmployee(
    client: Client,
    newEmployee: Osdk.Instance<Employee>,
    leadEmployee: Osdk.Instance<Employee>
): EmployeeEdit[] {

    const batch = createEditBatch<EmployeeEdit>(client);

    batch.create(LaptopRequest, {
        id: Date.now().toString(),
        employeeName: newEmployee.name,
    });
    batch.link(newEmployee, "lead", leadEmployee);

    return batch.getEdits();
}

export default assignEmployee;
```

```python tab="Python"
from functions.api import function, OntologyEdit
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Employee, LaptopRequest
from time import time

@function
def assign_employee(new_employee: Employee, lead_employee: Employee) -> list[OntologyEdit]:

    ontology_edits = FoundryClient().ontology.edits()

    new_laptop_request = ontology_edits.objects.LaptopRequest.create(str(int(time() * 1000)))
    new_laptop_request.employee_name = new_employee.name

    new_employee.lead.set(lead_employee)

    return ontology_edits.get_edits()
```

### 附件

```typescript tab="TypeScript v1"
import { Attachment, Function } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public loadAttachmentContents(attachment: Attachment): Promise<string> {
        return attachment.readAsync().then(blob => blob.text());
    }
}
```

```typescript tab="TypeScript v2"
import { Attachment } from "@osdk/functions";

function loadAttachmentContents(attachment: Attachment): Promise<string> {
    return attachment.fetchContents().then(response => response.text());
}

export default loadAttachmentContents;
```

```python tab="Python"
from functions.api import function, Attachment

@function
def load_attachment_contents(attachment: Attachment) -> str:
    return attachment.read().getvalue().decode('utf-8')
```

### Notification

函数可以返回 Notification 类型，以灵活配置应在平台中发送的通知。例如，您可以编写一个函数，该函数接受诸如 `User` 和对象类型之类的参数，并返回一条带有已配置消息的 Notification。

* 一个 `Notification` 包含两个字段：`ShortNotification` 和 `EmailNotificationContent`。
* `ShortNotification` 表示通知的摘要版本，将显示在 Foundry 平台中。它包含一段简短的 `heading`、`content`，以及一组 `Link`。
* `EmailNotificationContent` 表示通知的富格式版本，可以通过电子邮件对外发送。它包含一个 `subject`、一个由无头 HTML 构成的 `body`，以及一组 `Link`。
* 一个 `Link` 包含面向用户的 `label` 和一个 `linkTarget`。`LinkTarget` 可以是 URL、一个 `OntologyObject`，也可以是 Foundry 中任意资源的 `rid`。

有关如何使用 Notifications API 的示例，请参阅 [我们的指南](/docs/foundry/functions/configure-notifications/)。

```typescript tab="TypeScript v1"
import {
    EmailNotificationContent,
    Function,
    Notification,
    ShortNotification,
} from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public buildNotification(): Notification {
        return Notification.builder()
            .shortNotification(ShortNotification.builder()
                .heading("Issue reminder")
                .content("Investigate this issue.")
                .build())
            .emailNotificationContent(EmailNotificationContent.builder()
                .subject("New issue")
                .body("hello")
                .build())
            .build();
    }
}
```

```typescript tab="TypeScript v2"
import {
    Notification
} from "@osdk/functions";

export default function buildNotification(): Notification {
    return {
        platformNotification: {
            heading: "Issue reminder",
            content: "Investigate this issue.",
            links: []
        },
        emailNotification: {
            subject: "New issue",
            body: "hello",
            links: []
        }
    };
}
```

```python tab="Python"
from functions.api import function, Notification, PlatformNotification, EmailNotification

@function()
def buildNotification() -> Notification:
    return Notification(
        platform_notification=PlatformNotification(
            heading="Issue reminder",
            content="Investigate this issue.",
            links=[]
        ),
        email_notification=EmailNotification(
            subject="New issue",
            body="hello",
            links=[]
        ),
    )

```

## 媒体类型

### 媒体

函数可以接受并返回媒体项。在 TypeScript v1 中，请使用 `MediaItem` 类型。在 TypeScript v2 和 Python 中，请将 `Media` 同时用作输入和输出类型。调用方可以将现有的 `MediaReference`（例如对象的媒体属性）传递给函数。下游使用者可以使用返回值获取内容、提取元数据，或将其附加到另一个对象。有关更多信息，请参阅 [媒体](/docs/foundry/functions/media/)。

```typescript tab="TypeScript v1"
import { Function, MediaItem } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public async echoMedia(media: MediaItem): Promise<string | undefined> {
        const mimeType: string = media.mimeType;
        // Fetch type-specific metadata (page count, dimensions, duration, and so on)
        const metadata = await media.getMetadataAsync();
        // Read the binary contents as a Blob
        const contents: Blob = await media.readAsync();
        // Narrow to a specialized subtype to call type-specific methods
        if (MediaItem.isDocument(media)) {
            const text = await media.extractTextAsync({ startPage: 0, endPage: 1 });
        } else if (MediaItem.isAudio(media)) {
            const transcript = await media.transcribeAsync();
        }
        return undefined;
    }
}
```

```typescript tab="TypeScript v2"
import type { Media } from "@osdk/client";

export default async function echoMedia(media: Media): Promise<Media> {
    // Get the underlying MediaReference
    const mediaReference = media.getMediaReference();
    // Fetch slim metadata: path, sizeBytes, mediaType
    const metadata = await media.fetchMetadata();
    // Fetch contents as a Response; call .blob() or .arrayBuffer() for bytes
    const response = await media.fetchContents();
    const contents = await response.blob();
    return media;
}
```

```python tab="Python"
from foundry_sdk.v2.core.models import MediaReference
from functions.api import function, Media

@function
def echo_media(media: Media) -> Media:
    # Get the underlying MediaReference
    media_reference: MediaReference = media.get_media_reference()
    # Fetch slim metadata: path, size_bytes, media_type
    metadata = media.get_media_metadata()
    # Fetch type-specific metadata (page count, dimensions, duration, and more by type)
    full_metadata = media.get_media_full_metadata()
    # Fetch the binary contents as a BytesIO stream
    contents = media.get_media_content()
    return media
```

## 用户、用户组和主体

主体（Principal）表示 Foundry 用户账户或用户组。这些类型可以作为参数传入函数，以访问与用户或用户组关联的信息，例如用户组的名称，或用户的名字、姓氏或电子邮件地址。所有 Principal 类型均从 `@foundry/functions-api` 包导出。

* `User` 始终具有 username，并且可能具有 `firstName`、`lastName` 或 `email`。它还包含与 `Principal` 关联的所有字段。
* `Group` 具有 name。它还包含与 `Principal` 关联的所有字段。
* `Principal` 可以是 `User` 或 `Group`。您可以检查 `type` 字段，以确定给定的 `Principal` 是 `User` 还是 `Group`。除了 `User` 和 `Group` 特有的字段外，`Principal` 还具有一个 `id`、一个 `realm`，以及一个 `attributes` 字典。

### User

```typescript tab="TypeScript v1"
import { Function, User } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public getUserEmail(user: User): string {
        return user.email;
    }
}
```

```typescript tab="TypeScript v2"
import { UserId } from "@osdk/functions";
import { Users } from "@osdk/foundry.admin";
import { Client } from "@osdk/client";

export default function getUserEmail(client:Client, userId: UserId): string {
    const user = Users.get(client, userId)
    return user.email;
}
```

```python tab="Python"
from functions.api import function, UserId
from foundry_sdk import FoundryClient
import foundry_sdk

@function()
def getUserEmail(user_id: UserId) -> string:
    client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")
    user = client.admin.User.get(user_id)
    return user.email
```

### Group

```typescript tab="TypeScript v1"
import { Function, Group } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public getGroupName(group: Group): string {
        return group.name;
    }
}
```

```typescript tab="TypeScript v2"
import { GroupId } from "@osdk/functions";
import { Groups } from "@osdk/foundry.admin";
import { Client } from "@osdk/client";

export default function getGroupName(client: Client, groupId: GroupId): string {
    const group = Groups.get(client, groupId)
    return group.name;
}
```

```python tab="Python"
from functions.api import function, GroupId
from foundry_sdk import FoundryClient
import foundry_sdk

@function()
def getGroupName(group_id: GroupId) -> string:
    client = FoundryClient(auth=foundry_sdk.UserTokenAuth(...), hostname="example.palantirfoundry.com")
    group = client.admin.Group.get(group_id)
    return group.name
```

### 主体

```typescript tab="TypeScript v1"
import { Function, Principal } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public getPrincipalType(principal: Principal): string {

        switch (principal.type) {
            case "user":
                return "User";
            case "group":
                return "Group";
            default:
                return "Unknown";
        }
    }
}
```

```typescript tab="TypeScript v2"
import { GroupId, Principal, UserId } from "@osdk/functions";

export default async function getPrincipals(client: Client, userId: UserId, groupId: GroupId): Principal[] {
    return [{type: "user", id: userId}, {type: "group", id: groupId}];
}
```

```python tab="Python"
from functions.api import Array, function, GroupId, Principal, UserId

@function()
def getPrincipals(user_id: UserId, group_id: GroupId) -> Array[Principal]:
    return [Principal.user(user_id), Principal.group(group_id)]
```

## 几何类型

几何类型用于在函数中表示空间数据和地理形状。支持以下两种几何类型：

* **GeoPoint** 表示由经度和纬度坐标构成的单个地理点。
* **GeoShape** 表示任何有效的 GeoJSON 几何对象，包括 Points、Polygons、LineStrings 和其他形状。

这些类型遵循 [GeoJSON 规范 ↗](https://geojson.org/)，可用于空间操作、地图绘制和地理分析。按照 GeoJSON 规范，位置参数采用经度、纬度的顺序。

### GeoPoint

以下示例展示了如何创建并返回 GeoPoint。

```typescript tab="TypeScript v1"
import { Function, GeoPoint } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public createPoint(): GeoPoint {
        return GeoPoint.fromCoordinates({
            latitude: 37.7749,
            longitude: -22.4194
        });
    }
}
```

```typescript tab="TypeScript v2"
import { Point } from "@osdk/functions";

function createPoint(): Point {
    return {
        type: "Point",
        coordinates: [-22.4194, 37.7749]
    };
}

export default createPoint;
```

```python tab="Python"
from functions.api import function, GeoPoint

@function
def create_point() -> GeoPoint:
    return GeoPoint(type="Point", coordinates=[-22.4194, 37.7749])
```

### GeoShape

以下示例展示了如何创建并返回 Polygon。

```typescript tab="TypeScript v1"
import { Function, Polygon, GeoPoint } from "@foundry/functions-api";

export class MyFunctions {
    @Function()
    public createPolygon(): Polygon {
        const ring: GeoPoint[] = [
            GeoPoint.fromCoordinates({ latitude: 37.8, longitude: -22.4 }),
            GeoPoint.fromCoordinates({ latitude: 37.8, longitude: -22.5 }),
            GeoPoint.fromCoordinates({ latitude: 37.7, longitude: -22.5 }),
            GeoPoint.fromCoordinates({ latitude: 37.7, longitude: -22.4 }),
            GeoPoint.fromCoordinates({ latitude: 37.8, longitude: -22.4 })
        ];
        return Polygon.fromLinearRings([ring]);
    }
}
```

```typescript tab="TypeScript v2"
import { Geometry } from "@osdk/functions";

function createPolygon(): Geometry {
    return {
        type: "Polygon",
        coordinates: [[
            [-22.4, 37.8],
            [-22.5, 37.8],
            [-22.5, 37.7],
            [-22.4, 37.7],
            [-22.4, 37.8]
        ]]
    };
}

export default createPolygon;
```

```python tab="Python"
from functions.api import function, Polygon

@function
def create_polygon() -> Polygon:
    return Polygon(
        type="Polygon",
        coordinates=[[
            [-22.4, 37.8],
            [-22.5, 37.8],
            [-22.5, 37.7],
            [-22.4, 37.7],
            [-22.4, 37.8]
        ]])
```

[本体编辑函数](/docs/foundry/functions/edits-overview/)](url)可以从 GeoJSON 字符串设置 `geoshape` 属性，但转换步骤因语言而异：

* **TypeScript v1：** `GeoShape.fromGeoJson()` 接受解析后的 GeoJSON 几何图形或几何图形集合，因此请先解析字符串，再传入该函数。
* **TypeScript v2：** `Geometry` 是普通的 GeoJSON 对象，因此无需使用转换函数；直接为解析后的值赋值即可。
* **Python：** 每个具体的几何类（例如 `Polygon` 或 `LineString`）都提供一个接受 JSON 字符串本身的 `from_geo_json()` 方法。`GeoShape` 类型不提供此方法，因此请使用与预期几何图形相对应的类。

以下示例使用 JSON 字符串设置 `Region` 对象的 `geoshape` 属性。

```typescript tab="TypeScript v1"
import { OntologyEditFunction, Edits, GeoShape } from "@foundry/functions-api";
import { Region } from "@foundry/ontology-api";

export class MyFunctions {
    @Edits(Region)
    @OntologyEditFunction()
    public updateBoundary(region: Region, boundary: string): void {
        region.boundary = GeoShape.fromGeoJson(JSON.parse(boundary));
    }
}
```

```typescript tab="TypeScript v2"
import { Region } from "@ontology/sdk";
import { Client, Osdk } from "@osdk/client";
import { createEditBatch, Edits, Geometry } from "@osdk/functions";

type RegionEdit = Edits.Object<Region>;

function updateBoundary(
    client: Client,
    region: Osdk.Instance<Region>,
    boundary: string
): RegionEdit[] {
    const batch = createEditBatch<RegionEdit>(client);

    batch.update(region, { boundary: JSON.parse(boundary) as Geometry });

    return batch.getEdits();
}

export default updateBoundary;
```

```python tab="Python"
from functions.api import function, OntologyEdit, Polygon
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Region

@function(edits=[Region])
def update_boundary(region: Region, boundary: str) -> list[OntologyEdit]:
    ontology_edits = FoundryClient().ontology.edits()

    editable_region = ontology_edits.objects.Region.edit(region)
    editable_region.boundary = Polygon.from_geo_json(boundary)

    return ontology_edits.get_edits()
```
