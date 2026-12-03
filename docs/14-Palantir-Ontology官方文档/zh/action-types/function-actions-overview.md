<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/function-actions-overview/
  原文标题: Documentation | Function-backed actions > Overview
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 基于函数的操作

在操作类型中，[规则](/docs/foundry/action-types/rules/)规定了应用该操作时对象应如何更改。许多操作类型都可以使用简单规则来定义，这些规则允许您创建、修改和删除对象，以及创建和删除对象之间的链接。

然而在某些情况下，仅靠简单规则不足以描述您想要进行的更改。例如，您可能希望：

* 修改当前相互链接的多个对象。例如，您可能希望将某个 `Incident` 对象的 `status` 字段设置为 `Closed`，并将所有已链接的 `Alert` 对象的 `status` 设置为 `Resolved`。
* 根据更复杂的逻辑修改对象的属性。例如，您可能希望根据读取多个对象数据的某些业务逻辑计算一个值，然后将该值写入对象属性。
* 创建多种不同类型的对象，并在它们之间建立链接。

为了支持此类用例，操作类型可以配置为调用[函数](/docs/foundry/functions/overview/)，由该函数定义对象的修改逻辑。这类操作类型通常称为**基于函数的操作**。借助函数，您可以创建任意复杂度的操作类型，读取任意数量的对象，并按需修改对象。

尽管基于函数的操作类型非常灵活，但仍受到[操作类型限制](/docs/foundry/action-types/scale-property-limits/)和[函数执行限制](/docs/foundry/functions/manage-functions/#enforced-limits)的约束。

按照[教程](/docs/foundry/action-types/function-actions-getting-started/)操作，即可开始使用基于函数的操作。
