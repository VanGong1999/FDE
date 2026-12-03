<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/create-value-type/
  原文标题: Documentation | Value types > Create a value type
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 创建值类型

按照以下步骤创建值类型，以便在整个平台[空间](/docs/foundry/security/orgs-and-spaces/#spaces)中使用。

1. 从平台侧边栏进入 **值类型管理器**应用。
2. 在左上角，使用下拉菜单选择要创建值类型的空间。
3. 从右上角选择 **创建新值类型**。
4. 为值类型提供清晰的名称、描述和唯一的 API 名称。


5. 为值类型选择[基础类型](/docs/foundry/object-link-types/base-types/)。
6. （可选）为值类型定义约束。验证方法包括适用于 `String` 类型的正则表达式、枚举值、范围，以及取决于基础类型的其他方法。
   有关基础类型支持的所有约束，请参阅我们的[值类型约束](/docs/foundry/object-link-types/value-type-constraints/)文档。
   定义约束时，请配置当值不满足约束时显示的 **验证失败消息**。


7. （可选但推荐）为值类型提供示例预览值。


8. 保存值类型。
