<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/source-aliases/
  原文标题: Documentation | Aliases > Source aliases
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 源别名

源别名是指向[数据连接源](/docs/foundry/data-connection/set-up-source/)的具名、可移植引用。通过使用别名键而非特定源标识符来引用源，可以将函数逻辑与任何单一源解耦，从而确保函数可在不同环境之间移植。

## 导入源

如果您使用 Code Workspaces 在 VS Code 中进行开发，请改为按照[在 VS Code 中导入源](/docs/foundry/functions/navigating-vscode/#import-a-source)的步骤操作。

导入源：

1. 打开 TypeScript v2 或 Python 代码仓库，并导航到 **资源导入** 面板。
2. 选择 **本体 SDK** 标签页。
3. 选择 **添加 > 源**。 <br><br>
    <br><br>
4. 搜索并选择要导入的源，然后选择 **确认选择**。

## 添加源别名

导入源后，可以为其添加别名：

1. 在 **资源导入** 面板的 **源** 下找到该源。
2. 选择源名称下方的 **添加别名**。 <br><br>
    <br><br>

:::callout{theme="warning"}
别名键在仓库内必须唯一。
:::

## 编辑源别名

要编辑现有源别名，请导航到 **资源导入** 面板中的 **源** 部分。选择别名旁的铅笔图标以进行内联编辑。


## 在代码中使用源别名

要在函数中使用源别名，请在声明和检索源的所有位置使用其键来引用该别名。将别名键传递给 `sources` 配置以及 `getSource`（TypeScript v2）或 `get_source`（Python）：

```typescript tab="TypeScript v2"
import { getSource, getHttpsConnection, getFetch } from "@palantir/functions-sources";

export const config = {
    sources: ["demoSource"]
}

async function myExternalFunction(): Promise<string> {
    const source = await getSource("demoSource");
    const { url } = getHttpsConnection(source);
    const fetch = await getFetch(source);

    const response = await fetch(url);

    return response.text();
}
```

```python tab="Python"
from functions.api import function
from functions.sources import get_source


@function(sources=["demoSource"])
def my_external_function() -> str:
    source = get_source("demoSource")
    url = source.get_https_connection().url
    client = source.get_https_connection().get_client()
    response = client.get(url)
    return response.text
```

如果需要获取别名所解析到的源的资源标识符（RID），请在 TypeScript v2 中使用 `Aliases.source` 工具，或在 Python 中使用 `source` 工具。从 `.rid` 属性读取解析后的 RID：

```typescript tab="TypeScript v2"
import { Aliases } from "@osdk/functions";

const sourceRid = Aliases.source("demoSource").rid;
```

```python tab="Python"
from functions.aliases import source

source_rid = source("demoSource").rid
```

有关在函数中使用源的更多信息，包括如何访问凭据和使用预配置的客户端，请参阅[从函数发起 API 调用](/docs/foundry/functions/api-calls/)。

## 将源别名与 Marketplace 配合使用

将使用源别名的函数添加到 [Marketplace 产品](/docs/foundry/functions/marketplace-functions/)时，每个带别名的源都会显示为 **数据连接源** 下的可配置输入项。安装人员可以在安装过程中将每个输入源映射到其环境中可用的源，而无需修改函数源代码。


### 设置描述

为帮助安装人员了解应提供哪个源，您可以为源输入添加描述。在 **输入** 下选择相应源以打开 **详细信息** 面板，然后在 **常规** 选项卡中输入描述。


### 安装体验

安装过程中，安装人员可以查看源描述，并选择适合其环境的源。Marketplace 会自动将选定的源重新映射到已定义的别名，因此函数代码无需更改。
