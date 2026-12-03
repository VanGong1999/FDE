<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/foo-getting-started/
  原文标题: Documentation | Functions on objects > Getting started
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 对象函数入门

函数的核心能力之一，是可以轻松访问已集成到 Palantir 本体（Ontology）中的数据。本体为您的组织提供数据语义建模能力，从而便于访问结构化数据，并在不同用例中复用逻辑。

### 前置条件

本教程假设您已经创建并设置了一个 TypeScript 存储库。如果尚未完成，请先完成[快速入门](/docs/foundry/functions/getting-started/)教程。

### 导入本体类型

您要在函数中使用的任何对象类型、接口或链接类型，都必须导入到包含该存储库的项目中。在 **Resource Imports** 侧边栏中，可以查看已导入项目的对象类型。


如需导入其他对象类型，请在 **Resource Imports** 侧边栏中选择 **Add** 按钮。如果尚未选择本体，系统会提示您选择一个本体。如果已经导入至少一种本体类型，系统将自动解析所选本体。

选择本体后，将出现搜索模态框。您的本体所含内容取决于组织中可用的对象类型。首先选择几个对象类型，以及用于连接这些类型的链接类型。本示例导入 Airport 和 Flight 对象，以及二者之间的链接类型。


您还可以在 **Add** 按钮下选择 **Interfaces**，导入本体接口。


选择 **Confirm selection**，将本体类型导入项目。Code Assist 将自动重启并重新生成代码绑定，以反映您新导入的对象类型和链接类型。

现在，在 TypeScript v1 存储库中，可以从 `@foundry/ontology-api` 包导入本体类型。如果使用的是私有本体，包名则改为 `@foundry/ontology-api/<ontology-api-name>`。

在 TypeScript v2 存储库中，导入本体类型后，系统会提示您[生成并安装本体 SDK](/docs/foundry/functions/typescript-v2-migration/#generate-the-ontology-sdk)。编写函数前，请先完成此步骤；只有安装本体 SDK 后，导入的类型才会在代码中可用，届时可从 `@ontology/sdk` 包导入这些类型。

:::callout{theme="neutral" title="私有本体"}
如果使用的是私有本体，请在以下所有 TypeScript v1 示例中将 `@foundry/ontology-api` 替换为 `@foundry/ontology-api/your-private-ontology-api-name-here`。
:::

`@foundry/ontology-api` 包适用于 TypeScript v1 函数。在 TypeScript v2 存储库中，必须先生成并安装本体 SDK，然后才能从 `@ontology/sdk` 导入本体类型。有关这些步骤，请参阅[生成本体 SDK](/docs/foundry/functions/typescript-v2-migration/#generate-the-ontology-sdk)。

### 添加基于对象的函数

接下来，使用刚刚导入的一种对象类型编写函数。您的代码将取决于可供您使用的对象类型、属性和链接类型。切换回 **Code** 标签页，尝试导入刚添加的对象类型之一：

```typescript tab="TypeScript v1"
import { Airport } from "@foundry/ontology-api";
```

```typescript tab="TypeScript v2"
import { Airport } from "@ontology/sdk";
```

然后，编写一个以该对象为输入的函数。在 TypeScript v2 中，对象类型实例会封装在 `@osdk/client` 包提供的 `Osdk.Instance` 类型中；每个函数都是 `src/functions` 中一个以该函数命名的文件的默认导出。

```typescript tab="TypeScript v1"
@Function()
public myObjectFunction(airport: Airport) {
    airport.
}
```

```typescript tab="TypeScript v2"
export default function myObjectFunction(airport: Osdk.Instance<Airport>) {
    airport.
}
```

Code Assist 启动后，只需输入 `airport.`，即可查看可供您使用的属性和链接类型的自动补全建议：


在此示例中，我们使用[模板字符串 ↗](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals#syntax)将 Airport 上的 `city` 和 `country` 字段组合为易读的位置信息：

```typescript tab="TypeScript v1"
import { Function } from "@foundry/functions-api";
import { Airport } from "@foundry/ontology-api";

export class MyFunctions {

    @Function()
    public airportLocation(airport: Airport): string {
        return `${airport.city}, ${airport.country}`;
    }
}
```

```typescript tab="TypeScript v2"
// src/functions/airportLocation.ts

import { Airport } from "@ontology/sdk";
import { Osdk } from "@osdk/client";

export default function airportLocation(airport: Osdk.Instance<Airport>): string {
    return `${airport.city}, ${airport.country}`;
}
```

基于您自己的 Palantir 本体（Ontology）试用这些 API，并编写一个返回取决于对象类型的值的函数。

### 在实时预览中测试

打开**函数助手**，切换到**实时预览**，并选择您之前编写的函数。若要在实时预览中运行基于对象的函数，您必须导入该对象类型对应的底层数据源。请选择**运行**选项旁的警告图标：


然后，使用对话框导入对象类型对应的底层数据源：


导入数据源后，选择一个对象并选择**运行**，即可查看结果：


:::callout{theme="warning" title="实时预览权限"}
实时预览中对象类型的权限由 [TypeScript 代码仓库对各对象类型底层数据源所拥有的权限](/docs/foundry/functions/permissions/#object-loading-permissions)决定。测试[创建通知的函数](/docs/foundry/functions/configure-notifications/#configure-notifications)时，不会强制执行收件人的权限。因此，创建通知的函数在实时预览中可能运行成功，但在 Foundry 的其他位置由操作调用时可能失败。 <br><br>
详细了解[为操作配置通知](/docs/foundry/action-types/notifications/)。
:::

### 发布新函数

提交代码，并使用**分支**标签发布新的标签，即可发布新函数。函数发布后，您可以使用**函数助手**对其进行测试。


函数发布后，您就可以在平台各处的其他应用中开始使用它。

### 后续步骤

本教程仅初步介绍了您可以使用对象函数完成的工作。要了解更多信息，请参阅以下资源：

* 查看[对象 API 文档（TSv1）](/docs/foundry/functions/api-objects-links/)，了解您可以使用对象完成哪些操作
* 阅读[对象集文档（TSv1）](/docs/foundry/functions/api-object-sets/)，了解如何搜索对象以及按需聚合
* 对于 TypeScript v2 和 Python，请查阅[按语言划分的对象 API](/docs/foundry/functions/functions-on-objects/#object-apis-by-language)，找到适用于您所用语言的参考资料
* 了解在平台中[使用函数](/docs/foundry/functions/use-functions/)的多种方式
