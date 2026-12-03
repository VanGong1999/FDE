<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/value-type-constraints/
  原文标题: Documentation | Value types > Value type constraints
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 值类型约束

每个值类型都可以选择定义一项约束来强制执行数据验证。您可以在**值类型管理器**应用中[创建新值类型](/docs/foundry/object-link-types/create-value-type/)时配置这些约束。可用的值类型约束及其可应用的基础类型如下：

* **枚举（其中之一）：** 表示一组静态允许值的约束。
  * **有效的基础类型：** String、Boolean、Decimal、Double、Float、Integer 或 Short。
  * 对于 String 属性，枚举值可以选择区分大小写或不区分大小写。
* **范围：** 允许值的最小值、最大值或取值范围。
  * **有效的基础类型：** Decimal、Double、Float、Integer、Short、Date、Timestamp、String 或 Array。
  * 对于 String 属性，约束字符串的长度。
  * 对于 Array 属性，约束数组的大小。

此外，以下属性类型还提供额外的类型特定约束：

* **String：**
  * **正则表达式：** 字符串必须匹配的正则表达式模式。正则表达式验证可以选择仅在匹配属性值的子字符串时通过。
  * **RID：** 字符串必须是有效的 rid。
  * **UUID：** 字符串必须是有效的 UUID。
* **Array：**
  * **唯一性：** 数组中的所有元素都必须唯一。
  * **嵌套：** 可以对数组的元素应用值类型约束。例如，可以对数组中的每个字符串应用正则表达式约束。
* **Struct：**
  * **元素约束：** Struct 字段标识符与值类型引用之间的映射，其中 Struct 字段标识符指示应对所引用值类型应用约束的 Struct 组件。
