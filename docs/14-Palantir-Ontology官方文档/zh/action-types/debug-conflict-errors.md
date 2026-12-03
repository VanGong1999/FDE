<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/debug-conflict-errors/
  原文标题: Documentation | Action types > Debug conflict errors
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 调试冲突错误

本页介绍冲突错误的常见原因，以及如何减少工作流中的冲突失败。有关隔离级别以及平台如何检测冲突的背景信息，请参阅[一致性与隔离](/docs/foundry/action-types/consistency-guarantees/)。

## 常见原因

### 其他操作编辑了同一对象

如果另一个操作在当前操作运行期间更改了同一对象，当前操作可能会因 `Actions:ConcurrentModification` 或 `Actions:ObjectVersionChanged` 而失败。在[快照隔离](/docs/foundry/action-types/consistency-guarantees/#snapshot-isolation)模式下，平台会拒绝这些编辑，以避免覆盖另一个操作的更改。即使这些操作编辑的是不同属性，也同样适用。详细了解[冲突检查的工作方式](/docs/foundry/action-types/consistency-guarantees/#how-conflict-checks-work)。

**示例：** 假设你有一个包含两个属性 `priority` 和 `assignee` 的 `Ticket` 对象类型。你同时对同一个工单运行两个操作，两个操作都使用快照隔离：

* 操作 A 将 `priority` 从 `Low` 更改为 `High`。
* 操作 B 将 `assignee` 从 `Alex` 更改为 `Sam`。

操作 A 先提交。随后，操作 B 的冲突检查失败，因为该工单已发生更改，尽管操作 A 修改的是另一个属性。

要解决这些冲突，请执行以下操作：

* [为该操作配置自动重试](#configure-automatic-retries-for-the-action)。
* 重构工作流，以[协调编辑相同对象的操作](#coordinate-updates-to-the-same-objects)。
* 如果无法进行这些更改，请[考虑使用读已提交隔离模式](/docs/foundry/action-types/consistency-guarantees/#read-committed)。

### 底层数据源发生更新

当对象类型的底层数据源在操作运行期间更新时，该操作可能会因 `Actions:ObjectVersionChanged` 而失败。[冲突检查](/docs/foundry/action-types/consistency-guarantees/#how-conflict-checks-work)会跟踪整个对象类型的数据源更新。即使更新的数据源行与该操作编辑的对象不对应，该操作仍可能失败。

**示例：** 使用快照隔离的操作尝试更改工单 A 的 `assignee`。在该操作运行期间，一次数据源更新更改了工单 B 和 C 的 `priority`。即使工单 A 的值没有变化，编辑工单 A 的操作仍可能失败。

要解决这些失败，请执行以下操作：

* [为该操作配置自动重试](#configure-automatic-retries-for-the-action)。
* 在可行的情况下，重构工作流，使操作在数据源更新完成后运行，或降低数据源的更新频率。
* 如果无法进行这些更改，请[考虑使用读已提交隔离模式](/docs/foundry/action-types/consistency-guarantees/#read-committed)。

### 对象数据库执行维护

对象数据库会定期执行维护，以保持高效运行。对于接收大量编辑的对象类型，此类维护可能会运行得更频繁。在维护期间运行的操作可能会因 `Actions:ConcurrentObjectTypeModification` 或 `Actions:ObjectVersionChanged` 而失败。

维护也可能影响没有底层数据源的对象类型。

[为该操作配置自动重试](#configure-automatic-retries-for-the-action)。维护完成后，重试应当会成功。如果自动重试后仍持续发生这些失败，请联系 Palantir Support。

## 为操作配置自动重试

### 在操作类型上启用重试

在本体管理器中，打开操作类型的**功能**选项卡，并在**瞬时错误的重试模式**下选择一项设置。可选设置如下：

* **仅限不含外部调用的操作（默认）：** 仅重试不调用外部系统的操作。
* **所有操作：** 重试所有操作。
* **禁用：** 将首次失败返回给调用方。

即使请求是只读的，平台也会将 OSDK 访问归类为外部调用。因此，使用 OSDK 的 TypeScript v2 操作和基于 Python 函数的操作默认不会重试。如果这些操作遇到冲突错误，请考虑选择**所有操作**。

如果操作会发起可能无法安全重复的外部调用（幂等），请勿选择**所有操作**。例如，重试一个调用另一操作来编辑本体的 Webhook，可能会产生重复编辑。

详细了解[重试行为](/docs/foundry/action-types/consistency-guarantees/#retry-mode-on-transient-errors)。

启用重试后，平台最多会尝试运行该操作五次。如果冲突仍然存在，请参阅上述[常见原因](#common-causes)中的指导。在 Automate 或 API 客户端中增加重试次数，可能会延长延迟并增加系统负载，却无法解决根本原因。

## 协调对相同对象的更新

确定工作流编辑相同对象的所有方式，包括通过 [Workshop（低代码应用构建器）](/docs/foundry/workshop/actions-use/#use-an-action-within-workshop)、[OSDK](/docs/foundry/ontology-sdk/typescript-osdk/#apply-action)、[Actions API](/docs/foundry/api/v2/ontologies-v2-resources/actions/apply-action/) 和 [Automate](/docs/foundry/automate/effect-actions/) 提交的操作。通过上述任一客户端提交的操作都可能相互冲突。

### 查找错误详情

如果使用 Workshop，请在操作失败后查看错误提示。**错误名称**用于标识错误，**对象详情**可以帮助你找到受影响的对象。


如果使用 Automate，请打开自动化的**历史记录**选项卡，选择失败的事件，然后选择操作效果以[查看其执行详情](/docs/foundry/automate/history/#view-event-details)。跟踪记录会标记失败的操作执行。


在**详细信息**视图中，选择失败日志条目的**内容**字段，以打开其[日志详细信息](/docs/foundry/aip-observability/service-logs-and-debugging/)]。此示例显示 `Actions:ObjectVersionChanged`，HTTP 状态为 `409`。


如果你正在构建 OSDK 应用程序或调用 Actions API，请检查操作请求返回的错误。在此示例中，API 返回 `ObjectChanged`，错误代码为 `CONFLICT`，HTTP 状态为 `409`。


### 调查冲突来源

在本体管理器的对象类型 **数据源** 选项卡上[启用**跟踪用户编辑历史记录**](/docs/foundry/object-edits/user-edit-history/)。使用 Workshop（低代码应用构建器）或对象视图中的[**编辑历史记录**组件](/docs/foundry/workshop-widgets/edits-history/)，查找失败操作运行期间对同一对象所做的编辑。这有助于确定是哪一个成功执行的操作导致了冲突。请显示所有属性，因为即使编辑的是其他属性，也可能引发冲突。操作也可以[写入用户未更改的属性](/docs/foundry/action-types/consistency-guarantees/#what-counts-as-a-write-to-a-property)，例如映射到带默认值参数的属性。

编辑历史记录仅记录启用后所做的编辑，不包括底层数据源的更新。

### 逐个运行针对同一对象的操作

如果你正在构建 OSDK 应用程序或直接调用 Actions API，请等待每个会编辑同一对象的操作执行完毕后，再提交下一个操作。

如果你使用的是 Automate，请选择与操作重叠情况相符的设置：

* **一个事件中有多个效果：** 将每个操作分别放入一个效果中，并[按顺序运行这些效果](/docs/foundry/automate/effect-settings/#concurrency)]。在一个效果的 **已配置操作** 下添加多个操作，无法保证它们的执行顺序。
* **一个自动化产生多个事件：** 在**条件**页面上展开**高级设置**，启用[**将效果执行加入队列**](/docs/foundry/automate/condition-settings/#queue-effect-executions)]。每个事件都会等待前一个事件完成。如果同一事件内的效果会编辑相同对象，也应将这些效果配置为顺序执行。
* **一个工作流中包含两个自动化：** 配置[自动化依赖关系](/docs/foundry/automate/automation-dependencies/)]，以便在第一个自动化完成后触发第二个自动化。

### 合并更新同一对象的操作

如果工作流中的多个操作会编辑同一对象，请考虑将它们合并为一个操作。如果合并后的操作需要读取其自身产生的编辑，请使用[暂存写入](/docs/foundry/action-types/consistency-guarantees/#write-modes)]。目前，使用暂存写入的操作类型仅支持旧版隔离模式。进一步了解[当前暂存写入行为](/docs/foundry/action-types/consistency-guarantees/#current-staged-writes-behavior)]。

例如，某个项目包含三个任务，其 `status` 均设置为 `Open`。工作流针对每个任务运行一个操作，将其标记为 `Completed`，并更新项目的 `completedTaskCount`。这三个操作均作用于并编辑同一个项目，因此可能相互冲突。

将它们合并为一个使用暂存写入、由函数支持的操作，使其：

1. 将三个任务全部标记为 `Completed`。
2. 查询项目中有多少任务已完成。
3. 将项目的 `completedTaskCount` 设置为第 2 步的结果。由于该操作使用暂存写入，查询会包含第 1 步标记的三个任务，因此数量为 `3`。

## 避免导致冲突的模式

检查工作流中是否存在以下模式：

* **避免同时运行会编辑同一对象的操作。** 即使这些操作修改不同的属性，或来自不同的应用程序，也可能相互冲突。可以[逐个运行这些操作](#run-actions-on-the-same-object-one-at-a-time)]，或[将它们合并为一个操作](#combine-actions-that-update-the-same-object)]。
* **避免在对象类型的底层数据源更新期间运行操作。** 尽可能等待这些更新完成后再提交操作，或降低数据源的更新频率。
