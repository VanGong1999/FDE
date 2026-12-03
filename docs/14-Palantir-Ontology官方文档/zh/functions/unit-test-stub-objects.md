<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/unit-test-stub-objects/
  原文标题: Documentation | Unit testing (TSv1) > Create stub objects
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 创建桩对象

您可以使用 `Objects.create()` 创建并定义模拟对象，其用法与常规函数相同。随后，您可以在编写单元测试时使用这些模拟对象。示例如下：

```typescript
import { MyFunctions } from ".."

import { Objects, ExampleDataAirport } from "@foundry/ontology-api";

describe("example test suite", () => {
    const myFunctions = new MyFunctions();

    test("test created objects", () => {
        const JFK = Objects.create().exampleDataAirport("JFK Test");
        JFK.displayAirportName = "John F. Kennedy International";
        expect(myFunctions.getAirportName(JFK)).toEqual("John F. Kennedy International");
    });
});
```

供参考，上述示例使用的是 Jest 语法 [`expect(...).toEqual(...)` ↗](https://jestjs.io/docs/expect#toequalvalue)。
