<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/parameter-overview/
  原文标题: Documentation | Parameters > Overview
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 参数

**参数**是操作类型的输入。它们是**规则**与其他 Foundry 应用（例如 [Workshop](/docs/foundry/workshop/overview/)、[Slate](/docs/foundry/slate/overview/) 和 [对象视图](/docs/foundry/object-views/overview/)）之间的接口。参数类似于包含外部值的变量。每个参数都由一个类型定义，该类型决定参数可以接受的值类型。除类型之外，参数还可以有多种其他配置。可以分别配置每个参数是否在表单中公开，以及用户是否可以修改参数。

您可以[使用值类型约束操作参数](/docs/foundry/object-link-types/use-value-type/#constrain-an-action-parameter-with-a-value-type)，从而在整个 Foundry 中复用验证规则。

参数在操作类型中传递值，并且可以在以下位置引用：将值传回对象、链接或副作用；提交条件中，用于检查操作是否可以提交；用于在操作更改对象属性之前访问该属性的当前值；以及覆盖配置中，用于更改后续参数的配置。

例如，在一种允许用户修改所选工单状态的操作类型中，参数可以采用 `Ticket` 对象类型的形式。`Status` 参数定义为字符串。提交操作时，对象类型参数将采用所选 `Ticket` 对象的值，而 `Status` 参数则包含目标状态。随后，操作类型会将两个参数值传递给规则并执行规则，以编辑对象。

参数还可以从宿主应用接收值，使您能够在操作更改属性值之前将其捕获。在 Workshop 中作为变量时，`previous_status` 可以获取所选 `Ticket` 对象的 `Status` 属性的当前值。该值可以传递给操作中的隐藏参数 `Previous Status`，而 `Status` 参数可以包含更新后的状态。提交操作后，操作类型会将 `Previous Status` 和 `Status` 的值传递给规则并执行规则，以编辑对象。
