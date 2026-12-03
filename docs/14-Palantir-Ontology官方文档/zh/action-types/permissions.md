<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/permissions/
  原文标题: Documentation | Action types > Permissions
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 权限

操作类型的权限主要体现在以下方面：

* 谁可以查看给定的操作类型？
* 谁可以编辑给定的操作类型？
* 谁可以使用一组指定参数来应用操作类型？

## 应用操作

应用操作类型的能力取决于该操作类型所编辑的对象类型和链接类型的配置。在所有情况下，提交操作的用户都必须能够查看被编辑的对象类型和链接类型及其数据源，并通过 [提交条件](/docs/foundry/action-types/submission-criteria/)。如果对象类型仅允许通过操作进行编辑，用户可以编辑所有能够查看的对象。对于允许通过操作以外的方式进行编辑的对象类型和链接类型，如果对象类型或链接类型由数据集提供支持，用户还需要拥有相应回写数据集的编辑权限。如果对象类型或链接类型由 [受限视图](/docs/foundry/security/restricted-views/) 提供支持，用户还需要通过编辑策略。

要更全面地审查访问权限，请使用工作区侧边栏中的 **检查访问权限** 面板，检查用户对 Workshop 模块的访问权限，包括对所依赖的操作类型及其提交条件的访问权限。要了解更多信息，请参阅 [检查访问权限面板文档](/docs/foundry/security/checking-permissions/)。

:::callout{theme="warning" title="仅在读取时强制执行"}
行列访问控制（包括 [受限视图](/docs/foundry/security/restricted-views/)、[对象安全策略](/docs/foundry/object-permissioning/object-security-policies/)和 [属性安全策略](/docs/foundry/security/property-security-markings/)）会筛选用户调用操作时能够读取的内容。这些控制不会延伸至操作的写入环节。为确保数据在流向下游的过程中持续受到保护，应将这些控制与 [标记](/docs/foundry/security/markings/)或 [基于分类的访问控制](/docs/foundry/security/classification-based-access-controls/)结合使用。有关完整模型，请参阅 [访问控制传播](/docs/foundry/security/access-control-propagation/)。
:::

### 提交条件

操作提交条件可对谁能够运行操作进行细粒度控制。简单的提交条件可以要求指定的用户 ID 或组 ID，也可以与参数中的信息结合使用。要了解更多信息，请参阅 [提交条件文档](/docs/foundry/action-types/submission-criteria/)。

### 读取与写入授权

读取与写入授权会限制操作可以直接读取或从其他逻辑接收为输入的已标记数据，并对其创建或修改的数据强制实施最低安全要求。要了解更多信息，请参阅 [读取与写入授权文档](/docs/foundry/action-types/read-write-authorizations/)。

### 操作日志权限

如果操作类型配置了 [操作日志](/docs/foundry/action-types/action-log/)，提交操作的用户需要拥有操作日志对象类型的相应权限。对于操作创建或修改的任何其他对象类型，也适用相同的要求。如果没有这些权限，操作将在提交时失败。

### 对象编辑权限

对象编辑可以锁定为仅允许通过操作进行编辑，也可以重新开放，允许通过操作、Foundry Forms、直接使用对象浏览器编辑以及 API 调用进行编辑。为了在众多工作流中实施一致的安全范式，默认情况下，新对象类型仅允许通过操作进行编辑。对于新的使用场景，不建议采用其他形式的编辑。

对于仅允许通过操作进行编辑的对象类型，提交操作的用户只需拥有被编辑对象的 `Read` 访问权限。这意味着，用户可以创建自己无法查看的对象。

相比之下，当由数据集支持的对象类型允许通过操作、Foundry Forms、直接使用对象浏览器编辑以及 API 调用进行编辑时，提交操作的用户必须拥有所有被编辑对象对应回写数据集的 `Edit` 权限。拥有 `Edit` 权限的用户将能够查看回写数据集中的所有数据。

因此，不建议将对象类型设置为允许通过操作、Foundry Forms、直接使用对象浏览器编辑以及 API 调用进行编辑，因为仅为了对象编辑而授予 `Edit` 权限，可能会向用户暴露超出完成 Palantir 本体（Ontology）编辑工作流所需范围的数据。

无论采用哪种回写设置，操作类型的配置都不会显示受影响的底层对象类型上的权限设置；配置该操作类型的人员必须确保这些权限设置正确无误。

将对象类型的编辑权限更新为“仅允许通过操作进行编辑”不会删除历史上通过非操作方式进行的编辑，但会阻止通过 Foundry Forms、直接使用对象浏览器编辑以及 API 调用进行后续编辑。


[详细了解回写权限。](/docs/foundry/object-permissioning/configuring-rv-access-controls/)

## 副作用权限

任何能够设置操作的用户都可以配置副作用。

* Webhook 副作用默认未启用。在数据连接应用中配置 Webhook 插件需要额外权限，且必须先完成配置，之后才能在操作设置页面中使用该插件。如对在您的 Foundry 实例中使用 Webhook 有任何疑问，请联系 Palantir 代表。

提交条件必须照常通过；如果操作提交条件未通过，则不会触发副作用。

通知中包含的所有对象数据，接收者都必须有权访问。

* 如果用户无权访问通知内容中包含的全部数据，则不会向该用户发送通知。
* 如果有多个收件人，但其中一些用户缺少查看通知中所含数据所需的正确权限，则只有权限足够的用户会收到通知。
* 如果通知因任何原因发送失败，相关编辑仍可能会成功。

执行操作的用户必须能够查看将收到通知的用户和/或群组。
