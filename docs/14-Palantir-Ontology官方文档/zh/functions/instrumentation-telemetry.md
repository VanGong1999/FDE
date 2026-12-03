<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/instrumentation-telemetry/
  原文标题: Documentation | Function management > Instrumentation and telemetry
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 函数中的检测与遥测

你可以从函数中发出某些类型的遥测数据，以便对生产工作流进行监控和调试。

有关如何查看函数发出的遥测数据，请参阅我们的[本体与 AIP 可观测性文档](/docs/foundry/aip-observability/overview/)。

## 支持的遥测类型

下表概述了每种函数语言所支持的遥测类型。所有函数类型都会自动创建一个覆盖函数总执行时长的 span，以及一条请求日志。

| 语言 | 日志 | Span | 指标 |
| ------------- | ---- | ----------------------------- | ------------------------------- |
| TypeScript v1 | 是 | 仅支持产品定义的 span\```typescript tab="TypeScript v1"
export class MyFunctions {
    @Function()
    public myFunction(name: string): string {
        console.log(`This is a custom log line, ${name}.`);
        return `Hello, ${name}!`;
    }
}
``` | 仅支持产品定义的指标\```typescript tab="TypeScript v2"
import { logs } from "@opentelemetry/api-logs";

const logger = logs.getLogger("my-function");

export default function myFunction(name: string): string {
    logger.emit({
        body: "This is a custom log line.",
        attributes: {
            name
        },
    });

    // You can also use the global console object
    console.log(`This is a custom log line, ${name}.`);

    return `Hello, ${name}!`;
}
``` |
| TypeScript v2 | 是 | 是\```python tab="Python"
import logging

from functions.api import function

logger = logging.getLogger(__name__)

@function
def my_function(name: str) -> str:
    logger.info("This is a custom log line.")
    return f"Hello, {name}!"
``` | 仅支持产品定义的指标\```typescript tab="TypeScript v2"
import { logs } from "@opentelemetry/api-logs";

const logger = logs.getLogger("my-function");

export default function myFunction(name: string): string {
    logger.emit({
        body: "This is a custom log line.",
        attributes: {
            name
        },
    });

    // You can also use the global console object
    console.log(`This is a custom log line, ${name}.`);

    return `Hello, ${name}!`;
}
``` |
| Python | 是 | 是\```python tab="Python"
import logging

from functions.api import function

logger = logging.getLogger(__name__)

@function
def my_function(name: str) -> str:
    logger.info("This is a custom log line.")
    return f"Hello, {name}!"
``` | 仅支持产品定义的指标\```typescript tab="TypeScript v2"
import { logs } from "@opentelemetry/api-logs";

const logger = logs.getLogger("my-function");

export default function myFunction(name: string): string {
    logger.emit({
        body: "This is a custom log line.",
        attributes: {
            name
        },
    });

    // You can also use the global console object
    console.log(`This is a custom log line, ${name}.`);

    return `Hello, ${name}!`;
}
``` |

\```typescript tab="TypeScript v1"
export class MyFunctions {
    @Function()
    public myFunction(name: string): string {
        console.log(`This is a custom log line, ${name}.`);
        return `Hello, ${name}!`;
    }
}
``` TypeScript v1 函数中的产品定义 span 包括对象加载、查询执行等操作。

\```typescript tab="TypeScript v2"
import { logs } from "@opentelemetry/api-logs";

const logger = logs.getLogger("my-function");

export default function myFunction(name: string): string {
    logger.emit({
        body: "This is a custom log line.",
        attributes: {
            name
        },
    });

    // You can also use the global console object
    console.log(`This is a custom log line, ${name}.`);

    return `Hello, ${name}!`;
}
``` Foundry 会记录所有类型函数的总执行时长。

\```python tab="Python"
import logging

from functions.api import function

logger = logging.getLogger(__name__)

@function
def my_function(name: str) -> str:
    logger.info("This is a custom log line.")
    return f"Hello, {name}!"
``` TypeScript v2 和 Python 函数会自动为所有出站网络请求添加检测instrumentation，你也可以添加自定义 span。

### 日志

你可以从函数中发出自定义日志，并事后查看这些日志。以下示例展示了如何从 TypeScript v1、TypeScript v2 和 Python 函数中发出日志。

在 TypeScript v2 函数中，Foundry 会配置 OpenTelemetry SDK 的全局 logger provider，你可以从中获取 logger。如果你希望使用第三方日志库，必须对其进行配置，使其通过从全局 logger provider 获取的 logger 发出日志。

```typescript tab="TypeScript v1"
export class MyFunctions {
    @Function()
    public myFunction(name: string): string {
        console.log(`This is a custom log line, ${name}.`);
        return `Hello, ${name}!`;
    }
}
```

```typescript tab="TypeScript v2"
import { logs } from "@opentelemetry/api-logs";

const logger = logs.getLogger("my-function");

export default function myFunction(name: string): string {
    logger.emit({
        body: "This is a custom log line.",
        attributes: {
            name
        },
    });

    // You can also use the global console object
    console.log(`This is a custom log line, ${name}.`);

    return `Hello, ${name}!`;
}
```

```python tab="Python"
import logging

from functions.api import function

logger = logging.getLogger(__name__)

@function
def my_function(name: str) -> str:
    logger.info("This is a custom log line.")
    return f"Hello, {name}!"
```

#### 日志最佳实践

请遵循以下日志实践：

* **选择合适的日志级别：** 常规操作使用 `INFO`，可恢复的问题使用 `WARN`，失败使用 `ERROR`，详细诊断使用 `DEBUG`。
* **包含相关上下文：** 添加标识符、计数和操作细节，以帮助理解执行流程。
* **避免记录敏感数据：** 不要记录凭据、可能包含敏感信息的完整 API 响应或其他安全敏感内容。

有关如何编写有效日志、查看服务日志以及按日志级别过滤的详细指南，请参阅[服务日志与调试](/docs/foundry/aip-observability/service-logs-and-debugging/)。

### Span

你还可以在 TypeScript v2 和 Python 函数中创建自定义 span，以跟踪特定操作的耗时。以下示例展示了如何创建自定义 span。

在 TypeScript v2 和 Python 函数中，Foundry 将配置 OpenTelemetry SDK 的全局追踪器提供程序，您可以从中获取追踪器。如果要使用第三方库进行追踪，必须将这些库配置为通过从全局追踪器提供程序获取的追踪器发出追踪数据。

```typescript tab="TypeScript v2"
import { trace } from "@opentelemetry/api";
import { Integer } from "@osdk/functions";

const tracer = trace.getTracer("my-function");

export default function sqrt(n: Integer): Integer {
    const sqrt = tracer.startActiveSpan("my-custom-span", (span) => {
        try {
            return Math.sqrt(n);
        } finally {
            span.end();
        }
    });

    return sqrt;
}
```

```python tab="Python"
import math

from functions.api import function

from opentelemetry import trace

tracer = trace.get_tracer(__name__)

@function
def sqrt(n: int) -> int:
    with tracer.start_as_current_span("my-custom-span"):
        return math.sqrt(n)
```
