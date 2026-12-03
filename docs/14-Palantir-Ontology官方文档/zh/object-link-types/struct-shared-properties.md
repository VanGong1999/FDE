<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/struct-shared-properties/
  原文标题: Documentation | Structs > Structs and shared properties
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 结构属性与共享属性类型

本地属性类型和共享属性类型都可以使用结构属性。在转换本地属性类型或将其提升为共享属性类型时，需要重新映射结构字段。以共享属性类型为后端的本地结构属性类型将继承共享属性类型的字段，但结构字段资源标识符（RID）除外。随后，结构字段元数据（显示名称、描述、别名）将从共享属性类型继承，但结构字段仍会保留其原始 RID。

## 创建结构类型共享属性

1. 在本体管理器中，你可以通过两种方式创建结构类型共享属性：
   * 从主页右上角选择 **New > Shared property**

   * 选择 **Shared properties > + New shared property**

2. 在主面板中，选择 **New shared property** 按钮。这将打开一个辅助工具，你可以在其中配置共享属性的元数据，包括名称、描述、别名和 API 名称。然后选择 **Next** 继续。


3. 配置基础类型、值类型、可见性，以及是否要求为该属性提供值。


4. 选择要将此共享属性保存到的项目。


5. 返回本体管理器后，选择右上角的 **Save**，以[对本体进行更改](/docs/foundry/ontology-manager/save-changes/)。

## 附加结构类型共享属性

1. 在本体管理器中，打开 **Properties** 选项卡，并从 **Properties** 表中选择所需属性。
2. 在右侧的 **Property editor** 中，向下滚动至 **Shared property**，然后在 **Assign** 下选择一个共享属性。这将在两个属性之间共享属性元数据。


**注意：** 在将共享属性类型分配给本地结构属性类型后，如果要添加新的结构字段，必须先将新的结构字段添加到共享属性类型中，并将其映射到所有以该共享属性为后端的本地结构属性类型对应的数据源列。

## 将结构属性类型转换为共享属性

以下说明详细介绍了如何将结构属性转换为以后端共享属性类型为基础的结构属性。

1. 在本体管理器中，打开 **Properties** 选项卡，并从 **Properties** 表中选择所需属性。
2. 在右侧的 **Property editor** 中，向下滚动并选择 **Convert to a shared property**，这会以共享属性类型作为结构属性的后端。
