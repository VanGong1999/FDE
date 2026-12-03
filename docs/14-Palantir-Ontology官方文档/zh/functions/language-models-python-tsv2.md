<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/language-models-python-tsv2/
  原文标题: Documentation | Models > Language models in TypeScript v2 and Python functions
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# TypeScript v2 和 Python 函数中的语言模型

Palantir 提供了一组可在函数中使用的语言模型。[详细了解 Palantir 提供的大语言模型](/docs/foundry/aip/supported-llms/)。

## 前提条件

要使用 Palantir 提供的语言模型，请确保：

* [AIP（AI 平台）已在你的账户中启用](/docs/foundry/aip/enable-aip-features/)。
* 你拥有使用 [AIP 构建器功能](/docs/foundry/aip/aip-features/#aip-applications-and-builder-capabilities) 的权限。

## 导入语言模型

要开始使用语言模型，你必须按照以下步骤将特定模型导入函数代码仓库：

1. 在**资源导入**面板中打开 **Platform SDK** 标签页。 <br><br>
    <br><br>
2. 要导入新的语言模型，请在右上角选择 **添加 > 模型**。此时会打开一个窗口，你可以在其中查看可用的 Palantir 提供模型和已注册模型。 <br><br>
    <br><br>
3. 选择要导入的模型，然后选择 **确认选择**。此时会打开一个配置对话框，你可以在其中为每个选定的模型配置别名。选择别名旁边的铅笔图标进行编辑，或选择保留默认值。

:::callout{theme="warning"}
每个模型都必须有一个别名，并且该别名在代码仓库内必须唯一。
:::


4. 导入的模型将显示在**资源导入**侧面板的 **Platform SDK** 标签页中。选择别名旁边的铅笔图标，即可在原地编辑任何别名。


你也可以在 **Platform SDK** 标签页中定义 [自定义别名](/docs/foundry/functions/custom-aliases/)。自定义别名用于存储配置参数、功能开关或环境特定设置，安装者可在 Marketplace 安装期间自定义这些内容。

## 编写使用语言模型的函数

TypeScript v2 和 Python 函数中的语言模型使用代理端点与模型交互。以下示例使用了 [OpenAI 聊天补全代理端点](/docs/foundry/api/v2/llm-apis/models/openai-chat-completions-proxy/)。你可以从文档侧面板中选择其他提供商。

如下示例中使用的 `openai` 等第三方库不会预安装。请从左侧面板的**库**部分安装这些库。

要在函数中使用已导入的语言模型，请先导入必要的实用工具：

```typescript tab="TypeScript v2"
import { PlatformClient } from "@osdk/client";
import OpenAI from "openai";
import { Aliases } from "@osdk/functions";
import { getFoundryToken, getOpenAiBaseUrl, createFetch } from "@osdk/language-models";
```

```python tab="Python"
from openai import OpenAI
from functions.api import function
from functions.aliases import model
from foundry_sdk.v2.language_models import (
    get_openai_base_url,
    get_foundry_token,
    get_http_client,
)
```

使用你配置的模型别名并结合已导入的实用工具，直接调用该模型。这种方式比 TypeScript v1 工作流更简单，也减少了硬编码资源标识符的需要。

```typescript tab="TypeScript v2"
export default async function callOpenAi(client: PlatformClient, prompt: string): Promise<string> {
    const oaiClient = new OpenAI({
        apiKey: await getFoundryToken(client),
        baseURL: getOpenAiBaseUrl(client),
        fetch: createFetch(client),
    });

    const completion = await oaiClient.chat.completions.create({
        model: Aliases.model("{MY_ALIAS}").rid,
        messages: [
            { role: 'user', content: prompt },
        ],
        max_completion_tokens: 200,
    });

    return completion.choices[0]?.message.content ?? "";
}
```

```python tab="Python"
@function
def get_chat_completion(prompt: str) -> str:
    client = OpenAI(
        api_key=get_foundry_token(preview=True),
        base_url=get_openai_base_url(preview=True),
        http_client=get_http_client(preview=True),
    )

    completion = client.chat.completions.create(
        model=model("{MY_ALIAS}").rid,
        messages=[
            {
                "role": "user",
                "content": prompt,
            },
        ],
    )

    return str(completion.choices[0].message.content)
```
