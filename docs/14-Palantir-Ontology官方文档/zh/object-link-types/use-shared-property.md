<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/use-shared-property/
  原文标题: Documentation | Shared properties > Use shared properties on object types
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 在对象类型上使用共享属性

要将对象类型上的属性更新为共享属性，请完成以下步骤：

1. 在本体管理器中导航至该对象类型。
2. 在面板上选择要更新的属性，然后向下滚动至配置的 **共享属性** 部分。


3. 使用下拉菜单选择要使用的现有共享属性，或通过[共享属性创建](/docs/foundry/object-link-types/create-shared-property/)]模态框将该属性转换为新的共享属性。

随后，该属性将显示为共享属性。要将共享属性的使用情况保存到本体中，请选择右上角的 **保存**。

* 在对象上使用共享属性时，对象专用属性的属性 ID 和 API 名称将保持不变，以免破坏现有的下游工作流。
* 与共享属性关联期间，将禁止直接编辑从共享属性继承的属性元数据。你仍然可以添加、删除或编辑类型类。加载属性时，最终的类型类集合将是该属性与其关联共享属性中类型类的并集。
* 如果所使用的共享属性具有与所选属性不同的[渲染提示](/docs/foundry/object-link-types/metadata-render-hints/)]配置值，使用共享属性将覆盖所选属性的配置值。请确保为你的用例配置了适当的渲染提示。

### 从对象上分离共享属性

要从共享属性中分离属性，请在本体管理器中的对象类型上使用相同的属性面板，然后选择 **分离**。


执行此操作将移除属性与共享属性之间的关联。
