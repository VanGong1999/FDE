<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-overview/
  原文标题: Documentation | Dynamic Scheduling > Overview
  所属栏目: dynamic-scheduling
  抓取时间: 2026-12-02
-->
# 动态调度

Palantir 的动态调度能力使开发人员能够创建反映所在组织实际复杂情况并针对其具体需求定制的调度与资源分配工作流。

例如，Workshop（低代码应用构建器）中的 [Scheduling Gantt Chart](/docs/foundry/dynamic-scheduling/scheduling-gantt-chart-widget/) 组件可用于构建交互式调度应用，用户可以在其中：

* 可视化调度计划及其约束条件。
* 通过拖放界面修改调度计划。
* 获取调度建议。
* 执行 Palantir 本体（Ontology）操作。

[Program Scheduling](/docs/foundry/dynamic-scheduling/program-scheduling-overview/) 组件按时间顺序展示项目群、项目和任务，让用户能够跟踪各项工作的进展、可视化任务依赖关系，并识别可能影响下游交付成果的阻碍因素。

借助这些动态调度能力，用户可以应对多种挑战，例如：

* 优化员工排班，使不断变化的优先级与约束条件保持平衡。
* 利用机器学习支持的实时解决方案，增强运输和物流网络应对中断的韧性。
* 通过改进生产规划和调度，高效提升制造产出。

动态调度以三项原则为基础：

* [利用 Foundry 本体对资源进行建模。](/docs/foundry/dynamic-scheduling/scheduling-ontology-primitives/)
* [将资源的条件和约束条件转化为明确规则。](/docs/foundry/dynamic-scheduling/scheduling-gantt-chart-widget/)
* [对资源与约束条件之间的关系和相互依赖关系进行建模。](/docs/foundry/dynamic-scheduling/scheduling-validation-rules/)

Palantir 的动态调度能力将这些原则付诸实践。进一步了解动态调度的[核心概念](/docs/foundry/dynamic-scheduling/scheduling-concepts/)。
