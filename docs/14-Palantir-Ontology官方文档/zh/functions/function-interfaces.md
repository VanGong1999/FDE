<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/function-interfaces/
  原文标题: Documentation | Models > Function interfaces
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 函数接口

**函数接口**允许函数作者将自定义逻辑与 Foundry 原生功能集成，并为调用方应用程序与函数之间的契约提供了一种有力的定义方式。

函数接口定义应用程序或用户应如何与函数交互，包括函数的输入、输出和错误。换言之，函数接口描述函数的签名，但函数接口本身并不是函数。函数接口旨在供函数实现。

某些 Foundry 应用会使用函数接口，在执行实现了相应接口的函数时，根据已知的输入、输出和错误提供专门行为。用户可以为特定函数接口提供自己的实现，而 Foundry 仍可继续提供这种专门行为。Foundry 中依赖某些函数接口的应用可以发现实现了该接口的所有函数。

例如，AIP 逻辑依赖函数接口，使用户能够将自己的 LLM 引入逻辑函数。具体而言，AIP 逻辑中的 [Use LLM](/docs/foundry/logic/blocks/#use-llm) 块允许用户选择 Palantir 提供的 LLM 或 *已注册* LLM。已注册模型是由用户编写且实现了 Foundry 所提供函数接口的函数；例如聊天补全函数接口。这样，AIP 逻辑便能发现那些明确声明为聊天补全实现、签名具有通用 LLM 典型特征，并且能够返回 AIP 逻辑可妥善处理的错误的函数。未来，用户提供的聊天补全实现还可用于平台的其他部分，例如 Pipeline Builder 和 Model Catalog。

[了解如何通过已注册模型功能注册 LLM。](/docs/foundry/aip/bring-your-own-model/) 有关使用函数接口的旧版方法，请参阅 [使用函数接口注册 LLM \[旧版\]](/docs/foundry/aip/chat-completion-function-interface-quickstart/)。

## Palantir 提供的函数接口

以下列表列出了 Palantir 目前提供的函数接口：

* [`ChatCompletion`](#chatcompletion)

### `ChatCompletion`

**说明：**

* 根据多轮次、多用户文本对话历史生成与上下文相关文本响应的函数。
* 非常适合对话式使用场景。

**Foundry 集成：**

* AIP 逻辑中的 *Use LLM* 面板。
* 对 Pipeline Builder 的支持即将推出。

**文档：**

* [**使用函数接口注册 LLM \[旧版\]**](/docs/foundry/aip/chat-completion-function-interface-quickstart/)

## 类型自定义

为了提供更多灵活性，实现函数接口时，您不必局限于已提供的类型。在某些情况下，您可能需要创建自己的 [自定义类型](/docs/foundry/functions/types-reference/#structcustom-type)。只要函数与函数接口上定义的函数[兼容 ↗](https://www.typescriptlang.org/docs/handbook/type-compatibility.html#comparing-two-functions)，该函数便会被编译器接受并成功发布。  如果函数接口定义的输入类型中所有字段均为可选字段，则在自定义该类型时，至少必须有一个双方共有的可选字段。

```typescript
...
interface CustomParams extends GenericCompletionParams {
   modelSpecificParam?: string
}
...

// valid implementation
@ChatCompletion()
public async myRegisteredModel(
    messages: FunctionsGenericChatCompletionRequestMessages,
    params: CustomParams
): Promise<FunctionsGenericChatCompletionResponse> {
  ...
}
```

## 故障排除

函数接口的设计具有灵活性，可支持多种实现方式。不过，在实现函数接口时，你可能会遇到错误。以下是针对 TypeScript 函数的一些提示，帮助你在自定义实现时避免这些错误。

### 错误：`Function input name does not match the required input name of the function interface at the specific input position`

每个参数的输入名称必须与函数接口在各个具体输入位置上定义的输入名称一致。如 lint 检查所提示，请确保每个输入名称都与函数接口在该位置上声明的输入名称完全相同。


### 错误：`Function is missing input parameter of the function interface`

如果实现函数未包含函数接口上定义的所有必需输入，就会出现此错误。要解决该错误，请确保函数接口上声明的每个输入都包含在实现函数中。


### 错误：`Type {type1} is not assignable to type {type2}`

编译器可能会拒绝实现函数，认定其与接口上定义的函数不兼容。如果出现这种情况，请确保你的实现函数[兼容 ↗](https://www.typescriptlang.org/docs/handbook/type-compatibility.html#comparing-two-functions)函数接口上定义的函数，方法是检查每个类型的结构，并将其与函数接口上定义的类型进行比较。
