<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/permissions/
  原文标题: Documentation | Function management > Permissions
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 权限

在平台中编写和执行函数需要经过多种权限检查。本节概述您需要了解的不同权限类型，以及可能遇到的常见问题。

## 函数编写

必须向函数代码仓库授予适当的权限，以便：

1. 访问本体，从而生成正确的代码绑定。
2. 加载对象，从而对函数执行进行实时预览。

必须显式授予代码仓库权限；这些权限不同于授予您用户账户的权限。因此，您需要采取特定步骤，将对象类型、链接类型和底层数据源导入包含该代码仓库的项目中。

有关这些步骤的教程，请参阅[本节](/docs/foundry/functions/ontology-imports/)。下文，我们将说明具体导入哪些资源，以及为这些资源授予哪些权限。

### 本体实体权限

在代码仓库中，每当检查运行或 Code Assist 启动时，函数插件都会根据仓库的权限加载最新本体，并为每个已加载的对象类型和链接类型生成代码绑定。已加载的对象类型和链接类型集合取决于以下资源类型的导入情况：

* 本体
* 本体分支
* [对象类型](/docs/foundry/object-link-types/object-types-overview/)
* [链接类型](/docs/foundry/object-link-types/link-types-overview/)

在函数代码仓库中，可前往 **设置** > **本体**，导入所需的本体资源。该界面允许您选择要导入项目中的对象类型和链接类型。


如果您的用户账户可以访问多个本体，您还可以选择要使用的本体。目前尚不支持将多个本体导入单个项目。


:::callout{theme="warning" title="本体导入应用于整个项目，而非单个代码仓库"}
尽管上述界面显示在函数代码仓库内，但您导入的任何本体、对象类型和链接类型都会添加在**项目**级别。这意味着，在一个代码仓库中更改导入内容可能会影响同一项目中的其他代码仓库。如果希望两个代码仓库依赖不同的本体实体，应将它们置于不同项目中。
:::

### 对象加载权限

代码仓库中的 **函数助手**允许用户通过两种方式执行函数：执行已发布的函数，或在实时预览中执行代码。在实时预览中执行时，函数代码会在 Code Assist 中编译并执行。Code Assist 是一种旨在帮助代码作者快速迭代的基础设施。

由于 Code Assist 与代码仓库关联，因此它需满足与上述代码生成相同的权限要求。这意味着，在实时预览中运行函数时，您希望使用的每个对象类型所对应的底层数据源都必须导入项目。

在函数助手中，如果项目中已导入某些对象类型，但未导入相应的数据源，实时预览中会显示警告，提示您更新导入内容：


对于大多数对象类型，**导入底层数据源**对话框会提示您导入 Foundry 数据集。对于启用了[行级安全](/docs/foundry/object-permissioning/configuring-rv-access-controls/)的对象类型，系统会提示您导入[受限视图](/docs/foundry/security/restricted-views/)。

## 已发布函数执行

函数发布后，便可供更广泛的用户群体使用，并且可配置为在 [Workshop（低代码应用构建器）](/docs/foundry/workshop/overview/) 和 [操作](/docs/foundry/action-types/function-actions-overview/) 等应用中执行。不过，在执行已发布函数的权限方面，仍有一些需要考虑的事项。

### 函数权限

为了执行函数，用户必须对发布该函数的仓库拥有 **Viewer** 角色。通常情况下，最好将函数仓库与依赖这些函数的终端用户应用放在同一个 Project 中，无论这些应用是使用 Workshop、Slate 还是其他工具创建的。如果用户遇到提示他们无权读取函数的错误 (ReadFunctionsPermissionDenied)，请检查他们是否拥有该仓库的读取权限。[详细了解如何移动和共享资源。](/docs/foundry/compass/move-and-share-resources/)

相比之下，`PERMISSION_DENIED` 错误（代码为 `FunctionRegistry:ReadOntologyFunctionPermissionDenied`）通常意味着该函数未在 [Developer Console](/docs/foundry/developer-console/overview/) 中注册或不可用，而不表示存在文件夹级别的权限问题。请在 Developer Console 中添加并注册该函数，因为仅授予文件夹和仓库权限并不能使函数可执行。

要更全面地查看访问权限，请使用侧边栏中的 **检查访问权限** 面板，查看某人对 Workshop 或 Slate 应用的访问权限，包括其对依赖函数的访问权限。有关更多信息，请参阅[检查权限](/docs/foundry/security/checking-permissions/)。

[基于函数的操作](/docs/foundry/action-types/function-actions-overview/)是一种特殊情况：终端用户不一定需要拥有函数的读取权限，即可执行使用该函数的操作。在配置操作以使用某个函数时，管理员必须拥有该函数的读取权限。此后，用户便可依据[操作级权限](/docs/foundry/action-types/permissions/)执行该操作，而无论其是否拥有该函数的访问权限。

### 对象加载权限

当函数加载对象数据时（无论是作为参数还是通过[对象搜索](/docs/foundry/functions/functions-on-objects/)），加载哪些对象取决于运行该函数的终端用户的权限。对于使用行级权限保护的对象类型，这意味着执行同一函数的不同用户可能会获得不同的结果。这正是预期行为——用户只能看到自己有权访问的对象；这一机制使同一个函数能够服务于对各个对象访问权限不同的用户。

:::callout{theme="warning" title="仅在读取时执行"}
行和列访问控制（包括[受限视图](/docs/foundry/security/restricted-views/)、[对象安全策略](/docs/foundry/object-permissioning/object-security-policies/)和[属性安全策略](/docs/foundry/security/property-security-markings/)）会过滤函数运行时用户可读取的内容。这些控制措施不会延伸到函数的输出。若要在数据向下游流转的过程中持续保护数据，请将这些控制措施与[标记](/docs/foundry/security/markings/)或[基于分类的访问控制](/docs/foundry/security/classification-based-access-controls/)配合使用。完整模型请参阅[访问控制传播](/docs/foundry/security/access-control-propagation/)。
:::

## 扩展函数执行

管理员通过 [Control Panel](/docs/foundry/administration/control-panel/) 中的 **函数设置** 控制扩展执行能力。这些能力可提升访问权限，例如在函数内部调用[操作](/docs/foundry/action-types/function-actions-overview/)，或获取有效期（TTL）最长可达四小时的认证令牌。

受支持的无服务器函数还可以使用[作用域模式](/docs/foundry/functions/scoped-mode/)]来声明资源和标记授权。作用域内的操作执行不需要操作执行发布允许列表或操作执行执行允许列表。作用域会限制函数的访问权限，但不会授予调用方额外权限。

要发布、执行或安装具有扩展功能的函数，管理员必须配置相应的允许列表：

* **允许发布扩展函数的存储库：** 只有此允许列表中的存储库才能发布具有扩展功能的函数。
* **允许使用扩展功能执行的函数：** 只有此允许列表中的函数才能使用扩展功能执行。Foundry 会在执行时检查此允许列表。
* **允许通过 Marketplace 安装扩展函数的项目：** 只有此允许列表中的项目才能成功从 [Marketplace](/docs/foundry/marketplace/overview/)] 安装具有扩展功能的函数。

如果发布、执行或从 Marketplace 安装具有扩展功能的函数时出现权限错误，请让管理员核查相应的允许列表。
