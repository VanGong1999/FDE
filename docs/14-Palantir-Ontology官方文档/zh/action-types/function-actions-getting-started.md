<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/function-actions-getting-started/
  原文标题: Documentation | Function-backed actions > Getting started
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 入门指南

本教程介绍如何创建由 [Palantir 本体（Ontology）编辑函数](/docs/foundry/functions/edits-overview/)支持的操作类型。

## 前置条件

在本教程中，我们将使用与[操作入门教程](/docs/foundry/action-types/getting-started/)中相同的 `Demo Ticket` 对象类型和示例对象。

首先，编写一个为操作执行所需编辑的本体编辑函数。这需要：

* 使用对象上的函数 TypeScript 模板设置代码仓库；
* 将相关对象类型导入代码仓库；以及
* 发布本体编辑函数，供操作读取。

有关这些步骤的信息，请参阅函数文档：

* **[入门指南](/docs/foundry/functions/getting-started/)]：**按照本教程创建基础函数代码仓库并发布函数。
* **[对象上的函数](/docs/foundry/functions/functions-on-objects/)]：**按照本教程创建使用对象数据的函数。
* **[本体编辑](/docs/foundry/functions/api-ontology-edits/)]：**使用此参考文档创建本体编辑函数。

编写并发布本体编辑函数后，以下步骤会将该函数与操作连接起来，以便使用该函数编辑对象。在本教程中，我们已在代码仓库中编写并发布以下本体编辑函数：


为便于起见，相关代码可在此处获取：

```typescript
@OntologyEditFunction()
public addPriorityToTitle(ticket: DemoTicket): void {
    let newTitle: string = "[" + ticket.ticketPriority + "]" + ticket.ticketTitle;
    ticket.ticketTitle = newTitle;
}
```

:::callout{theme="warning"}
用于操作类型的函数必须使用 `@OntologyEditFunction()` 标注，而不能使用 `@Function()`。有关更多详细信息，请参阅[对象上的函数](/docs/foundry/functions/api-ontology-edits/#declaring-an-edit-function)]文档。
:::

## 创建由函数支持的操作

在 **规则** 部分，添加一条类型为 **函数** 的规则。搜索你在[前置条件](#prerequisites)]中发布的函数，并选择最新版本。如下所示，将输入配置为与操作参数匹配。函数规则不能与[其他本体规则](/docs/foundry/action-types/rules/#ontology-rules)]结合使用。


选择函数时，该函数的所有输入都会自动创建为参数，并添加到 **参数** 选项卡。在这些截图所示的示例中，已创建一个类型为 **对象引用** 的 `Demo Ticket` 参数。如有需要，现在还可以进一步自定义该参数。



保存该操作，并按照[与其他应用程序集成的指南。](/docs/foundry/action-types/use-actions/)]中的说明，在整个平台中对其进行配置。

## 更改函数版本

默认情况下，如果函数逻辑发生变化，操作不会自动更新以与之匹配。相反，你必须返回操作的 **规则** 部分，升级操作所引用的函数版本。例如，如果发布了函数的 0.1.2 版本，就需要在此处进行更新：


### 自动升级

你可以选择为操作所引用的函数启用自动升级。启用后，操作将依赖函数的一个[版本范围](/docs/foundry/functions/version-range-dependencies-for-functions/)，并在运行时[解析版本](/docs/foundry/functions/version-range-dependencies-for-functions/#version-range-resolution)]。

要为操作启用自动升级，请前往操作的 **规则** 部分并选择 **函数** 参数。在 **函数** 下拉列表中，选择希望运行的函数的最低版本，并启用 **自动升级** 选项。这将对应于一个版本范围依赖关系，其中包含所选最低版本以及所有向后兼容的版本，例如通过次版本或补丁版本升级获得的版本。


:::callout{theme="neutral"}
当函数版本采用 `0.y.z` 形式时，自动升级功能不可用。这类版本专用于初始开发阶段；在此阶段，函数 API 和行为可能频繁变化，因此不应被视为稳定版本。请参阅[选择发布版本](/docs/foundry/functions/functions-versioning/#choosing-a-release-version)]的相关文档。
:::

#### 安全

如果为函数支持的操作启用了自动升级，没有[该操作的编辑权限](/docs/foundry/object-permissioning/ontology-permissions-legacy/#permissions-for-editing-link-types)]的用户可以通过修改支撑函数来改变操作的行为。这是因为函数的编辑权限并未与操作权限关联。

#### 破坏性变更

函数发布版本质量不佳并包含[破坏性变更](/docs/foundry/functions/version-range-dependencies-for-functions/#risks)]时，自动升级可能导致操作执行失败。

#### 溯源

操作的来源范围根据所选的最低函数版本确定。如果该函数的新版本返回此来源范围之外的编辑（例如，额外的对象类型），操作执行将失败。目前，来源范围仅包含该操作在运行时可能编辑的对象类型。
