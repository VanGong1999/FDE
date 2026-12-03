<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/struct-automapping/
  原文标题: Documentation | Structs > Automapping struct types
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 自动映射结构体属性

自动映射允许用户自动映射所有列，无需手动逐个映射。

## 在本体管理器中自动映射结构体类型

如果对象已创建，用户可以使用 **Automap all** 功能自动映射所有列。

1. 在本体管理器中，进入 **Properties** 选项卡并选择所需属性。
2. 在 **Column mapping** 选项卡下，选择所需列。


3. 选择 **Automap all**。

## 在 Pipeline Builder 中自动映射结构体类型

如果对象尚未创建，可以在首次创建对象时，使用对象类型创建向导完成自动映射。

1. 在 Pipeline Builder 数据管道中，打开相关数据集，并选择右上角的 **All Actions** 下拉菜单。


2. 选择 **Create object type** 以创建新对象。


3. 在 **Properties** 下，添加需要映射的属性。
4. 选择 **Next**，并完成剩余步骤以创建自动映射的对象类型。
