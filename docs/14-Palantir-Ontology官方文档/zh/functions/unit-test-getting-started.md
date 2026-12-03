<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/unit-test-getting-started/
  原文标题: Documentation | Unit testing (TSv1) > Getting started
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 入门

函数原生支持 [Jest ↗](https://jestjs.io/) 单元测试。请按照本指南中的步骤，为你的代码仓库配置单元测试工具。

默认情况下，函数中包含一个位于测试文件 `functions-typescript/src/__tests__/index.ts` 中的单元测试。你可以在 `__tests__` 文件夹中的任意位置创建测试文件。

## 示例

例如，我们可能希望测试以下函数 `addOne`，其位于 `functions-typescript/src/index.ts` 中：

```typescript
import { Function, Integer } from "@foundry/functions-api";

export class MyFunctions {

    @Function()
    public addOne(n: Integer): Integer {
         return n + 1;
    }
}
```

我们可以通过编写以下测试 `test add one` 来测试函数 `addOne`：

```typescript
import { MyFunctions } from ".."

describe("example test suite", () => {
    const myFunctions = new MyFunctions();
    test("test add one", () => {
        expect(myFunctions.addOne(42)).toEqual(43);
    });
});
```

有关可用的完整测试 API，请参阅 [Jest API ↗](https://jestjs.io/docs/en/api)。

## 运行测试

你可以点击右上角的 `Test` 按钮运行所有测试，也可以点击每项测试对应行号旁的三角形“播放”按钮，单独运行每项测试。


点击 **提交** 后，所有测试也会在 Checks 中运行：


## 后续步骤

接下来，了解用于测试与本体交互的函数的一系列可用选项：

* [创建桩对象](/docs/foundry/functions/unit-test-stub-objects/)
* [验证本体编辑](/docs/foundry/functions/unit-test-ontology-edits/)
* [为对象搜索和聚合创建桩](/docs/foundry/functions/unit-test-object-searches/)
