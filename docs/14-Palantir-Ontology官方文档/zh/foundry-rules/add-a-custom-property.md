<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/add-a-custom-property/
  原文标题: Documentation | Settings & customization > Add a custom property
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 添加自定义属性

Foundry 规则中一种常见的自定义做法是为规则对象和提案对象添加自定义属性。通过自定义属性，你可以跟踪默认配置之外的其他元数据。要添加自定义属性，请执行以下步骤：

1. 在本体管理器中，将该属性（例如 `severity`）添加到规则对象。

:::callout{theme="warning"}
对象属性必须由输入数据集中的列提供支持。<br><br>
如果输入数据集为空且自动生成，请在**详细信息**选项卡中直接编辑架构，方法是复制并修改现有列定义。<br><br>
对于来自现有数据管道的规则，请在转换中添加新列。
:::

2. 将相应的 `current_<PROPERTY>` 和 `new_<PROPERTY>` 属性（例如 `current_severity` 和 `new_severity`）添加到提案对象。

3. 使用类型类 `foundry-rules.property-diff-for:new_<PROPERTY>`（例如 `foundry-rules.property-diff-for:new_severity`）标注 `current_<PROPERTY>` 提案对象属性。

   类型类通过 *kind* 和 *name* 标识，其完整写法为 `kind.name`。以 `foundry-rules.property-diff-for:new_<PROPERTY>` 为例，其 kind 为 `foundry-rules`，name 为 `property-diff-for:new_<PROPERTY>`。

4. 编辑 Foundry 规则设置中每一个会修改或创建规则对象或提案对象的操作类型，为新自定义属性添加参数。请参考其他类似属性（例如 *rule\_name*）的示例，了解所需添加的内容。

5. 在 Workshop 应用中，添加一个用于获取所选规则自定义属性的 Workshop 变量。可以通过定义新的 objectProperty 变量来实现，并将现有的 `selectedRule` 变量作为对象集输入。


   在规则编辑器的配置边栏中，将此 Workshop 变量设置为“创建用于编辑规则的提案”操作的默认值。


6. 如果提案小组件未正确显示差异，请执行以下步骤：

   * 在 Workshop 应用中，将 `new_<PROPERTY>` 属性添加到提案审阅器小组件配置的**按区块分组的属性**中。此处无需选择 "current" 值。
   * 如有需要，请编辑属性名称以移除 ”new“ 前缀。
   * 将 `foundry-rules.property-diff-for:ID_OF_NEW_PROPERTY` 类型类添加到**提案对象**的 **current** 属性中。
