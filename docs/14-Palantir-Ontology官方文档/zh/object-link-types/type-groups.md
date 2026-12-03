<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/type-groups/
  原文标题: Documentation | Object and link types > Object type groups
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 对象类型组

对象类型组是一种分类原语，可帮助用户更有效地搜索和浏览本体。组通过 Ontology Manager 创建和管理，通常由本体所有者和[编辑者](/docs/foundry/object-link-types/type-groups/#group-permissions)负责。

## 组配置

通过 Ontology Manager 侧边栏中的组菜单创建和管理组，该菜单位于 Ontology Manager 侧边栏中。


也可以在对象类型概览页中选择 **编辑组**，直接将组添加到对象类型。


## 组搜索与发现

可以在 [Ontology Manager 的 **搜索** 栏和 **搜索** 栏对话框](/docs/foundry/ontology-manager/navigation/#header-search-bar)中搜索组。Ontology Manager 中的对象类型表支持按组显示和过滤。组也会显示在[对象浏览器主页](/docs/foundry/object-explorer/getting-started/#group-exploration-b-c-d)上。


## 组权限

要查看对象类型组，用户必须对对象类型组所在的项目拥有 **查看者** 权限。

## 旧版组迁移

截至 2024 年 5 月 22 日，本页所述的*组*原语已取代旧版组所采用的基于标签的系统。

在大多数情况下，旧版组已于此时自动迁移为对象类型组。如果需要手动操作，Upgrade Assistant 会通过干预通知本体所有者。

### 组名称可见性

此前，如果某个组内的所有对象类型对特定用户均不可发现（例如，由于底层数据集存在访问控制），那么该组对用户也不可发现。如上文[组权限](/docs/foundry/object-link-types/type-groups/#group-permissions)一节所述，现在所有能够查看本体的用户都可以发现所有组。此变更使组可见性与其他[本体原语](/docs/foundry/object-permissioning/ontology-permissions-legacy/#ontology-roles)保持一致，从而提高治理的清晰度和透明度。

### 部分可见组的迁移

对一个或多个用户不可发现的旧版组不符合自动迁移条件。在这种情况下，Upgrade Assistant 会通过干预通知本体所有者，需要手动操作。

2024 年 5 月 22 日，无法安全迁移的旧版组已对 Workshop 和对象浏览器等所有应用程序中的操作用户隐藏。为提供向后兼容性，旧版组的名称仍作为对象类型上的[类型类元数据](/docs/foundry/object-link-types/metadata-typeclasses/)存储。

本体所有者可以继续使用 Ontology Manager 手动迁移这些已隐藏的旧版组。要执行此操作，请导航至左下角的 **本体配置** 菜单，然后选择 **批准迁移所有组**。
