<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/dynamic-scheduling/
  原文标题: Documentation | Dynamic Scheduling > Overview
  所属栏目: dynamic-scheduling
  抓取时间: 2026-12-02
-->
# 动态调度

Palantir 的动态调度能力使构建人员能够创建调度和资源分配工作流，以反映其组织的真实复杂性，并满足其特定需求。

例如，Workshop（低代码应用构建器）中的 [Scheduling Gantt Chart](/docs/foundry/dynamic-scheduling/scheduling-gantt-chart-widget/) 组件让用户能够构建交互式调度应用，用户可以：

* 直观呈现调度计划及其约束条件。
* 通过拖放界面修改调度计划。
* 查找调度建议。
* 执行本体操作。

[Program Scheduling](/docs/foundry/dynamic-scheduling/program-scheduling-overview/) 组件按时间顺序呈现项目群、项目和任务，让用户能够跨工作流跟踪进展、直观呈现任务依赖关系，并识别可能影响下游交付成果的阻塞项。

借助这些动态调度能力，用户可以应对多种挑战，例如：

* 在优先级和约束条件随时间变化的情况下优化员工排班，在二者之间取得平衡。
* 借助机器学习支持的实时解决方案，增强运输和物流网络应对中断的韧性。
* 通过改进生产规划和调度，高效提升制造产出。

动态调度以三项原则为基础：

* 利用 Foundry 本体对资源进行建模。
* 将资源的条件及其约束条件编码化。
* 对资源与约束条件之间的关系和相互依赖关系进行建模。

Palantir 的动态调度能力将这些原则付诸实践。进一步了解动态调度的[核心概念](/docs/foundry/dynamic-scheduling/scheduling-concepts/)。
