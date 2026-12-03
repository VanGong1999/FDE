<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/api-objects-links/
  原文标题: Documentation | Functions on objects > Objects and links (TSv1)
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# API：对象与链接

本页介绍 TSv1。TSv2 和 Python 通过本体 SDK 读取对象：请参阅 [按语言划分的对象 API](/docs/foundry/functions/functions-on-objects/#object-apis-by-language)，或在 TypeScript OSDK 参考文档中参阅 [链接](/docs/foundry/ontology-sdk/typescript-osdk/#links)，了解 TSv2 遍历 API。

导入到项目中的每个[对象类型](/docs/foundry/object-link-types/object-types-overview/)都会转换为 TypeScript v1 API，让您可以轻松访问和操作 Foundry 中可用的对象。

### 属性

每个对象类型的[属性](/docs/foundry/object-link-types/properties-overview/)都会转换为该对象类型所生成的 TypeScript 接口上的字段。生成的字段名称采用本体中指定的 API 名称。

您可以使用简单的点号表示法访问每个属性的字段：

```typescript tab="TypeScript v1"
const firstName = employee.firstName;
```

由于属性可能未设置具体值，因此访问属性值时返回的类型可能是 `undefined`。在 TypeScript 中，除非您明确处理 `undefined` 的情况，否则编译器会报错。有关详细信息，请参阅 [本指南](/docs/foundry/functions/undefined-values/)]。

#### 数组属性

在 TypeScript v1 中，对象类型上的数组属性会转换为 `ReadonlyArray` 类型。这样，[编辑](/docs/foundry/functions/api-ontology-edits/)]数组属性的语义就很明确——修改数组属性值的唯一方式是使用一个全新的数组值更新该属性。

因此，在修改数组属性的值之前，请先复制该数组属性：

```typescript tab="TypeScript v1"
// Copy to a new array
let arrayCopy = [...myObject.myArrayProperty];
// Now you can modify the copied array
arrayCopy.push(newItem);
```

TypeScript v2 会将数组属性表示为普通的 `T[]`，而不是 `ReadonlyArray`，因此编译器允许直接修改它。一次编辑仍会替换整个数组值，因此在所有版本中，您都应创建一个新数组并将其赋给该属性。Python 的行为相同；请参阅 [本体编辑](/docs/foundry/functions/python-ontology-edits/)]。

### 链接类型

对象类型之间的[链接类型](/docs/foundry/object-link-types/link-types-overview/)]也会转换为每个对象类型的 TypeScript 接口上的顶层字段。要遍历该链接，请访问相应字段，然后调用用于加载对象的方法之一。链接类型的字段名称也基于本体中指定的 API 名称生成。

Foundry 本体支持定义一对一、一对多和多对多链接类型。访问链接的 `1` 一侧时，生成的字段为 `SingleLink` 类型，您可以使用 `get()` 或 `getAsync()` 方法访问链接对象：

```typescript tab="TypeScript v1"
const manager = employee.manager.get();
```

遍历一对一或多对一链接时，如果不存在链接对象，返回值可能是 `undefined`；请参阅 [指南](/docs/foundry/functions/undefined-values/)]，了解如何处理这些链接中的 `undefined` 值。

访问链接的 `many` 一侧时，生成的字段为 `MultiLink` 类型。您可以使用 `all()` 或 `allAsync()` 方法访问链接对象的 Array。如果没有链接对象，这些方法将返回空 Array：

```typescript tab="TypeScript v1"
const employees = employee.reports.all();
```

遍历链接可能成本较高，因为这需要在后端加载链接的对象信息。有关如何更高效地执行链接遍历，请参阅 [本节](/docs/foundry/functions/optimize-performance/#optimizing-link-traversals)]。

调用 `.all()` 或 `.allAsync()` 返回的链接对象数组属于 `ReadonlyArray` 类型。如果希望修改该数组，请先复制一份：

```typescript tab="TypeScript v1"
let copiedEmployees = [...employee.reports.all()];
```

您可以将链接作为 `ObjectSet` 进行遍历，以避免在内存中加载已链接的对象实例。在 Palantir 本体（Ontology）中创建链接时，系统会为该类型的对象集生成 API，以便对其他链接对象集进行“周边搜索”。

```typescript tab="TypeScript v1"
import { ObjectSet, Employee, OtherObjectType } from "@foundry/ontology-api";

// Assume you have an object set available:
// const employee_id = "123";
// const employeeObjectSet : ObjectSet<Employee> = Objects.search().employee().filter(exactMatch(employee_id));

const linkedObjs: ObjectSet<OtherObjectType> = employeeObjectSet.searchAroundToOtherObjectType();
```

如果对单个对象实例执行操作并从该实例出发进行周边搜索，您将得到一个 `MultiLink<objectType>`。您无法将此 `MultiLink` 转换为 `ObjectSet`；必须先将对象实例转换为对象集，才能切换到其他对象集。

```typescript tab="TypeScript v1"
// Assuming:
// const employee: Employee

// MultiLink can be loaded in memory to process further.

const linkedObjs: MultiLink<objectType> = employee.reports

// Convert a sole object instance to an object set. This statement will take longer than an `employee().filter()` statement.
const employeeObjectSet : ObjectSet<Employee> = Objects.search().employee([employee])

// From there, you can use the above "searchAroundToOtherObjectType" to process only object sets.
```

对于 TSv2 形式，请参阅 TypeScript OSDK 参考文档中的 [链接](/docs/foundry/ontology-sdk/typescript-osdk/#links)，以及用于逐方法转换的[链接遍历映射](/docs/foundry/functions/typescript-v2-migration/#link-traversal-mapping)。有关每个 TSv1 标识符和类型与其 TSv2 对应项的映射，请参阅[标识符参考](/docs/foundry/functions/typescript-v2-migration/#identifier-reference)。

### 本体元数据

函数通过提供对象和属性列表来访问可用的本体。通过访问每个对象类型的常量类型，可以获取本体元数据信息。有关更多详细信息，请参阅以下各节。

:::callout{theme="warning"}
这些本体元数据 API 仅支持 TSv1，不存在 TSv2 或 Python 对应版本。
:::

#### 对象属性元数据

对象属性还包含类型元数据，通过它可以以编程方式访问每个属性的类型。您可以使用此功能处理高级工作流，例如识别给定类型的所有属性，或验证给定属性名称是否具有特定类型。

例如，对于包含员工对象**类型**的本体，您可以按如下方式访问该对象**类型的**属性上的类型信息：

```typescript tab="TypeScript v1"
import { Employee } from "@foundry/ontology-api";
...
const type = Employee.properties.firstName;
```

在这种情况下，如果 `firstName` 是 `Employee` 对象类型上的字符串属性，那么它的类型将为 `StringPropertyBaseType`。

以下属性类型可用：

* `BooleanPropertyBaseType`
* `BytePropertyBaseType`
* `DatePropertyBaseType`
* `FloatPropertyBaseType`
* `TimestampPropertyBaseType`
* `ShortPropertyBaseType`
* `GeohashPropertyBaseType`（用于 `geopoint` 属性，这些属性以前称为 `geohash` 属性。）
* `DecimalPropertyBaseType`
* `StringPropertyBaseType`
* `LongPropertyBaseType`
* `IntegerPropertyBaseType`
* `DoublePropertyBaseType`
* `ArrayPropertyBaseType`
* `VectorPropertyBaseType`
