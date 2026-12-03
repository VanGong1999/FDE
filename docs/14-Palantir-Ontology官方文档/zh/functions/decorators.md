<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/decorators/
  原文标题: Documentation | TypeScript v1 > Decorators
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 装饰器

:::callout{theme="success"}
以下文档专适用于 TypeScript v1 函数。如需更多[强大的功能](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)（包括对本体 SDK 和可配置资源请求的支持），我们建议[迁移到 TypeScript v2](/docs/foundry/functions/typescript-v2-migration/)。
:::

[TypeScript ↗](https://www.typescriptlang.org/docs/handbook/basic-types.html) 函数声明为 [TypeScript 类 ↗](https://www.typescriptlang.org/docs/handbook/classes.html) 的方法。函数要被发现并发布，需要满足以下要求：

* 该方法必须为 `public`
* 该方法所属的类必须从 `functions-typescript/src/index.ts` 文件导出
* 该方法必须使用从 `@foundry/functions-api` 包导入的以下装饰器之一进行修饰：
  * `@Function()`：用于通用函数。
  * [`@OntologyEditFunction()`](/docs/foundry/functions/api-ontology-edits/)：用于为操作提供支持的函数。
    * 使用 [`@OntologyEditFunction()`](/docs/foundry/functions/api-ontology-edits/) 方法时，可以选择通过 `@Edits([object type])` 装饰器指定对象溯源信息。
    * 如果未使用 `@Edits([object type])` 装饰器，则会尽最大努力通过代码静态分析来推断对象溯源信息。
  * [`@Query({ apiName: "userDefinedAPIName"})`](/docs/foundry/functions/query-functions/)：用于您希望通过 [Foundry API](/docs/foundry/api/general/overview/introduction/) 执行的只读查询。此装饰器不应与 `@Function` 装饰器同时使用；应单独使用。

以下是按此方式正确导出的函数示例：

```typescript
import { Function, OntologyEditFunction, Query, Integer, Edits } from "@foundry/functions-api";
import { Employee, Objects, ObjectSet } from "@foundry/ontology-api";

export class MyUsefulFunctions {
    @Function()
    public incrementNumber(x: Integer): Integer {
        return x + 1;
    }

    @Edits(Employee)
    @OntologyEditFunction()
    public updateName(employee: Employee, newName: string): void {
        employee.firstName = newName;
    }

    @Query({ apiName: "getEmployeesByName" })
    public async getEmployeesByName(name: string): Promise<ObjectSet<Employee>> {
        return Objects.search().employee().filter(employee => employee.firstName.exactMatch(name));
    }
}
```

任何私有方法或未使用相关装饰器进行修饰的方法均不会发布到函数注册表。这使用户能够创建辅助函数和实用工具，以便复用或整理。

:::callout{theme="warning" title="重新发布"}
TypeScript 存储库中的每个函数均由其类名和方法名唯一标识——如果您更改了类名或方法名，该函数将以新的标识符发布。
:::
