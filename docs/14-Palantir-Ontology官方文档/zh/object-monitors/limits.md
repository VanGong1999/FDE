<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-monitors/limits/
  原文标题: Documentation | Object Monitors [Sunset] > Monitoring limits
  所属栏目: object-monitors
  抓取时间: 2026-12-02
-->
# 限制

:::callout{theme="warning" title="停用"}
对象监控已被 [Automate](/docs/foundry/automate/overview/) 取代。Automate 是一款完全向后兼容的产品，为平台中的所有业务自动化提供统一入口。
:::

对象监控实施多项限制，以确保执行和触发效果具备良好性能。下表列出了这些限制及达到限制时的预期行为。

### 规模限制

| 描述 | 限制 | 达到限制时的行为 |
| --- | --- | --- |
| 监控每小时最多可触发的次数 | 12 | 监控将被自动禁用 |
| 监控每天最多可触发的次数 | 96 | 监控将被自动禁用 |
| 对象添加/移除条件的最大输入大小 | 100K | 保存监控时显示错误消息，或者在评估监控时，如果输入集合超过 100K 个对象，则显示运行时错误 |
| 单个监控的最大订阅者数量 | 30 | 保存监控时显示错误消息 |
| 实时执行的对象类型最大大小 | 10M | 保存监控时显示错误消息，或者在评估监控时，如果对象类型中的对象总数超过限制，则显示运行时错误 |
