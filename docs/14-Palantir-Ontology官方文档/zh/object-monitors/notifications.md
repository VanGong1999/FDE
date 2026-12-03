<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-monitors/notifications/
  原文标题: Documentation | Core concepts > Notifications
  所属栏目: object-monitors
  抓取时间: 2026-12-02
-->
# 通知

对象监控的订阅者可以选择在监控出现新活动时接收通知。

所有订阅者默认启用通知，但可以为单个订阅者禁用通知。要禁用通知，请在对象监控应用中配置或编辑监控时，点击 **订阅者** 选项卡中的铃铛图标。


个人用户还可以配置希望如何接收来自对象监控的通知。您可以在监控配置模态框的 **通知** 选项卡中配置通知首选项；对于该用户订阅的所有监控，首选项均全局适用。


| 类别      | 活动类型          |
| ------------- | ----------------------- |
| `Triggered`   | [监控触发](/docs/foundry/object-monitors/activity/#monitor-triggered) |
| `Recovered`   | [监控恢复](/docs/foundry/object-monitors/activity/#monitor-recovered) |
| `Errors`      | [评估失败](/docs/foundry/object-monitors/activity/#evaluation-failed) |
| `Other info`  | [条件已编辑](/docs/foundry/object-monitors/activity/#condition-edited)、[已订阅](/docs/foundry/object-monitors/activity/#subscribed)、[已取消订阅](/docs/foundry/object-monitors/activity/#unsubscribed)、[已静音](/docs/foundry/object-monitors/activity/#muted)、[已取消静音](/docs/foundry/object-monitors/activity/#unmuted)、[已禁用](/docs/foundry/object-monitors/activity/#disabled) 或 [已启用](/docs/foundry/object-monitors/activity/#enabled) |

## 自定义通知内容

针对[监控触发](/docs/foundry/object-monitors/activity/#monitor-triggered)和[监控恢复](/docs/foundry/object-monitors/activity/#monitor-recovered)活动发出的通知可以进行自定义。在对象监控应用中配置或编辑监控时，您可以在 **通知** 选项卡中提供自定义通知配置。

### 模板化渲染

使用模板化渲染时，自定义内容（包括主题、正文、链接标签和链接目标）将直接以所提供的形式显示。如果需要，还可以在高级电子邮件配置中使用 HTML。可以在表单右侧查看平台内通知和电子邮件通知的预览。


### 基于函数的渲染

使用基于函数的渲染时，自定义内容由函数根据提供的通知返回类型返回。对于带有事件条件的监控，该函数可以接受被监控对象类型的一个 `ObjectSet<>`，从而可以直接提取有关监控检测到的对象的数据，并将其呈现在通知内容中。
