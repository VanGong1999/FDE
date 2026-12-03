<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/streaming-functions/
  原文标题: Documentation | Language-agnostic features > Streaming functions
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 流式函数

Python 和 TypeScript v2 函数可以分块流式返回一次执行的结果。当数据随时间逐渐可用时，这种方式非常有用，可以让调用方应用程序在结果完整生成之前就开始处理。

## 编写具有流式响应的函数

要流式返回响应，Python 函数必须将返回类型标注为 `Iterable[T]`，并使用 `yield` 关键字在值可用时将其产出。在 TypeScript 中，必须在 `function` 关键字后添加 `*` 字符来声明异步生成器函数，将返回类型指定为 `AsyncIterable<T>`，并使用 `yield` 关键字在值可用时将其产出。

以下示例展示了函数如何返回整数流，其中每个整数之间间隔一秒：

```python tab="Python"
from functions.api import function
from typing import Iterable
import time

@function
def my_lazy_number_generator(n: int) -> Iterable[int]:
    for i in range(n):
        time.sleep(1)
        yield i
```

```typescript tab="TypeScript v2"
import { Integer } from "@osdk/functions";

export default async function* myLazyNumberGenerator(n: Integer): AsyncIterable<Integer> {
    for (let i = 0; i < n; i++) {
        await new Promise(resolve => setTimeout(resolve, 1_000));
        yield i;
    }
}
```

流式响应函数适用于可能需要一段时间才能生成完整输出的语言模型。通过在模型生成每个响应分块时将其产出，可以提供实时体验，而不必等待完整响应生成完毕。有关在函数中调用语言模型的更多信息，请参阅 [TypeScript v2 和 Python 函数中的语言模型](/docs/foundry/functions/language-models-python-tsv2/)。

以下示例使用 `openai` SDK 调用语言模型，并通过在请求中启用 `stream` 标志来流式返回响应：

```python tab="Python"
from openai import OpenAI
from functions.api import function
from functions.aliases import model
from foundry_sdk.v2.language_models import (
    get_openai_base_url,
    get_foundry_token,
    get_http_client,
)
from typing import Iterable

@function
def create_chat_completion(prompt: str) -> Iterable[str]:
    client = OpenAI(
        api_key=get_foundry_token(preview=True),
        base_url=get_openai_base_url(preview=True),
        http_client=get_http_client(preview=True),
    )

    stream = client.chat.completions.create(
        model=model("gpt55").rid,
        messages=[
            {
                "role": "user",
                "content": prompt,
            },
        ],
        stream=True
    )

    for event in stream:
        if event.choices:
            content = event.choices[0].delta.content
            if content:
                yield content
```

```typescript tab="TypeScript v2"
import { PlatformClient } from "@osdk/client";
import OpenAI from "openai";
import { Aliases } from "@osdk/functions";
import { getFoundryToken, getOpenAiBaseUrl, createFetch } from "@osdk/language-models";

export default async function* createChatCompletion(client: PlatformClient, prompt: string): AsyncIterable<string> {
    const oaiClient = new OpenAI({
        apiKey: await getFoundryToken(client),
        baseURL: getOpenAiBaseUrl(client),
        fetch: createFetch(client),
    });

    const stream = await oaiClient.chat.completions.create({
        model: Aliases.model("gpt55").rid,
        messages: [
            { role: 'user', content: prompt },
        ],
        stream: true
    });

    for await (const event of stream) {
        const content = event.choices[0]?.delta?.content;
        if (content) {
            yield content;
        }
    }
}
```

## 通过本体 SDK 调用流式函数

为流式函数添加标签并发布后，您可以通过 React 应用中的[本体 SDK](/docs/foundry/ontology-sdk/overview/)]、Workshop（低代码应用构建器）中的自定义控件或另一个函数来执行该函数。

:::callout{theme="neutral" title="测试版"}
通过本体 SDK 执行返回流式响应的函数仍处于[测试版](/docs/foundry/platform-overview/development-life-cycle/)]开发阶段。在开发期间，功能可能会发生变化。
:::

```python tab="Python"
from foundry_sdk_runtime import AllowBetaFeatures

with AllowBetaFeatures():
    with client.ontology.queries.create_chat_completion_streaming(prompt="Where is Mount Everest?") as stream:
        for text in stream:
            # ...
```

```typescript tab="TypeScript"
import { __EXPERIMENTAL__NOT_SUPPORTED_YET__executeStreamingFunction } from "@osdk/api/unstable";

const stream = client(__EXPERIMENTAL__NOT_SUPPORTED_YET__executeStreamingFunction).executeStreamingFunction(
    createChatCompletion,
    {
        prompt: "Where is Mount Everest?",
    }
);

for await (const text of stream) {
    // ...
}
```
