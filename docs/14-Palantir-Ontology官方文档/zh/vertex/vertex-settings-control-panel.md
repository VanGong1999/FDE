<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/vertex-settings-control-panel/
  原文标题: Documentation | Configuration > Configure settings in Control Panel
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 在 Control Panel 中配置 Vertex 设置

可以通过 [Control Panel](/docs/foundry/administration/control-panel/) 配置各种组织级 Vertex 设置。要修改 Vertex 设置，您需要具备 `Vertex Admin` 角色。


## 图表默认设置

* **默认时间选择范围：** 默认时间选择所跨越的天数。
* **默认图表模式：** 控制新图表是以图解模式 \[测试版] 还是图表模式创建。
* **活跃图标类别：** 控制在图解模式 \[测试版] 中可以使用哪些图标类别。

:::callout{theme="neutral" title="Beta"}
图解模式仍处于[测试版](/docs/foundry/platform-overview/development-life-cycle/)阶段，可能尚无法在您的租户（Palantir 实例）中使用。功能可能会在积极开发期间发生变化。要启用图解模式，请联系平台管理员，在 Control Panel 中[修改应用程序访问权限](/docs/foundry/administration/configure-application-access/)。
:::

## 数据加载

* **时间序列轮询间隔：** Vertex 处于实时模式时，检查时间序列值更新情况的频率（秒）。
* **时间序列缺失数据警告：** 当时间序列缺少近期观测值时，Vertex 会显示警告。此设置控制从所选时间到最近时间序列值之间允许的最长时间间隔（小时），超过该间隔后便会出现警告。
* **对象搜索限制：** 控制用户可以从搜索对话框添加到图表中的对象数量上限。
* **Search Around 限制：** 控制通过 Search Around 将对象添加到图表时的行为。
  * **最大对象数量：** Vertex 因单次 Search Around 而加载的对象数量上限。
  * **最大未分组对象数量：** Search Around 产生并由 Vertex 作为单个节点而非群组添加到图表中的对象数量上限。如果添加到图表的对象数量超过此限制，这些对象将被自动分组。
  * **模板 Search Around 最大深度：** 创建模板时允许嵌套的 Search Around 数量上限。

## 模型配置

* **旧版模型配置：** 可以通过 Modeling objectives 应用程序使用全新的模型配置体验。尽管仍支持通过 Vertex 直接配置的模型，但目前不再建议在 Vertex 配置面板中配置新模型。
* **模型配置映射：** 选择模型配置人员可以使用哪些类型的数据映射。
