<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/unit-test-object-searches/
  原文标题: Documentation | Unit testing (TSv1) > Stub object searches and aggregations
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 为对象搜索和聚合设置桩

在编写单元测试时，你可能需要为对象集搜索或对象聚合预置答案（也称为“桩”），以指定代码在编写单元测试时发出的调用所返回的响应。你需要从 `"@foundry/functions-testing-lib"` 导入 `{ whenObjectSet }` 才能使用桩。

#### 测试对象集上的过滤器

```typescript
import { Objects } from "@foundry/ontology-api";

const objectSet = Objects.search().objectType();

expect(myFunctions.filterObjectSet(objectSet))
        .toEqual(objectSet.filter(s => s.prop.range().gte(0)))
```

#### 使用桩测试对象属性上的聚合

你可以使用桩定义聚合调用的响应。

```typescript
import { whenObjectSet } from "@foundry/functions-testing-lib"

whenObjectSet(Objects.search().objectType().sum(s => s.property)).thenReturn(55);
```

这意味着每当运行 `Objects.search().objectType().sum(s => s.property))` 时，结果都会是 55。

#### 使用桩测试对象

你还可以使用桩定义某些对象搜索的响应。

```typescript
import { whenObjectSet } from "@foundry/functions-testing-lib";

whenObjectSet(Objects.search().objectType().orderBy().takeAsync(10)).thenReturn([employeeObj])
await expect(myFunctions.aggregateSum(objectSet)).resolves.toEqual(65);
```

这意味着每当运行这个特定的对象搜索聚合时，属性求和结果都会解析为 65。

#### 使用桩测试不同的对象集

通过重载搜索构造函数，可以模拟多个特定的对象集搜索。你必须为每个对象提供一个 `rid` 属性。

```typescript
import { whenObjectSet } from "@foundry/functions-testing-lib";

const objA = Objects.create().objectType('a');
const objB = Objects.create().objectType('b');

objA.rid = 'ridA';
objB.rid = 'ridB';

whenObjectSet(Objects.search().ObjType([objA]).all()).thenReturn([objA]);
whenObjectSet(Objects.search().ObjType([objB, objB]).all()).thenReturn([objA, objB]);
```

#### 使用桩测试链接遍历

你可以使用桩来替代 `searchAround` 遍历，其方式与任何其他对象集搜索相同，包括从单个对象开始并使用搜索构造函数对其进行转换时。遍历方法名根据[链接类型字段名](/docs/foundry/functions/api-objects-links/#link-types)]生成，并且必须为传递给搜索构造函数的每个对象提供一个 `rid` 属性。

```typescript
import { whenObjectSet } from "@foundry/functions-testing-lib";

const objA = Objects.create().objectType('a');
const objB = Objects.create().objectType('b');

objA.rid = 'ridA';

whenObjectSet(Objects.search().ObjType([objA]).searchAroundLinkField().all()).thenReturn([objB]);
```

有关在桩对象上设置链接状态的示例，请参阅[验证本体编辑](/docs/foundry/functions/unit-test-ontology-edits/#verify-link-creation-to-an-object)]。
