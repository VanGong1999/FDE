<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-backend/object-storage-v2-breaking-changes/
  原文标题: Documentation | Overview and getting started > Breaking changes between OSv1 and OSv2
  所属栏目: object-backend
  抓取时间: 2026-12-02
-->
# Object Storage v1 与 Object Storage v2 之间的破坏性变更

从 Object Storage v1（Phonograph）到 Object Storage v2（OSv2）的迁移，是一次重大架构调整，需要引入多项破坏性变更。旧版 Object Storage v1（Phonograph）的 API 覆盖面很广，直接暴露了大量底层数据库功能。相比之下，新版 Object Storage v2 架构通过 Object Data Funnel 服务将对象同步到专用对象数据库中，从而提升可扩展性、性能和灵活性，并增强安全性。此次架构调整带来了两类主要破坏性变更：

* 专用对象数据库针对特定用例设计，因此可能不具备 Object Storage v1 的全部功能。这可能要求工作流在 OSv2 中采用不同于 OSv1 的建模方式。
* 将原先整合在 Object Storage v1 中的[关注维度](/docs/foundry/object-backend/overview/#object-storage-v2-architecture)]拆分开来，需要重构一些直接与 OSv1 API 交互的现有查询。

因此，某些以 OSv1 为后端的对象类型如不进行重构或修复，可能无法迁移到 OSv2。有关[迁移到 OSv2](/docs/foundry/object-backend/osv1-osv2-migration/)的文档详细介绍了如何向用户呈现这些问题，以及如何执行从 OSv1 到 OSv2 的迁移。

## 永久性破坏性变更

本节列出了 Object Storage v1（Phonograph）与 Object Storage v2（OSv2）之间的破坏性变更。在尝试将任何对象类型迁移到 OSv2 之前，应处理所有这些变更。所有这些 OSv1 与 OSv2 之间的变更均旨在提升进入本体的数据质量、确保行为更具确定性，并增强整个平台的可读性。

### 操作与编辑

* OSv2 仅支持通过操作进行用户编辑。迁移到 OSv2 之前，必须将所有针对 OSv1 编辑 API 的现有直接查询重构为使用操作。
* OSv2 将 "writeback datasets" 重命名为 "materializations"。在 OSv1 中，必须使用回写数据集；在 OSv2 中，物化是可选的。有关物化数据集的更多信息，请参阅[物化](/docs/foundry/object-edits/materializations/)的文档。

### 编辑历史

* 从 OSv1 迁移到 OSv2 时，可选择保留对象上的编辑历史。
  * 启用此选项后，迁移过程将包含编辑历史，从而产生用于处理和存储的额外计算成本。
  * 如果不启用此选项，OSv1 中先前的编辑将予以保留；但是，OSv1 的完整编辑历史在 OSv2 中不可用。迁移完成后，将无法恢复 OSv1 中的完整编辑历史。迁移到 Object Storage v2 时，用户必须明确确认：除操作日志外，用户编辑（操作）的历史不会保留。
* [**跟踪用户编辑历史**](/docs/foundry/object-edits/user-edit-history/)需要在本体管理器中为 OSv2 中的对象类型启用，并且需要更新对象视图，添加[编辑历史小组件](/docs/foundry/object-views/widgets-properties-links/#edit-history)以显示用户编辑历史。
* 用户也可以配置[操作日志](/docs/foundry/action-types/action-log/)对象类型，以另行捕获操作对对象的影响；另请参阅[操作日志时间线小组件](/docs/foundry/action-types/action-log/#action-log-timeline)，了解如何显示目标对象上的操作历史。

### 数据限制

OSv2 对主键和属性类型实施数据限制，以确保进入本体的数据质量。有关完整的限制列表，请参阅 [OSv2 数据限制](/docs/foundry/object-indexing/data-restrictions/)的文档。

### 变更日志与增量更新

* 对于使用变更日志数据源的对象类型，OSv2 不采用[旧版变更日志数据集](/docs/foundry/building-pipelines/maintaining-incremental-performance/#changelog-datasets)所使用的“最新时间戳优先”语义。
  * OSv2 默认对所有数据管道进行增量索引；所有相关的变更日志计算均由 Funnel 在后台自动执行，因此“变更日志 Python 装饰器”已不再适用。
* OSv2 对地理点属性实施更严格的验证。

### 监控

* OSv2 对象类型只能通过[监控视图](/docs/foundry/monitoring-views/overview/)进行监控，该视图取代了 [Object Storage v1 (Phonograph) 同步状态健康检查](/docs/foundry/health-checks/checks-reference/#sync-status)。

### Object Set Service (OSS) 变更

* OSS API 不支持查询字符串；OSv1 支持查询字符串。
* 对于包含来自 Object Storage v1 和 Object Storage v2 的对象的对象集（例如多后端对象集），**不支持** OSS 基数指标。

## 临时破坏性变更

本节列出了 Object Storage v1 (Phonograph) 与 Object Storage v2 (OSv2) 之间目前存在的功能差距。这些功能正在开发中，随着破坏性变更得到解决，本列表将陆续更新。

* OSv2 目前不支持连接这样的计划：在上游目标与下游目标之间的路径会经过物化。
* OSv2 目前不支持自定义分析器。
* Foundry Rules Archetypes 目前尚不支持 OSv2 的完整功能集。例如，不支持由多个数据源支持的对象类型，也不支持具有多个物化的对象类型。有关更多详细信息，请参阅 [Foundry Rules 文档](/docs/foundry/foundry-rules/rule-logic/#inputs)。
