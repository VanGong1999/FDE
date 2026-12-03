<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/enable-optional-features/
  原文标题: Documentation | Settings & customization > Enable optional features
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 启用可选功能

您可以通过编辑 [Rules Workshop 应用](/docs/foundry/foundry-rules/workshop-application/) 中 Rule Editor 小组件的配置来启用或禁用可选功能，如下方截图所示。


Foundry 规则支持一系列可选逻辑面板，可启用或禁用：

* **窗口面板：** 支持[窗口函数 ↗](https://spark.apache.org/docs/latest/sql-ref-syntax-qry-select-window.html)。
* **聚合面板：** 对分组后的列计算聚合值。
* **连接面板：** 连接其他数据集或对象。
* **表达式面板：** 执行任意表达式，以添加列或进行过滤。
* **选择列面板：** 选择列的子集，并将其传递到下一个逻辑面板。
* **联合面板：** 合并其他数据集或对象。

此外，还可以选择启用或禁用从地理要素（Contour）导入规则。

* **Contour 导入：** 导入并转换 [Contour 分析](/docs/foundry/contour/core-concepts/) 中存储的逻辑，将其转换为规则。

最后，Foundry 规则支持直接基于时间序列数据编写规则。

* **时间序列：** 添加[时间序列面板](/docs/foundry/foundry-rules/timeseries-concepts/#add-timeseries-board)，可在规则执行过程中直接操作时间序列。
