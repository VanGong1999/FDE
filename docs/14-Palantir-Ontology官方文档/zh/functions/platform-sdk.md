<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/platform-sdk/
  原文标题: Documentation | Language-agnostic features > Use platform APIs with the Foundry platform SDK
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 使用 Foundry 平台 SDK 调用平台 API

Foundry API 提供多种功能，你可以通过函数利用 [Foundry 平台 SDK](/docs/foundry/api/v2/general/overview/sdks/#foundry-platform-software-development-kits) 库] 来使用这些功能。你可以使用平台 SDK 构建用于管理或治理工作流的函数、与调度和构建进行交互、访问媒体集等。

:::callout{theme="warning"}
TypeScript v1 函数不支持一等身份验证。对于这些工作流，我们建议使用 Python 函数和 TypeScript v2 函数。
:::

## 安装 SDK

要安装 Foundry 平台 SDK，请转到代码存储库中的 **库**侧边面板，然后搜索 SDK 名称：Python 使用 `foundry-platform-sdk`，TypeScript 使用 `@osdk/foundry`。



### Python 版本兼容性

Python `foundry-platform-sdk` 需要 Python 3.9 或更高版本。从 `foundry-platform-sdk` 版本 1.93.0 开始支持 Python 3.14。较早的 SDK 版本在 Python 3.14 下可能返回 `typing` 模块错误。要解决这些错误，请升级至版本 1.93.0 或更高版本。或者，使用 Python 3.11、3.12 或 3.13。

## 初始化客户端

你的函数必须通过身份验证才能与 Foundry API 交互。此过程包括实例化一个已通过身份验证的“客户端”，你可以通过该客户端经由 SDK 向 Foundry API 发出请求。在 TypeScript v2 存储库中，这需要 `@osdk/client` 库，该库应已预装。你可以通过查找绿色图钉来验证这一点：


## 使用平台 API

函数通过身份验证后，即可开始使用 Foundry API。以下示例展示了如何使用 Python 和 TypeScript 调用语言模型或查询媒体集：

```typescript tab="TypeScript v2"
import {
    Client, // Use Client if your function interacts with the Ontology
    PlatformClient // Use PlatformClient if your function does not interact with the Ontology
} from "@osdk/client";
import { Functions } from "@osdk/foundry";

export default async function useLlm(
    client: PlatformClient, // This parameter gets populated by Foundry at runtime
    prompt: string
): Promise<string> {

    const promptMessage = [
        {
            role: "USER",
            content: prompt
        }
    ];
    const result = await Functions.Queries.execute(
        client,
        "com.foundry.languagemodelservice.models.gpt41.CreateChatCompletion",
        {
            parameters: {
                messages: promptMessage
            }
        },
        {
            preview: true, // Required only for unstable endpoints, see API reference
        }
    );
    return result.value["completion"] as string;
}
```

```python tab="Python"
from foundry_sdk import FoundryClient

@function
def media_item_to_base64(media_item_rid: str, media_set_rid: str) -> str:
    foundry_client = FoundryClient()

    result = foundry_client.media_sets.MediaSet.read(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        preview=True  # Required only for unstable endpoints, see API reference
    )

    # Convert the binary stream to a base64 encoded string
    base64_encoded = base64.b64encode(result).decode('utf-8')

    return base64_encoded
```

### 客户端权限

对于未使用作用域模式的函数，TypeScript v2 客户端和 Python 客户端具有以下权限范围：

* `api:admin-read`
* `api:functions-read`
* `api:ontologies-read`
* `api:orchestration-read`
* `api:usage:mediasets-read`
* `api:usage:ontologies-write`

每个平台 API 端点都需要特定范围才能调用。有关这些范围的文档，请参阅 [API 参考](/docs/foundry/api/v2)。

:::callout{theme="warning"}
默认函数令牌不支持直接读取数据集。要从无服务器函数读取数据集，请启用[限定范围模式](/docs/foundry/functions/scoped-mode/)]并声明所需的数据集和授权。限定范围模式不支持[已部署函数](/docs/foundry/functions/functions-deployed/)]。在 Code Workspaces 实时预览中成功的代码，在发布后仍可能失败，因为已发布函数运行时所具有的权限不同。
:::

对于限定范围函数，所声明的范围决定了可访问的资源和支持的操作。调用方仍必须具备所需权限。有关设置、示例和故障排除，请参阅[限定范围模式](/docs/foundry/functions/scoped-mode/)
