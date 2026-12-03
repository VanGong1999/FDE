<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-monitors/evaluation/
  原文标题: Documentation | Core concepts > Evaluation
  所属栏目: object-monitors
  抓取时间: 2026-12-02
-->
# 评估

:::callout{theme="warning" title="停用"}
对象监控已被 [Automate](/docs/foundry/automate/overview/) 取代。Automate 是一款完全向后兼容的产品，为平台中的所有业务自动化提供统一入口。
:::

对象监控由每个订阅者分别进行评估，操作的效果也由订阅者分别执行。这可以确保依赖用户属性的数据访问权限和操作验证均得到遵守，同时允许用户针对其各自的 工作流配置对象监控。

### 实时评估

某些输入和条件组合支持实时评估。支持实时评估的对象监控将持续接受评估。检测到变更后，通常会在几分钟内执行通知或操作。如果从管道构建中同步了大量变更，以这些对象作为输入的监控器及其后续操作或通知可能需要更长时间才能完成评估。

要支持实时评估，必须满足以下所有条件：

* 输入对象类型已迁移至本体配置中的 [Object Storage v2](/docs/foundry/object-backend/overview/#evolution-of-the-ontology-backend)。
* 输入对象类型包含的对象实例少于 1000 万个。如果某个条件正在实时评估期间，因新增对象而使对象类型超过此限制，则该监控器将无法完成评估。
* 输入对象集定义仅使用字符串精确匹配过滤器、数字范围或布尔属性。
* 输入对象集定义不包含链接对象属性或数组属性。
* 规则使用 [事件条件](/docs/foundry/object-monitors/condition/#event) 来检测添加到输入中的对象或从输入中移除的对象。

#### 调度监控器

:::callout{theme="neutral"}
实时评估仅适用于来自管道构建的变更。通过操作所做的变更可能需要最长七小时才能被对象监控检测到。要缩短这一时间，请在任何必须立即触发通知的操作中加入 [通知规则](/docs/foundry/action-types/set-up-notification/#add-a-notification)]。
:::

实时评估目前不支持调度监控器，但可以配置一个基于函数的操作，使对象监控在检测到特定时段内发生的事件时运行该操作，并使用 TypeScript 检测当前时间或日期。下面的代码片段展示了一个示例：

```typescript
@Edits(ObjectType)
@OntologyEditFunction()
public someEditFunction(): void {
    const currentTime = Timestamp.now()
    const currentHour = currentTimestamp.getHours();
    if (currentHour >= 0 && currentHour < 12) {
      // Perform edits
    }
}
```

### 非实时评估

无法进行实时评估的对象监控使用轮询机制进行评估。监控器保证会在上次评估后的 24 小时内完成评估。为了分散大量监控器的评估负载，无法明确指定基于轮询的评估具体在何时执行。基于轮询的监控器上次评估的时间会存储在对象监控应用界面的监控器概览面板中，并显示于该面板。

### 手动评估

非实时对象监控也可以从对象浏览器界面手动评估。此选项主要用于配置非实时监控器时进行测试。
