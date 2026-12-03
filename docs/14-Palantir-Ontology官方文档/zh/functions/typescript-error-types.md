<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/typescript-error-types/
  原文标题: Documentation | TypeScript v1 > Error types
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 错误类型

:::callout{theme="success"}
以下文档专适用于 TypeScript v1 函数。如需[更稳健的能力](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)]，包括支持本体 SDK 和可配置的资源请求，建议[迁移到 TypeScript v2](/docs/foundry/functions/typescript-v2-migration/)]。
:::

除了在 TypeScript 函数上声明[输出类型](/docs/foundry/functions/types-reference/)]之外，您还可以声明错误类型。这对于在查询场景中传播和处理错误尤其有用。

## 定义错误类型

您可以使用 `@foundry/functions-api` 导出的 `FunctionsError` 类型定义错误类型。它接受两个类型参数：一个字符串名称，以及一个默认为空对象的可选类型。函数的任何[有效输出类型](/docs/foundry/functions/types-reference/)]都可以用作错误类型，包括对象和对象集。

您可以将多个 `FunctionsError` 类型联合起来，为函数定义一组可能的错误。例如，可以为获取员工同事的函数定义以下错误类型：

```typescript
import { FunctionsError } from "@foundry/functions-api";
import { Employee } from "@foundry/ontology-api";

type GetTeammatesError =
    | FunctionsError<"EmployeeNotFoundForId", string>
    | FunctionsError<"MultipleEmployeesFoundForId", { employees: Employee[], employeeId: string }>
```

## 在函数上声明错误类型

要在 TypeScript 函数上声明错误类型，可以使用 `@foundry/functions-api` 导出的 `FunctionsResult` 类型。它接受两个类型参数：一个输出类型和一个错误类型。

使用上一节中的 `GetTeammatesError` 示例，可以按如下方式在函数上声明错误类型：

```typescript
import { Function, FunctionsError, FunctionsResult } from "@foundry/functions-api";
import { Employee } from "@foundry/ontology-api";

type GetTeammatesError =
    | FunctionsError<"EmployeeNotFoundForId", string>
    | FunctionsError<"MultipleEmployeesFoundForId", { employees: Employee[], employeeId: string }>

@Function()
public getTeammates(employeeId: string): FunctionsResult<Employee[], GetTeammatesError> {
    ...
}
```

默认情况下，`FunctionsResult` 类型包含 TypeScript 函数运行时基础设施可能返回的以下几种错误：

* **`FunctionsTypeScriptExecutorService:CpuTimeoutError`：** 当函数超出 CPU 时间限制时返回。
* **`FunctionsTypeScriptExecutorService:WallTimeoutError`：** 当函数超出墙钟时间限制时返回。
* **`FunctionsTypeScriptExecutorService:OutOfMemoryError`：** 当函数超出内存限制时返回。
* **`FunctionsTypeScriptExecutorService:RuntimeError`：** 当函数遇到其他运行时错误时返回。

## 在函数中返回输出和错误

要返回输出和错误，可以使用 `@foundry/functions-api` 导出的 `FunctionsResult.ok` 和 `FunctionsResult.err` 方法：

* **`FunctionsResult.ok`：** 接受单个输出值作为参数。
* **`FunctionsResult.err`：** 接受错误名称和错误值作为参数。

使用上一节中的 `getTeammates` 示例，可以按如下方式返回输出和错误：

```typescript
import { Function, FunctionsError, FunctionsResult } from "@foundry/functions-api";
import { Employee } from "@foundry/ontology-api";

type GetTeammatesError =
    | FunctionsError<"EmployeeNotFoundForId", string>
    | FunctionsError<"MultipleEmployeesFoundForId", { employees: Employee[], employeeId: string }>

@Function()
public getTeammates(employeeId: string): FunctionsResult<Employee[], GetTeammatesError> {
    const employees = await Objects.search().employee([employeeId]).allAsync();
    if (employees.length === 0) {
        return FunctionsResult.err("EmployeeNotFoundForId", employeeId);
    }

    if (employees.length > 1) {
        return FunctionsResult.err("MultipleEmployeesFoundForId", { employees, employeeId });
    }

    const employee = employees[0];
    const teammates = await employee.teammates.allAsync();
    return FunctionsResult.ok(teammates);
}
```

## 处理查询中的错误

当一个带有错误类型的函数[从另一个存储库中作为查询调用](/docs/foundry/functions/query-functions/#call-a-query-function)]时，它会返回 `Result` 类型响应，其结果可以是 `ok` 或 `err`。

您可以使用从 `@foundry/functions-api` 导出的 `isOk` 或 `isErr` 类型守卫来区分这两种可能的结果。例如，假设您还[将其发布为查询](/docs/foundry/functions/query-functions/#query-decorator)]，则可以调用上一节中的 `getTeammates` 示例，并按如下方式处理响应：

```typescript
import { Function, isOk } from "@foundry/function-api";
import { getTeammates } from "@foundry/ontology-api/queries";

@Function()
public async myFunction(employeeId: string): Promise<string> {
    const result = await getTeammates({ employeeId });

    if (isOk(result)) {
        const teammates = result.value;
        // Do something with "teammates" here
        ...
    }

    // You can inspect the "name" field to case on each error by name and use the "value" field to get the error value
    switch (result.error.name) {
        case "EmployeeNotFoundForId": ...
        case "MultipleEmployeesFoundForId": ...
        case "FunctionsTypescriptExecutorService:OutOfMemoryError": ...
        ...
    }
}
```
