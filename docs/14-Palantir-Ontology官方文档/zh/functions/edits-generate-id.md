<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/edits-generate-id/
  原文标题: Documentation | TypeScript v1 > Generate unique IDs for new objects
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 为新对象生成唯一 ID

编写用于创建对象的[本体编辑函数](/docs/foundry/functions/edits-overview/)时，你可能需要为新创建的对象生成唯一 ID。

## TypeScript v2

TypeScript v2 没有内置或特定于平台的 UUID 生成器。请使用标准 UUID 库，例如来自 npm 的 [`uuid` 包 ↗](https://www.npmjs.com/package/uuid)。

### 安装包

将 `uuid` 包添加到存储库的依赖项中：

```bash
npm install uuid
npm install --save-dev @types/uuid
```

### 在代码中使用该包

```typescript
import { v4 as uuidv4 } from 'uuid';

export default function createFlightScenario(): void {
    const uniqueId = uuidv4();
    // Use uniqueId as the primary key for your new object
}
```

## TypeScript v1

:::callout{theme="success"}
以下文档专门适用于 TypeScript v1 函数。如需更多[强大功能](/docs/foundry/functions/language-feature-support/#typescript-v1-vs-typescript-v2)（包括对本体 SDK 和可配置资源请求的支持），我们建议[迁移到 TypeScript v2](/docs/foundry/functions/typescript-v2-migration/)。
:::

在 TypeScript v1 函数中，使用 `@foundry/functions-utils` 包生成全局唯一标识符。

### 导入该包

`@foundry/functions-utils` 包默认已安装，但如果 `package.json` 文件中不存在该包：

* 在 `"dependencies"` 部分中添加 `"@foundry/functions-utils": "0.1.0"`

如[添加依赖项的文档](/docs/foundry/functions/add-dependencies/)]所述，请记得重启 Code Assist，以便自动补全功能可以使用新包。

### 在代码中使用该包

要生成唯一 ID，可以使用 `@foundry/functions-utils` 包中的 `Uuid.random()` 工具函数。下面的代码示例展示了如何在示例本体编辑函数中使用 `random` 函数。

```typescript
import { OntologyEditFunction, Timestamp } from "@foundry/functions-api";
import { Objects } from "@foundry/ontology-api";
import { Uuid } from "@foundry/functions-utils";

export class ExampleEditFunctions {
    @Edits(FlightScenario)
    @OntologyEditFunction()
    public createFlightScenario(): void {
        const scenario = Objects.create().flightScenarios(Uuid.random());
        scenario.scenarioName = "New scenario";
        scenario.creationTime = Timestamp.now();
    }
}
```
