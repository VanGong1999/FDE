<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/webhooks/
  原文标题: Documentation | Side effects > Webhooks
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# Webhook

数据连接中的 [Webhook](/docs/foundry/data-connection/webhooks-overview/) 是一种概念，用于向外部系统发送请求，例如 Salesforce、SAP 或任何已配置的 HTTP 服务器，通常是为了修改该外部系统中的数据。

通过设置 Webhook，然后将其配置为在操作中使用，您可以在最终用户于 Foundry 中执行操作时向外部系统发送数据。这样一来，Foundry 中的工作流便可以直接连接源系统，并将数据和决策回写到这些系统。

本节详细介绍在操作中配置 Webhook 时可用的各种选项。有关分步教程，请参阅[如何在操作中添加 Webhook](/docs/foundry/action-types/set-up-webhook/)的文档。

## Webhook：回写与副作用

Webhook 可通过两种方式配置为在操作中使用：作为**回写**或作为**副作用**。


为方便起见，下表对比了回写 Webhook 与副作用 Webhook 的行为。

| 类型 | 应用时机 | 是否向最终用户显示失败信息？ | 执行时机 |
|--- | --- | --- | --- |
| **回写** | 对象更改之前 | 是 | 在用户看到成功或失败结果之前 |
| **副作用** | 对象更改之后 | 否 | 可能在用户看到成功消息之后 |

以下各节将更详细地介绍回写 Webhook 和副作用 Webhook。

### 回写 Webhook

配置为**回写**时，Webhook 会在评估任何其他规则*之前*执行；如果 Webhook 执行失败，则不会进行任何其他更改。如果您希望确保外部系统处理成功之前不会对 Foundry 应用更改，应将该 Webhook 设置为回写。

这种行为可以在 Foundry 与外部系统之间实现一定程度的事务性。使用回写 Webhook 可保证：如果向外部系统发出的请求失败，就不会对 Palantir 本体（Ontology）应用任何更改。不过，外部请求仍有可能成功，而本体更改却失败。

由于回写 Webhook 失败时操作将停止应用，因此只能将一个 Webhook 配置为回写。如果在应用操作时此 Webhook 失败，系统会向最终用户显示一条说明该失败情况的错误。

当 Webhook 配置为回写时，其输出参数可在后续规则中使用。更多详细信息，请参阅下方的[输出参数](#output-parameters)部分。

### 副作用 Webhook

配置为**副作用**时，Webhook 会在评估其他规则*之后*执行。这意味着，对 Foundry 对象的修改会先于副作用生效。您可以在单个操作中配置多个副作用 Webhook，它们的执行顺序没有特定保证。在包含副作用 Webhook 的操作中，Foundry 对象修改完成后，最终用户就会看到成功消息；副作用的执行可能发生在显示成功消息之后。

如果需要从单个操作多次调用 Webhook，可以通过副作用 Webhook 并将有效负载列表作为输入来实现。触发 Webhook 的次数将与所提供列表中的有效负载数量相同，且处理顺序无法保证。下文[输入参数](#input-parameters)部分提供了一个示例。

当您希望尽力发送通知或回写到多个外部系统时，应使用副作用 Webhook。

## 输入参数

若要在操作中配置 Webhook，必须填写其所有必填输入参数。有关 Webhook 输入参数的通用参考信息，请参阅[数据连接文档](/docs/foundry/data-connection/webhooks-reference/#input-parameters)]。

配置 Webhook 输入参数有两种方式：映射到**操作参数**，或使用函数。

映射到**操作参数**时，每个必填的 Webhook 输入都必须设置为以下三者之一：同类型的操作参数、静态值，或某个对象参数的属性。


使用[函数](/docs/foundry/functions/overview/)时，必须选择一个函数，该函数返回自定义类型；此类型需包含所有必填的 Webhook 输入参数，且与 Webhook 类型严格匹配，否则您会收到 `OntologyMetadata:ActionWebhookInputsDoNotHaveExpectedType` 错误。如果希望使用逻辑填充输入，使用函数会非常有用，尤其是在该逻辑基于本体对象时。例如，可以检索链接对象，并从这些对象中提取属性值，以预先填充 Webhook 输入。

例如，假设您有一个 Webhook，它接受三个输入参数，ID 分别为 `name`、`industry` 和 `country`：


您可以编写一个函数，返回结构相同的自定义接口：

```typescript
export interface MyWebhookInput {
    name: string;
    industry: string;
    country: string;
}
```

随后，在操作中配置 Webhook 输入时，可以选择此函数，并将操作参数映射到该函数所需的参数：


下面是一个完整的代码示例，演示如何编写函数从本体对象加载数据，并使用这些数据填充 Webhook 输入。

```typescript
import { Function, UserFacingError } from "@foundry/functions-api";
import { Company } from "@foundry/ontology-api";

export interface MyWebhookInput {
    name: string;
    industry: string;
    country: string;
}

export class MyWebhookFunctions {
    @Function()
    public returnWebhookInput(company: Company): MyWebhookInput {
        if (!company.name || !company.industry || !company.country) {
            throw new UserFacingError("Some required fields are not set.");
        }
        return {
            name: company.name,
            industry: company.industry,
            country: company.country,
        }
    }
}
```

通过让函数返回一组有效载荷，可以多次调用副作用 Webhook。下面是一个函数示例，它以两家公司作为输入，并返回一个列表，其中包含两个与 Webhook 预期输入参数相匹配的有效载荷。如果在操作中使用此函数来返回副作用 Webhook 的输入，则会触发两次独立的 Webhook 执行。

```typescript
import { Function } from "@foundry/functions-api";
import { Company } from "@foundry/ontology-api";

export interface MyWebhookInput {
    arg1: string;
    arg2: string;
}

export class MyFunctions {
    @Function()
    public createWebhookRequest(company1: Company, company2: Company): MyWebhookInput[] {
        return [
        {
           arg1: company1.someProperty,
           arg2: company1.someOtherProperty,
        },
        {
           arg1: company2.someProperty,
           arg2: company2.someOtherProperty,
        }
        ];
    }
}
```

## 输出参数

将 Webhook 配置为[回写 Webhook](#writeback-webhooks)后，你可以在后续规则中使用其输出参数。当外部系统返回数据，而你需要立即将其写入 Foundry 对象或用于后续的[通知](/docs/foundry/action-types/notifications/)或[副作用 Webhook](#side-effect-webhooks)时，这一点尤其有用。

有关 Webhook 输出参数的一般参考资料，请参阅[数据连接文档](/docs/foundry/data-connection/webhooks-reference/#output-parameters)。

若要在后续逻辑规则中使用输出参数，请先在填写逻辑规则的值时选择 **回写响应**，然后选择要使用的具体输出：


## OAuth 2.0 身份验证

如果在 REST API 源上配置 Webhook，并使用 [出站应用](/docs/foundry/administration/configure-outbound-applications/) 进行身份验证，则 Foundry 会代表用户管理 OAuth 2.0 授权流程。开发者无需处理令牌获取或刷新。Foundry 会在每次调用 Webhook 时传递正确的访问令牌。

有关 Foundry 各工作流中对 OAuth 2.0 出站应用的全面支持概览，请参阅 [OAuth 2.0 出站应用](/docs/foundry/administration/configure-outbound-applications/)文档。
