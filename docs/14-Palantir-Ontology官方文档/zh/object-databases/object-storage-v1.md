<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-databases/object-storage-v1/
  原文标题: Documentation | Object databases > Object Storage v1 (Phonograph) [Planned deprecation]
  所属栏目: object-databases
  抓取时间: 2026-12-02
-->
# Object Storage v1 (Phonograph) \[计划弃用\]

:::callout{theme="warning" title="计划弃用"}
Object Storage v1 (Phonograph) 目前处于[计划弃用](/docs/foundry/platform-overview/development-life-cycle/)阶段，并将于 June 30, 2026 之后停止提供。请[将对象类型和链接类型迁移](/docs/foundry/object-backend/osv1-osv2-migration/)至 Object Storage v2。有关更多信息，请参阅 [Upgrade Assistant](/docs/foundry/upgrade-assistant/overview/) 中的 `Migrate object types and many-to-many link types from Object Storage v1 to v2` 干预项。
如果对工作流中的 OSv1 到 OSv2 迁移有任何疑问，请联系 Palantir Support。
:::

本页概述 Palantir 本体（Ontology）的旧版后端存储 Object Storage v1 (Phonograph)。对于较新的本体以及已完成全面迁移的本体，Object Storage v2 是唯一可用的选项。


## 用途

在本体管理器中，将数据源添加为本体的后端数据源或回写数据集时，该数据源会先完成注册，然后被索引到 Phonograph 中进行存储。当用户应用程序需要显示对象的后端数据时，系统会查询 Phonograph，应用程序随后显示查询结果。

## 注册

初次将后端数据源添加到对象类型或链接类型时，必须先在 Phonograph 中注册该数据源。数据必须在 Phonograph 中注册，之后才能在用户应用程序中查询或显示。

对象类型或链接类型的**数据源**选项卡中的 Phonograph 部分会显示后端数据源是否已成功注册到 Phonograph。如果对象类型或链接类型的后端数据源尚未成功注册到 Phonograph，主页和搜索结果中该对象类型或链接类型的显示名称旁会出现红色的“未注册”标签。


取消注册对象类型或链接类型的后端数据源，会阻止其数据显示在用户应用程序中，同时还会删除用户数据编辑历史（存储于 Phonograph 中）。有关从 Phonograph 取消注册后端数据源可能造成的破坏性变更，以及本体管理器中需要取消注册的操作，请参阅[潜在破坏性变更相关文档](/docs/foundry/object-link-types/edit-object-type/#potential-breaking-changes)。如果你的更改可能对编辑历史或用户应用程序产生破坏性影响，本体管理器始终会向你发出警告。

## 索引状态

当后端数据源中的数据发生更新，或对象类型或链接类型的定义发生结构变更时，将开始一次同步，把更新后的数据重新索引到 Phonograph 中。这种同步通常称为重新索引；完成后，更新后的数据和结构将出现在用户应用程序中。

对象类型或链接类型的**数据源**选项卡中的 Phonograph 部分会显示最近一次启动的重新索引的状态。状态可以是 `success`、`in progress` 或 `failed`。如果对象类型或链接类型的后端数据源最近一次重新索引失败，主页和搜索结果中该对象类型或链接类型的显示名称旁会出现红色的“失败”标签。


将鼠标悬停在最近一次同步上或选中该同步，可查看更多详细信息，包括同步失败的原因。

## 增量重新索引和批处理重新索引

在增量索引中，仅索引新的数据更新。只有当数据源的[事务类型](/docs/foundry/data-integration/datasets/#transaction-types)为 APPEND 或 UPDATE 时，Object Storage v1 (Phonograph) 才会增量索引新的数据源事务。对于 SNAPSHOT 事务，OSv1 始终会触发批量索引（在此过程中，所有对象都会重新建立索引）。
