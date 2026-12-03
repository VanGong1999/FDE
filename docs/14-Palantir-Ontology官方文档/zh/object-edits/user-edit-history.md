<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-edits/user-edit-history/
  原文标题: Documentation | Object edits and materializations > Enable user edit history
  所属栏目: object-edits
  抓取时间: 2026-12-02
-->
# 启用用户编辑历史

跟踪用户对已索引到 Object Storage v2 中的对象所进行编辑的历史记录。可在本体管理器的 **数据源** 选项卡中使用 **跟踪用户编辑历史** 开关启用或禁用此功能，如下方截图所示。


若要允许用户编辑，必须启用[编辑开关](/docs/foundry/object-edits/how-edits-applied/)。

:::callout{theme="success"}
编辑历史会记录用户对对象进行的每次直接编辑（区别于编辑基础数据集所导致的对象变更）。如果需要捕获某次编辑背后的决策，包括用户提交的参数值以及提交时的上下文，请在操作类型上启用[操作日志](/docs/foundry/action-types/action-log/)。
:::

## 编辑历史时间戳

编辑历史使用操作在准备将编辑提交到 Object Storage v2 时捕获的 UTC 提交时间戳。当操作类型具有[操作日志](/docs/foundry/action-types/action-log/#action-log-timestamps)时，同一操作的操作日志和编辑历史条目使用相同的时间戳。此时间戳并不表示编辑在查询中变为可见的确切时间。

[操作规则](/docs/foundry/action-types/rules/#values-and-parameters)中 **Current User/Time** 提供的时间戳表示操作执行的开始时间，并在整个执行过程中保持不变。因此，由该规则设置的时间戳属性其值可能早于编辑历史时间戳。

## 常见问题和注意事项

* 对对象基础数据集的更改（包括数据管道所做的更新）不会记录在用户编辑历史中，即使这些更改会改变对象的属性值。
* 编辑历史仅反映启用 **跟踪用户编辑历史** 后用户对对象所做的编辑。启用此功能之前进行的任何用户编辑都不会被跟踪。
* 启用 **跟踪用户编辑历史** 后，需要几分钟完成初始化。在此短暂期间内，用户无法对这些对象执行操作。
* 如果要从 Object Storage v1 迁移到 Object Storage v2，并且希望保留编辑历史，请确保在迁移期间勾选 `preserve edit history`。
* 有权访问对象当前状态（具有相同主键的对象）的用户，可以访问该对象的完整历史。这意味着，如果对象被删除后重新创建，用户仍可查看删除操作发生之前的历史记录。

启用 **跟踪用户编辑历史** 后，可以将[编辑历史小组件](/docs/foundry/workshop-widgets/edits-history/)添加到 Workshop 模块或由 Workshop 支持的对象视图中，以显示编辑历史。

## 禁用编辑历史

禁用 **跟踪用户编辑历史** 会永久删除此对象类型的所有现有编辑历史。保存本体前，用户会收到警告，并且必须确认知悉编辑历史将被删除。
