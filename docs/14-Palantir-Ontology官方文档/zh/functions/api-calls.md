<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/api-calls/
  原文标题: Documentation | Language-agnostic features > Make API calls from functions
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 从函数发起 API 调用

可以从 TypeScript v1、TypeScript v2 和 Python 函数发起对外部源的 API 调用，但需要进行额外配置。以下将详细介绍这项配置以及外部源的使用方式。

:::callout{theme="success" title="源别名"}
对于 TypeScript v2 和 Python 函数，我们建议通过[源别名](/docs/foundry/functions/source-aliases/)引用源。源别名是一种可移植的命名引用，可在代码中用作源标识符，以代替特定的源。当函数通过 [Marketplace 产品](/docs/foundry/functions/marketplace-functions/)分发时，可以按环境将别名重新映射到不同的源，从而保持函数代码的可移植性。TypeScript v1 函数使用生成的源符号，不支持别名。
:::

## 配置对外部 API 的访问

默认情况下，函数无权调用外部 API。要允许函数调用外部系统，您必须在[数据连接](/docs/foundry/data-connection/overview/)中[配置源](/docs/foundry/data-connection/set-up-source/)，使 Foundry 能够连接到外部系统。

为了让函数能够安全地连接到源所对应的外部系统，必须对源进行配置，以[启用导出](/docs/foundry/data-connection/export-overview/#enable-exports-for-source)并允许[将源导入 Code Repositories](/docs/foundry/data-connection/external-transforms/#prerequisite-import-a-source-into-code)。在数据连接中导航至该源并打开 **连接设置** 部分，即可配置这两项。

对于 TypeScript v1 函数，源的 API 名称（通过 **连接设置** 下的 **代码导入配置** 选项卡配置）就是您在代码中引用的标识符。

:::callout{theme="warning"}
请确保在源中完整配置证书链。 <br><br>
Webhook 运行环境与函数运行环境并不相同。 <br><br>
有时，Webhook 可以正常工作，而函数发起的 API 调用却可能遇到 `UNABLE_TO_GET_ISSUER_CERT` 错误。 <br><br>
请参阅有关[源终端中的 `openssl` 命令](/docs/foundry/data-connection/troubleshooting/#openssl)的文档，以验证证书。
:::

## 在函数中使用外部源

要通过函数发起 API 调用，您必须先使用[资源导入侧边栏](/docs/foundry/functions/resource-imports-sidebar/)将源导入函数存储库。对于 TypeScript v2 和 Python 函数，我们随后建议[创建源别名](/docs/foundry/functions/source-aliases/)，并使用其别名键作为源标识符。TypeScript v1 函数则直接引用已导入的源。然后，您必须声明函数会使用该源，如下方示例所示。

相关示例如下：

```typescript tab="TypeScript v1"
import { ExternalSystems } from "@foundry/functions-api";
import { MySource } from "@foundry/external-systems/sources";

export class MyExternalFunctions {
    @ExternalSystems({ sources: [MySource] })
    @Function()
    public async myExternalFunction(): Promise<string> {
        const { url } = MySource.getHttpsConnection();
        const response = await MySource.fetch(url);

        return response.text();
    }
}
```

```typescript tab="TypeScript v2"
import { getSource, getHttpsConnection, getFetch } from "@palantir/functions-sources";

export const config = {
    sources: ["mySourceAlias"]
}

async function MyExternalFunction(): Promise<string> {
    const source = await getSource("mySourceAlias");
    const { url } = getHttpsConnection(source);
    const fetch = await getFetch(source);

    const response = await fetch(url);

    return response.text();
}
```

```python tab="Python"
from functions.api import function
from functions.sources import get_source


@function(sources=["mySourceAlias"])
def my_external_function() -> str:
    source = get_source("mySourceAlias")
    url = source.get_https_connection().url
    client = source.get_https_connection().get_client()
    response = client.get(url)
    return response.text
```

您可以在实时预览中测试函数，并在发布后使用它发起外部调用。

:::callout{theme="warning"}
**在无服务器执行或实时预览环境中，除非覆盖 fetch 函数或 HTTP agent，否则尚不支持第三方客户端。** 为确保 API 调用在所有环境中正常运行，您必须使用相应库的方法并采用正确的配置来发出请求。不保证直接向外部源或 Foundry 内部 URL 发出的 API 调用在所有环境中都能正常工作。
:::

## 访问源属性和凭据

您可以访问每种函数类型对应的库所提供的源属性。

下面的示例展示了如何获取上面示例中源的基础 URL。

```typescript tab="TypeScript v1"
const { url } = MySource.getHttpsConnection();
```

```typescript tab="TypeScript v2"
const { url } = getHttpsConnection(source);
```

```python tab="Python"
url = get_source("mySourceAlias").get_https_connection().url
```

您还可以使用以下语法访问存储在源上的其他机密或凭据：

```typescript tab="TypeScript v1"
const secret = MySource.getSecret("MySecret");
```

```typescript tab="TypeScript v2"
const secret = source.secrets["MySecret"];
```

```python tab="Python"
secret = get_source("mySourceAlias").get_secret("MySecret")
```

## 使用预配置的客户端

对于提供 REST API 的源，可以通过源对象获取客户端。该客户端已使用源上指定的服务器证书和客户端证书进行预配置。它还包含额外的代理配置，使函数执行所在的环境能够进行出站访问。为确保函数从所有环境都能向源发起出站访问，您应尽可能始终使用此客户端。

```typescript tab="TypeScript v1"
const fetch = MySource.fetch;
```

```typescript tab="TypeScript v2"
const fetch = await getFetch(source);
```

```python tab="Python"
client = source.get_https_connection().get_client()
```

或者，您可以使用自己的客户端或用于发起外部请求的第三方库，并通过源对象 [获取属性和凭据](#access-source-attributes-and-credentials)。

TypeScript v2 函数提供了一个预配置的 HTTP agent，作为与接受自定义 HTTP agent 的第三方库配合使用的额外集成点。

下面的示例演示了如何获取该 agent 并将其与 [axios ↗](https://github.com/axios/axios) 配合使用。

```typescript tab="TypeScript v2"
import { getHttpAgent, getHttpsConnection } from "@palantir/functions-sources";
import axios from 'axios';

const agent = await getHttpAgent(source);
const { url } = getHttpsConnection(source);

const response = await axios.get(url, {
    httpsAgent: agent,
});

```

:::callout{theme="neutral"}
目前，除非源提供 HTTPS 客户端，否则无法访问非凭据类的源属性。例如，您将无法访问 `hostname` 或 [PostgreSQL 源](/docs/foundry/available-connectors/postgresql/) 上的其他非机密属性。
:::

## 将 OAuth 2.0 与出站应用程序结合使用

如果您的外部 API 需要 OAuth 2.0 授权，您可以在 Control Panel 中配置一个[出站应用](/docs/foundry/administration/configure-outbound-applications/)，并将其用作 REST API 数据源的身份验证方式。函数运行时，数据源会通过会话凭据提供调用用户的 OAuth 访问令牌。随后，您的函数便可使用该令牌代表该用户调用外部 API。

Python 和 TypeScript v2 函数支持此模式。有关代码示例，请参阅下文[使用数据源预配置的客户端](#use-the-sources-pre-configured-client)]。

### 限制

* **TypeScript v1：** TypeScript v1 函数无法直接从数据源获取 OAuth 令牌。若要在 TypeScript v1 函数中使用 OAuth 2.0 API 进行身份验证，请将调用封装在 REST API 数据源上的 [Webhook](/docs/foundry/functions/webhooks/)] 中，并使用出站应用配置该数据源。请考虑[迁移到 TypeScript v2](/docs/foundry/functions/typescript-v2-migration/)]，以便直接访问令牌。
* **部署模式：** 函数以[部署模式](/docs/foundry/functions/functions-deployed/)]运行时，无法刷新 OAuth 令牌。如果调用用户的访问令牌在执行期间过期，函数将无法自动刷新该令牌。要使用基于 OAuth 的出站应用，请以[无服务器模式](/docs/foundry/functions/functions-deployed/#choose-between-deployed-and-serverless-execution-modes)运行函数。
* **在 Workshop 中直接使用函数：** 在 [Workshop（低代码应用构建器）](/docs/foundry/workshop/overview/)] 模块中直接使用的函数（例如[由函数支持的变量](/docs/foundry/workshop/functions-use/#function-backed-variables-in-workshop)，或用于填充组件内容的函数）无法触发 OAuth 2.0 交互式授权提示。如果用户尚未授权出站应用，函数将失败，而不会显示该提示。要从 Workshop 使用基于 OAuth 的函数，请将其封装为[由函数支持的操作](/docs/foundry/action-types/function-actions-overview/)]。或者，请确保在直接在 Workshop 中调用函数之前，让用户通过另一个交互式界面（例如针对同一出站应用的由函数支持的操作）完成授权流程。

### 使用数据源预配置的客户端

最简单的方法是使用数据源提供的 HTTP 客户端。`Authorization` 请求头会自动注入。

```python tab="Python"
from functions.api import function
from functions.sources import get_source

@function(sources=["myOAuthSourceAlias"])
def call_external_api() -> str:
    source = get_source("myOAuthSourceAlias")
    url = source.get_https_connection().url
    client = source.get_https_connection().get_client()

    response = client.get(url + "/api/v1/resource", timeout=10)
    return response.text
```

```typescript tab="TypeScript v2"
import { getSource, getHttpsConnection, getFetch } from "@palantir/functions-sources";

export const config = {
    sources: ["myOAuthSourceAlias"]
};

export default async function callExternalApi(): Promise<string> {
    const source = await getSource("myOAuthSourceAlias");
    const { url } = getHttpsConnection(source);
    const fetch = await getFetch(source);

    const response = await fetch(url + "/api/v1/resource");

    return response.text();
}
```

### 使用原生 HTTP 客户端并手动注入令牌

如果需要使用自己的 HTTP 客户端而不是数据源提供的客户端，请从会话凭据中获取 OAuth 令牌，并手动设置 `Authorization` 请求头。

```python tab="Python"
import requests
from functions.api import function
from functions.sources import get_source
from external_systems.sources import OauthCredentials, Refreshable, SourceCredentials

@function(sources=["myOAuthSourceAlias"])
def call_external_api() -> str:
    source = get_source("myOAuthSourceAlias")
    url = source.get_https_connection().url

    refreshable_credentials: Refreshable[SourceCredentials] = source.get_session_credentials()
    session_credentials: SourceCredentials = refreshable_credentials.get()

    if not isinstance(session_credentials, OauthCredentials):
        raise ValueError("Expected OAuth credentials")

    access_token: str = session_credentials.access_token

    response = requests.get(
        url + "/api/v1/resource",
        headers={"Authorization": f"Bearer {access_token}"},
        timeout=10,
    )
    return response.text
```

```typescript tab="TypeScript v2"
import { getSource, getHttpsConnection } from "@palantir/functions-sources";

export const config = {
    sources: ["myOAuthSourceAlias"]
};

export default async function callExternalApi(): Promise<string> {
    const source = await getSource("myOAuthSourceAlias");
    const credentials = await source.sessionCredentials?.get();

    if (!credentials || credentials.type !== "oauth") {
        throw new Error("Expected OAuth credentials");
    }

    const accessToken: string = credentials.accessToken;
    const { url } = getHttpsConnection(source);

    const response = await fetch(url + "/api/v1/resource", {
        headers: { Authorization: `Bearer ${accessToken}` },
    });

    return response.text();
}
```

### 在操作中使用基于 OAuth 的函数

一种常见做法是调用基于 OAuth 的外部 API，并将结果馈入[本体编辑](/docs/foundry/functions/edits-overview/)。随后，您可以通过[基于函数的操作](/docs/foundry/action-types/function-actions-overview/)公开该函数。当用户从 Workshop 或 AIP Studio 运行该操作时，系统会使用其 OAuth 令牌发起 API 调用，并将产生的对象编辑归属于该用户。

例如，下面的函数使用 OAuth 令牌从第三方身份服务获取调用用户的个人资料，然后根据这些信息创建一个新的本体对象：

```python tab="Python"
from functions.api import function, OntologyEdit
from functions.sources import get_source
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import UserProfile


@function(sources=["myOAuthSourceAlias"], edits=[UserProfile])
def link_user_profile() -> list[OntologyEdit]:
    source = get_source("myOAuthSourceAlias")
    url = source.get_https_connection().url
    client = source.get_https_connection().get_client()

    response = client.get(url + "/v1/me", timeout=10)
    response.raise_for_status()
    profile = response.json()

    ontology_edits = FoundryClient().ontology.edits()
    ontology_edits.objects.UserProfile.create(
        profile["id"],
        display_name=profile["display_name"],
    )
    return ontology_edits.get_edits()
```

```typescript tab="TypeScript v2"
import { getSource, getHttpsConnection, getFetch } from "@palantir/functions-sources";
import { UserProfile } from "@ontology/sdk";
import { Client } from "@osdk/client";
import { createEditBatch, Edits } from "@osdk/functions";

type OntologyEdit = Edits.Object<UserProfile>;

export const config = {
    sources: ["myOAuthSourceAlias"],
    edits: [UserProfile],
};

export default async function linkUserProfile(client: Client): Promise<OntologyEdit[]> {
    const source = await getSource("myOAuthSourceAlias");
    const { url } = getHttpsConnection(source);
    const fetch = await getFetch(source);

    const response = await fetch(url + "/v1/me");
    if (!response.ok) {
        throw new Error(`Failed to fetch profile: ${response.status}`);
    }
    const profile = await response.json();

    const batch = createEditBatch<OntologyEdit>(client);
    batch.create(UserProfile, {
        userProfileId: profile.id,
        displayName: profile.display_name,
    });
    return batch.getEdits();
}
```

## 排查常见错误

对于 OAuth 授权错误（例如 `HTTP 401: Unauthorized`、`Credentials expired and no refresh handler provided` 或 `Resolved source credentials are not present on the Source`），请参阅数据连接故障排除参考中的 [OAuth 和出站应用程序](/docs/foundry/data-connection/troubleshooting/#oauth-and-outbound-applications)]。

### HTTP 407：需要代理身份验证

函数的网络请求必须符合源对象的[出口策略](/docs/foundry/administration/configure-egress/)]。如果目标主机名与任何允许的策略都不匹配，请求可能会返回 `HTTP 407: Proxy Authentication Required`。

如果出口策略看起来正确，请检查请求 URL 的构建方式。`getHttpsConnection()` 中的 URL 末尾没有斜杠，因此，如果追加的路径省略了开头的 `/`，就会与主机名拼接在一起：

```text
"https://example.com" + "api/v1"
→ "https://example.comapi/v1"
```

生成的主机名（`example.comapi`）不在任何出口策略的覆盖范围内，因此请求会被拒绝。请在路径前添加 `/`（例如，`url + "/api/v1"`）。
