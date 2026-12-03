<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-monitors/monitor/
  原文标题: Documentation | Core concepts > Monitors
  所属栏目: object-monitors
  抓取时间: 2026-12-02
-->
# 监控

:::callout{theme="warning" title="停用"}
对象监控已由 [Automate](/docs/foundry/automate/overview/) 取代。Automate 是一项完全向后兼容的产品，为平台中的所有业务自动化提供统一入口。
:::

监控是一种资源，用于定义一个或多个输入上的条件，以及在满足输入条件时应触发的所有相关操作或通知。

## 存储

对象监控保存在 Foundry 项目层级中，并支持保存、共享、移动、删除和基于角色的访问等标准资源操作。

详细了解 [Foundry 文件系统](/docs/foundry/compass/move-and-share-resources/)。

对象监控通过以下格式的唯一资源标识符进行标识：

```
ri.object-sentinel.main.monitor.0cabb748-cf89-4404-be3c-c8f198cb2a0b
```

## 保留

对象监控的历史活动保留六个月，之后将被永久删除。如果必须在此日期之后存储历史活动，可以使用操作将数据存储在长期存在的对象中；该对象的创建、管理和控制方式与 [Foundry 本体（Ontology）](/docs/foundry/ontology/overview/) 中的其他用户创建对象完全相同。

删除数据时，也会从对象监控应用中的监控活动 **历史记录** 标签页中将其移除。要找到 **历史记录** 标签页，请先点击某个监控以展开概览面板，然后点击 **历史记录**。

## 过期

对象监控始终具有过期日期。最晚允许的过期日期为未来三个月，拥有该监控 `Editor` 角色的用户可以随时更新此日期。

你可以在对象监控应用界面中查看和延长过期日期。点击某个监控，即可在屏幕右侧查看监控概览面板。然后，点击 **详细信息** 标签页。


了解如何在 [对象浏览器](/docs/foundry/object-monitors/create_new_object_monitor/#create-from-object-explorer) 或 [对象监控](/docs/foundry/object-monitors/create_new_object_monitor/#create-from-object-monitors-application) 应用中创建新的对象监控。
</source>
