<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-databases/
  原文标题: Documentation | Object databases > Object Storage v1 (Phonograph) [Planned deprecation]
  所属栏目: object-databases
  抓取时间: 2026-12-02
-->
# Object Storage v1 (Phonograph) \[计划弃用\]

:::callout{theme="warning" title="计划弃用"}
Object Storage v1 (Phonograph) 目前处于[计划弃用](/docs/foundry/platform-overview/development-life-cycle/)开发阶段，并将在 June 30, 2026 之后不可用。请将您的[对象类型和链接类型](/docs/foundry/object-backend/osv1-osv2-migration/)]迁移到 Object Storage v2。有关更多信息，请参阅 [Upgrade Assistant](/docs/foundry/upgrade-assistant/overview/)] 中的 `Migrate object types and many-to-many link types from Object Storage v1 to v2` 项干预措施。
如果您对工作流中的 OSv1 到 OSv2 迁移有任何疑问，请联系 Palantir Support。
:::

本页概述 Palantir 本体（Ontology）的旧版底层存储 Object Storage v1 (Phonograph)。对于较新的本体以及已完全完成迁移的本体，Object Storage v2 是唯一可用的选项。


## 用途

在本体管理器中将某个数据源添加为本体底层数据源或回写数据集时，该数据源会被注册，然后编入 Phonograph 的索引以供存储。当用户应用程序需要显示对象的底层数据时，将查询 Phonograph，应用程序随后显示查询结果。

## 注册

首次为对象类型或链接类型添加底层数据源时，必须先在 Phonograph 中注册该数据源。数据必须先在 Phonograph 中注册，之后才能由用户应用程序查询或在用户应用程序中显示。

对象类型或链接类型的**数据源**选项卡中的 Phonograph 区域会显示底层数据源是否已成功注册到 Phonograph。如果某个对象类型或链接类型的底层数据源未能在 Phonograph 中成功注册，其显示名称旁就会在主页和搜索结果中显示“未注册”红色标签。


取消注册对象类型或链接类型的底层数据源会阻止其数据出现在用户应用程序中，也会移除用户数据编辑历史（存储在 Phonograph 中）。有关从 Phonograph 取消注册底层数据源可能造成的破坏性变更，以及本体管理器中需要取消注册的操作，请参阅[有关潜在破坏性变更的文档](/docs/foundry/object-link-types/edit-object-type/#potential-breaking-changes)]。如果您的更改可能对编辑历史或用户应用程序产生破坏性影响，本体管理器始终会发出警告。

## 索引状态

当底层数据源中的数据发生更新，或对象类型或链接类型的定义发生架构变更时，将启动一次同步，将更新后的数据重新编入 Phonograph 的索引。一旦此次同步（通常称为重新索引）完成，更新后的数据和架构就会显示在用户应用程序中。

对象类型或链接类型的**数据源**选项卡中的 Phonograph 区域会显示最近一次启动的重新索引的状态。状态可以是 `success`、`in progress` 或 `failed`。如果对象类型或链接类型的底层数据源最近一次重新索引失败，其显示名称旁就会在主页和搜索结果中显示“失败”红色标签。


将鼠标悬停在最近一次同步上或选择该同步，可以查看更多详细信息，包括同步失败的原因。

## 增量重新索引和批处理重新索引

在增量索引中，仅索引新的数据更新。只有当数据源[事务类型](/docs/foundry/data-integration/datasets/#transaction-types)为 APPEND 或 UPDATE 时，Object Storage v1（Phonograph）才会增量索引新的数据源事务。对于 SNAPSHOT 事务，OSv1 始终会触发批处理索引（在此过程中，所有对象都会重新建立索引）。
