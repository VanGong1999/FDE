<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-row-level-interactions-overview/
  原文标题: Documentation | Row-level interactions > Overview
  所属栏目: dynamic-scheduling
  抓取时间: 2026-12-02
-->
# 行级交互

调度甘特图中的每一行都代表一个 `Resource` 对象。例如，您的 `Resource` 可以表示：

* 用于任务分配的技术人员
* 安排进行维护的车辆
* 行程的机组分配

您可以使用行级交互，让用户修改行对象的某些属性、创建对象，或在您的 Workshop 模块中触发事件。
