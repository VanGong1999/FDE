<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/object-identifiers/
  原文标题: Documentation | Functions on objects > Object identifiers
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 对象标识符

本页介绍 TSv1，其中使用 `typeId` 和 `primaryKey` 标识对象。有关 TSv2 字段及其映射方式，请参阅 [识别对象](/docs/foundry/functions/typescript-v2-migration/#identify-objects)。

Founday 中对象的身份有多种表示方式。理解这些不同表示方式，对于在函数中编写正确代码非常重要。本节将介绍标识对象的各种方式，以及这些方式对代码的影响。

## 标识符类型

### 对象 RID

“RID”指 [资源标识符 ↗](https://github.com/palantir/resource-identifier)，这是 Palantir 用于标识实体的一套开源规范。本体对象在创建时会被分配 RID，创建方式既可以是索引底层数据集，也可以是作为某个操作的一部分。

在 TypeScript v1 函数中，每个[本体对象](/docs/foundry/functions/api-objects-links/)都有一个 `rid` 字段，其类型为 `string | undefined`。RID 可能未定义，是因为可以使用[对象创建](/docs/foundry/functions/api-ontology-edits/#creating-objects) API 在函数中创建新对象。新创建对象的 `rid` 值始终为 `undefined`，而现有对象的 `rid` 始终已定义。

### 主键

也可以通过对象类型和主键唯一标识对象。主键是唯一的 `propertyId` 和值对。例如，Employee 对象类型可以通过一个名为 `employeeId` 的 `string` 属性进行唯一标识。

所有本体对象始终都存在 `typeId` 和 `primaryKey` 字段，包括新创建的对象。这是因为创建新对象时必须提供主键。

### 对象标识方式

在 TypeScript v1 中，要唯一标识对象，必须同时提供 `typeId` 和 `primaryKey`，因为对象类型和主键是两个独立的字段。

## 对代码的影响

### 检查是否相等

在函数中，每个本体对象都使用一个 [JavaScript 对象 ↗](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object) 表示。同一个本体对象可能由多个 JavaScript 对象表示。例如，如果多次从[对象搜索](/docs/foundry/functions/api-object-sets/)中加载同一个本体对象，或者除了通过参数传入某个对象外，还从对象搜索中加载该对象，就可能出现这种情况：

```typescript tab="TypeScript v1"
public myFunction(employee: Employee): void {
    const employee2 = Objects.search().employee()
        .filter(e => e.id.exactMatch(employee.id))
        .all()[0];
    console.log(employee == employee2); // false
    console.log(employee === employee2); // false
    console.log(employee.id === employee2.id); // true
}
```

在上例中，尽管 `employee` 和 `employee2` 指向同一个概念上的本体对象，但使用 `==` 和 `===` 运算符对它们进行比较时，结果仍为 `false`，因为这两个变量引用的是两个不同的 JavaScript 对象。仅比较 `rid` 字段可能存在问题，因为新创建对象的 `rid` 为 `undefined`。

因此，比较两个本体对象是否相等的最佳方式是比较 `typeId` 和 `primaryKey`：

```typescript tab="TypeScript v1"
function isEqual(o1: OntologyObject, o2: OntologyObject) {
    return o1.typeId === o2.typeId
        && JSON.stringify(o1.primaryKey) == JSON.stringify(o2.primaryKey);
}
```

之所以需要这两个值，是因为主键仅在单一对象类型内唯一。

### 对象映射

通常，存储从对象到某个值的映射会很有用。例如，你可能希望遍历对象数组并存储对应值，以提高查找效率。

由于上述相等性检查问题，您无法将本体对象本身用作 JavaScript Map 中的键。您可以改用 [FunctionsMap](/docs/foundry/functions/types-reference/#collection-types)，它是专门为支持将 OntologyObjects 作为键而设计的。
