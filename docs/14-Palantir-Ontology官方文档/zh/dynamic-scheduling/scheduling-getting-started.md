<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/dynamic-scheduling/scheduling-getting-started/
  原文标题: Documentation | Dynamic Scheduling > Getting started
  所属栏目: dynamic-scheduling
  抓取时间: 2026-12-02
-->
# 入门

以下指南提供了实现动态调度工作流初始版本的步骤。有关更多信息，请查阅各节引用的文档。

## 1. 创建核心本体对象

要构建动态调度工作流，您必须创建以下核心对象类型：

* 创建一个 `Schedule` 对象类型。它表示要为其分配资源的事件、任务分配或时段。例如，您的 `Schedule` 对象类型可以是 `Maintenance Tasks`，这些对象需要分配给 `Technicians`。
  * 该对象类型必须包含用于保存外键的属性，以便与资源对象类型建立关系。
  * 该对象类型可以包含一个 `fixed duration` 布尔属性，用于规定是否强制执行 `Schedule` 的静态持续时间。
  * 您必须为此对象启用编辑，因为在整个过程中都需要编辑开始/结束/持续时间及其与资源的关系。
* 创建一个或多个资源对象类型，表示要分配到调度中的资源。例如，需要在某项任务（`Technician`）上工作的人员。
* 在 `Schedule` 对象类型与不同的 `Resource` 对象类型之间创建链接。
* 为每个 `Schedule` 创建一个保存处理程序操作。有关更多信息，请参阅[拖放](/docs/foundry/dynamic-scheduling/scheduling-drag-and-drop/)。
  * 保存处理程序必须修改 `Schedule` 对象上的以下参数。每个参数都必须标记为可选。
    * 资源 ID（指向资源对象的外键）
    * 开始时间
    * 结束时间
  * 操作中的参数 ID 必须与调度对象类型中使用的属性 ID 完全匹配（例如，如果属性为 `start_time`，则参数 ID 也必须为 `start_time`）。

有关每种对象类型的模式，请参阅[动态调度本体原语文档](/docs/foundry/dynamic-scheduling/scheduling-ontology-primitives/)了解更多信息。

## 2. 在 Workshop（低代码应用构建器）中配置组件

核心对象创建完成后，您现在可以配置该组件以在 Workshop 中使用。

调度甘特图配置至少需要：

* **时间轴数据：** 用于定义图表全局边界的开始和结束时间戳。
* **行数据：** 与图表各行对应的 `Resource` 对象。
* **输入数据（Pucks）：** 至少包含一个调度层，其中：
  * **调度对象集：** 此层的 `Schedule` 对象。
  * **链接资源属性：** 将每个 `Schedule` 对象链接到 `Resource` 对象的属性。
  * **开始时间属性**和**结束时间属性：** 定义每个 `Schedule` 对象开始时间和结束时间的属性。
  * **保存处理程序操作：** `Schedule` 对象对应的保存处理程序操作。
    * 您应在配置选项中，使用下拉列表中该组件提供的参数来指定默认保存处理程序操作参数。

有关更多信息，请参阅[调度甘特图组件文档](/docs/foundry/dynamic-scheduling/scheduling-gantt-chart-widget/)。
