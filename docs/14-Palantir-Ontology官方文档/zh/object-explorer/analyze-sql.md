<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-explorer/analyze-sql/
  原文标题: Documentation | Search and explore objects > Analyze using SQL
  所属栏目: object-explorer
  抓取时间: 2026-12-02
-->
# 使用 SQL 分析对象 \[测试版]

:::callout{theme="neutral" title="测试版"}
Palantir 本体（Ontology）SQL 支持仍处于 [测试版](/docs/foundry/platform-overview/development-life-cycle/) 开发阶段，您当前的环境可能尚不支持此功能。在持续开发期间，功能可能会发生变化。如需启用本体 SQL，请联系 Palantir Support。
:::

使用 **使用 SQL 分析** 功能可以快速分析对象类型。该功能提供了一个 SQL“草稿区”，您可以在其中运行只读 SQL 查询。与 [数据集预览](/docs/foundry/sql-warehousing/sql-console/) 类似，它支持以下功能：

* 为对象类型 RID 提供自动填充
* 在反引号内搜索其他对象类型 ( \` ) to perform efficient `JOIN` queries`
* 使用适合编辑器的高效功能，例如通过键盘快捷键运行高亮显示的查询
* 为已执行 SQL 查询的结果输出预览表
* 调整列和底部面板的大小，以适应您的使用偏好

按照以下步骤使用“使用 SQL 分析”功能：

1. 打开一个探索视图。
2. 在右上角菜单中选择 **使用 SQL 分析**，打开可调整大小的预览面板。
3. 在 **代码** 选项卡中，为数据集编写只读查询。


您可以在查询中输入对象类型的名称，以搜索任意对象类型。此时会显示自动完成窗口，让您快速选择并自动填充对象类型的完整 RID。


或者，您可以使用对象类型的 API 名称，语法如下：

```sql
`ontologyApiName`.`objectTypeApiName`
```


要查询多对多链接类型，可以使用由反引号括起来的链接类型 RID（`` `RID` ``）。

## 要求

使用 SQL 分析的工作方式是对底层数据源或本体实体的物化结果进行查询。请注意以下要求：

* 禁用编辑的本体实体必须使用单一数据源。
* 启用了编辑、包含仅编辑属性或使用多个数据源的实体需要进行物化。

如果尝试查询不满足这些要求的本体输入，代码编辑器将显示警告。


:::callout{theme="warning"}
同一查询中不能混用表格类源（如数据集、表或受限视图）和本体输入。
:::

## 数据新鲜度

对于已启用编辑的对象，使用 SQL 分析将查询实体的物化结果。这意味着，最近的变更（例如对对象执行的编辑或操作）可能最多需要 30 秒才会在查询结果中显示。代码编辑器会在输出表上方显示有关这一数据新鲜度窗口的提示。

## 兼容性

SQL 引擎支持 **Spark SQL** 方言。在 Spark SQL 中，表名等标识符应使用反引号 ( \` ) 括起，而不应使用单引号或双引号。

以下示例演示了这种语法：

```sql
SELECT column_name FROM \`ri.ontology.main.object-type...\`;
```

有关 Spark SQL 方言及其语法的更多信息，请参阅 [官方 Spark SQL 文档 ↗](https://spark.apache.org/docs/latest/sql-ref.html)。

## 查询执行详情和限制

1. 每个查询都在整个数据集上运行，并使用与 [地理要素（Contour）](/docs/foundry/contour/overview/) 相同的计算后端。
2. 每个查询最多返回 1,000 行的样本。
3. SQL 控制台的使用量将按数据集级别计入 [资源管理](/docs/foundry/resource-management/overview/)，归入标记为 **Contour** 的来源。
