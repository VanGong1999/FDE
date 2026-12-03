<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/parameter-performance-considerations/
  原文标题: Documentation | Parameters > Performance considerations
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 参数配置的性能注意事项

参数之间的依赖关系（例如[默认值](/docs/foundry/action-types/parameters-default-value/)和[多选选项](/docs/foundry/action-types/parameters-filter/)的定义）可能会影响操作表单的加载时间。例如，请考虑以下操作参数配置：

1. 第一个参数是一个 `object reference`，具有 `from single result of object set` 默认值。
2. 第二个参数是字符串，其默认值是一个引用第一个参数的 `object parameter property`。
3. 第三个参数也是字符串，没有默认值，但配置为使用 `get options from an object set` 的 `multiple choice` 下拉列表。对象集定义引用了第二个参数。

当用户加载此操作的操作表单时，需要迭代执行多项操作。

1. 首先，需要检索第一个参数的默认值。
2. 然后，需要根据第一个参数的值推导出第二个参数的默认值。
3. 最后，需要根据第二个参数的值推导出第三个参数的选项。

配置操作参数时，建议尽可能保持依赖层级扁平。在上述操作的场景中，如果在第三个参数的对象集定义中引用第一个参数而非第二个参数，便可并行推导出第二个和第三个参数所需的信息，从而减少从打开表单到表单完全可交互之间的总延迟。
