<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-monitors/actions/
  原文标题: Documentation | Core concepts > Actions
  所属栏目: object-monitors
  抓取时间: 2026-12-02
-->
# 操作

:::callout{theme="warning" title="弃用"}
对象监控已被 [Automate](/docs/foundry/automate/overview/) 取代。Automate 是一款完全向后兼容的产品，为平台中的所有业务自动化提供统一入口。
:::

当对象监控触发或恢复时，操作可能会自动运行。

## 配置操作

订阅者可以配置操作，以便在出现新的监控触发活动事件时运行。评估完成后，监控将自动提交该操作。如果多个用户配置了操作，则会分别为每位用户运行操作。


## 受影响对象

对于事件条件，可以将监控检测到的对象集合作为对象集合参数传递给操作。在[监控配置](/docs/foundry/object-monitors/create_new_object_monitor/#create-from-object-monitors-application)页面的 **操作** 选项卡中，应将该参数配置为接受一个与所监控对象类型相同的 `ObjectSet<>`。届时将可以选择用于提供对象集合的选项。


:::callout{theme="warning"}
此对象集合不能用作操作通知的输入；只有配置该操作效果的用户才能访问该次监控执行所受影响的对象集合。
:::

## 操作可见性设置

并非所有操作都适合与对象监控配合使用。在本体管理器中配置操作类型后，可以禁用该操作在对象监控中的显示。创建操作类型后，点击 **操作类型** 列表中的该操作类型以查看其详情，然后点击左侧面板中的 **安全与提交条件** 选项卡。接着，找到 **前端使用方** 部分，并关闭“允许对象监控提交此操作”开关。


## 权限

操作与订阅监控的特定用户关联。这意味着，配置操作的订阅者必须满足该操作的[提交条件](/docs/foundry/action-types/submission-criteria/)。

不能代表其他订阅者配置操作。

:::callout{theme="warning"}
由于操作代表特定用户运行，因此如果该用户取消订阅，或者该用户账户被禁用或删除，操作也将不再运行。
:::
