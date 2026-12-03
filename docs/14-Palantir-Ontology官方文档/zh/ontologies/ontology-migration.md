<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontologies/ontology-migration/
  原文标题: Documentation | Ontologies > Migrating between ontologies
  所属栏目: ontologies
  抓取时间: 2026-12-02
-->
# 将本体资源迁移到另一个本体

每项本体资源都与创建它所在的本体关联。创建后，你可以使用[本体管理器](/docs/foundry/ontology-manager/overview/)将资源从一个本体移至另一个本体。迁移资源可能会改变资源的权限，但不会改变底层数据或输入数据源的权限。迁移对象类型时，默认会保留对象编辑。

## 支持的资源及限制

你可以选择迁移以下本体资源：

* [对象类型](/docs/foundry/object-link-types/object-types-overview/)
* [链接类型](/docs/foundry/object-link-types/link-types-overview/)
* [操作类型](/docs/foundry/action-types/overview/)
* [共享属性](/docs/foundry/object-link-types/shared-property-overview/)
* [接口](/docs/foundry/interfaces/interface-overview/)
* [对象类型组](/docs/foundry/object-link-types/type-groups/)

:::callout{theme="warning" title="值类型无法迁移"}
[值类型](/docs/foundry/object-link-types/value-types-overview/)与[空间](/docs/foundry/security/orgs-and-spaces/#spaces)关联，不属于本体资源，因此无法将其迁移到另一个本体。迁移对象类型或共享属性时，不会迁移其值类型。如果要在迁移对象类型或共享属性时一并迁移使用中的值类型，需要先取消该值类型的分配。
:::

除非对象类型最初是在默认本体中创建的，否则无法将私有本体中的对象类型迁移到默认本体。迁移对象类型组时，你还必须选择该组中要迁移的对象类型。

## 开始之前

保存或放弃所有待处理的本体更改，并确保你有权将资源迁移到目标本体。查看将应用于迁移后资源的[权限](/docs/foundry/object-permissioning/ontology-permissions/)，包括从目标项目继承的权限。

确定迁移涉及的所有关联资源，例如通过将要迁移的链接类型连接的对象类型。如果你的选择中缺少必需的本体资源，迁移将失败。

## 迁移所选资源

按照以下说明将资源从一个本体迁移到另一个本体：

1. 打开**本体管理器**。使用左侧边栏顶部的本体选择器，切换到拥有相应资源的本体。
2. 再次打开本体选择器，然后选择**迁移本体实体**。
3. 在**类型**步骤中，选择**迁移实体**以迁移单独选中的资源，然后选择**下一步**。<br><br>
    <br><br>
4. 在**配置**步骤中，选择**目标本体**，然后选择**下一步**。**源本体**是打开此对话框之前所选择的本体。<br><br>
    <br><br>
5. 在**选择**步骤中，使用资源选项卡和搜索字段查找资源。在左侧面板中选择资源，将其添加到右侧面板的迁移选择中。对选中的对象类型或操作类型使用**添加关联实体**，以包含其相关资源。<br><br>
    <br><br>
6. 检查所有资源选项卡中的选择情况，然后选择**下一步**。
7. 如果为存储在项目中的资源显示**保存位置**步骤，请选择目标本体空间中的目标项目，然后选择**下一步**。继续之前，请检查该项目的权限。
8. 在**确认**步骤中，检查源本体、目标本体和选中的资源。选择**迁移**，立即执行迁移；无需单独保存。<br><br>
    <br><br>
