<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/shared-property-overview/
  原文标题: Documentation | Shared properties > Overview
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 共享属性

**共享属性**是可用于本体中多个[对象类型](/docs/foundry/object-link-types/object-types-overview/)]的[属性](/docs/foundry/object-link-types/properties-overview/)。共享属性可以确保不同对象类型采用一致的数据建模方式，并集中管理属性元数据。虽然属性元数据在各对象之间共享，但底层对象数据并不共享。

例如，在本体管理器中，您可能有 `Employee` 和 `Contractor` 对象类型，这两个对象类型都包含 `start date` 属性。通过创建 `start date` 共享属性并将其用于两个对象类型，您可以使用一致的属性对数据进行建模，并在一处更新 `start date` 元数据，而无需分别更新每个对象类型。

共享属性可以直接[创建](/docs/foundry/object-link-types/create-shared-property/)]，也可以将对象类型上的现有属性转换为共享属性。添加到本体后，共享属性可以在对数据进行本体化时[用于](/docs/foundry/object-link-types/use-shared-property/)]对象类型，并且可以[编辑](/docs/foundry/object-link-types/edit-shared-property/)]，编辑方式与普通属性类似。

对象上的共享属性会在名称旁显示一个地球图标。
