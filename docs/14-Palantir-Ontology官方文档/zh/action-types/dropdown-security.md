<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/dropdown-security/
  原文标题: Documentation | Parameters > Object dropdown security considerations
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 对象下拉菜单的安全注意事项

对象下拉菜单验证中的静态值过滤器会向所有能够查看操作类型的用户公开。使用这些过滤器可能使无权查看筛选对象的用户接触到属性值组合。改用对象属性或参数筛选对象集，可以降低这一风险。这些值不会在界面中直接显示。

## 示例：数据隐私问题

例如，假设我们有一个 `Document` 对象，其中包含 `Investigation Name` 属性。在操作类型中，我们为对象引用参数添加了一个过滤器，仅显示 **调查名称** 为 `Area 51 Investigation` 的 **Documents**。


这样可能会向无法查看这些文档的用户透露：`Area 51 Investigation` 是某些 `Document` 对象的属性值。

这只适用于**静态值过滤器**。使用参数或另一个对象的属性筛选 `Investigation Name` 属性时，并不会引用 `Area 51 Investigation`，原因如下：

* `Investigation Name` 参数由用户提供。不会向查看操作类型的用户暴露底层数据的任何信息。
* 对该用户而言，`Investigation Object` 参数将遵循现有的对象可见性限制。

因此，这两种搜索查询均不构成数据隐私问题。


## 技术细节

在大多数情况下，操作后端会对操作类型定义中的敏感信息进行遮蔽，以避免暴露敏感属性值。例如，无权编辑操作类型的用户无法查看操作提交条件。同样，用户无论是在界面中查看操作类型定义，还是在后端检查响应，都无法看到新添加的对象下拉菜单过滤器。

然而，在查看操作表单时，对象下拉菜单验证会被转换为对象集。这意味着用户可以检查包含该对象集的网络请求。在上述示例中，用户会收到一个包含 `Investigation Name = 'Area 51 Investigation'` 过滤器的对象集 RID。即使他们无法查看任何对应的对象，该响应仍会暴露此属性值的存在。

这意味着，对于任何用户，这些值都**不会在界面中显示**。如果相较于安全性，数据的可见性更令人担忧，则可以忽略此警告。
