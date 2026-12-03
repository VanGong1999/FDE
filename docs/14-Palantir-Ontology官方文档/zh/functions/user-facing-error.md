<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/user-facing-error/
  原文标题: Documentation | Language-agnostic features > User-facing errors
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 面向用户的错误

当函数在平台的其他部分（例如 Workshop（低代码应用构建器）或操作）中运行时，抛出 `UserFacingError`，向用户显示一条具体消息，说明出了什么问题以及如何修复。例如：

```typescript tab="TypeScript v1"
import { Function, UserFacingError } from "@foundry/functions-api";
import { Employee } from "@foundry/ontology-api";

export class MyFunctions {
    @Function()
    public async searchExactlyFiveEmployees(employees: Employee[]): Promise<string> {
        if (employees.length != 5) {
            throw new UserFacingError(`Pass in exactly 5 employees. Received ${employees.length}.`);
        }

        // search employees
    }
}
```

```typescript tab="TypeScript v2"
import { Osdk } from "@osdk/client";
import { Employee } from "@ontology/sdk";
import { UserFacingError } from "@osdk/functions";

export default async function searchExactlyFiveEmployees(employees: Array<Osdk.Instance<Employee>>): Promise<string> {
    if (employees.length != 5) {
        throw new UserFacingError(`Pass in exactly 5 employees. Received ${employees.length}.`);
    }

    // search employees
}
```

```python tab="Python"
from functions.api import function, UserFacingError
from ontology_sdk.ontology.objects import Employee

@function()
def search_exactly_five_employees(
    employees: list[Employee]
) -> str:
    if len(employees) != 5:
        raise UserFacingError(f"Pass in exactly 5 employees. Received {len(employees)}.")

    # search employees
```

在 [Workshop 应用](/docs/foundry/workshop/functions-use/)] 中运行此 [由函数支持的操作](/docs/foundry/action-types/function-actions-overview/)] 时，如果员工人数不正确，用户将看到以下错误：


当 [由函数支持的导出](/docs/foundry/workshop-widgets/button-group/#function-backed-export)] 中使用的函数抛出 `UserFacingError` 时，导出失败 Toast 会显示该错误消息。

编写用户能够据此采取行动的消息：说明哪里出了问题以及需要更改什么，如 `Pass in exactly 5 employees. Received 3.` 所示

如果在应用中看到面向用户的错误，则该消息由函数的作者编写。请按照其中的说明操作，例如更改您的选择内容或输入值，然后重试。如果消息未说明如何解决该问题，请联系应用负责人。
