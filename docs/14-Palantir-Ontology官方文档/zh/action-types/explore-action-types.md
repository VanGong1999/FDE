<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/action-types/explore-action-types/
  原文标题: Documentation | Action types > Explore other action types
  所属栏目: action-types
  抓取时间: 2026-12-02
-->
# 探索其他操作类型

[入门](/docs/foundry/action-types/getting-started/)]教程构建了其中一种操作类型：修改单个对象上的属性的规则。操作类型能够表达的内容远不止属性编辑。同一配置界面还可用于创建和删除对象、管理对象之间的链接、在函数中运行自定义逻辑、调用外部系统、通知用户、触发构建，以及合并场景编辑。

本页将介绍每项能力，说明何时使用，并链接至相应的参考文档。后续示例沿用[入门](/docs/foundry/action-types/getting-started/)]教程中的 `Demo Ticket` 对象类型，因此您可以在同一个本体中继续操作。

## 前置条件

* 完成[入门](/docs/foundry/action-types/getting-started/)]教程。其中涵盖了创建向导、参数和提交条件；本页其余内容均以您已掌握这些概念为前提。
* 确认您计划更改的对象类型已[配置为支持编辑](/docs/foundry/object-link-types/allow-editing/#set-up-the-prerequisites)]。

## 在哪里配置规则

以下能力均通过规则配置，而规则可以在两个位置添加。

创建向导用于配置新操作类型的第一条规则。在**操作类型**步骤中，打开**对象**选项卡，选择对象类型，然后在**对象操作**下选择该操作所做的更改。在**映射**步骤中，选择要包含的属性。[入门](/docs/foundry/action-types/getting-started/)]教程详细介绍了这一流程。


对于已经存在的操作类型，请在[本体管理器](/docs/foundry/ontology-manager/overview/)]中打开该操作类型，选择**规则**选项卡，然后选择**添加新规则**以选择所需规则。本页介绍的每条规则都可以在这里添加。


单个操作类型可以组合多条规则。[函数规则](#run-custom-logic-with-a-function)]是例外：它不能与其他本体规则组合。

## 选择规则

| 目标 | 要添加的规则 | 了解更多 |
|--- | --- | --- |
| 创建新对象 | **创建对象** | [创建和删除对象](#create-and-delete-objects) |
| 仅在用户未提供对象时创建对象 | **创建或修改对象** | [创建和删除对象](#create-and-delete-objects) |
| 删除现有对象 | **删除对象** | [创建和删除对象](#create-and-delete-objects) |
| 关联两个对象或移除对象之间的关系 | **创建链接**或**删除链接** | [管理对象之间的链接](#manage-links-between-objects) |
| 表达规则无法描述的逻辑 | **运行函数** | [使用函数运行自定义逻辑](#run-custom-logic-with-a-function)] |
| 向 Foundry 外部的系统发送请求 | **Webhook** | [使用 Webhook 调用外部系统](#call-an-external-system-with-a-webhook)] |
| 在应用任何编辑之前调用外部系统 | **回写 Webhook** | [使用 Webhook 调用外部系统](#call-an-external-system-with-a-webhook)] |
| 告知用户发生了变更 | **通知** | [在操作应用时通知用户](#notify-users-when-an-action-is-applied)] |
| 在操作应用时重新计算数据集 | **调度** | [触发构建](#trigger-a-build)] |
| 提交场景中暂存的编辑 | **应用场景** | [合并场景编辑](#merge-scenario-edits)] |
| 更改实现接口的任意类型的对象 | 接口规则 | [对接口执行操作](#act-on-interfaces)] |

有关[规则](/docs/foundry/action-types/rules/)]的参考文档详细介绍了每条规则。

## 创建和删除对象

入门教程会修改用户选择的对象。如果要改为创建新工单，请添加**创建对象**规则并选择 `Demo Ticket` 对象类型。对象类型的主键（在本例中为 `Ticket ID`）是一项必填属性，必须填写。通过选择**添加属性**，添加新对象所需的其他属性，例如 `Title`、`Status` 和 `Priority`。

每添加一项属性，系统都会自动创建一个同名参数，并将该属性映射到此参数。您也可以选择将属性映射到对象引用参数的某个属性、用户无法更改的静态值，或是当前用户或提交时间。有关所有映射选项，请参阅[值与参数](/docs/foundry/action-types/rules/#values-and-parameters)]。

另外两条相关规则涵盖了其余情况：

* **创建或修改对象：** 修改对象引用参数中提供的对象。如果未提供对象，则会创建一个新对象，其主键可以是自动生成的唯一 ID，也可以是用户提交的主键。
* **删除对象：** 删除对象引用参数中提供的对象。此规则不能引用同一操作创建的对象。

:::callout{theme="warning"}
当操作类型包含多条规则时，Foundry 会将这些规则编译为针对每个对象的单次编辑，因此规则顺序会影响结果，且部分组合不受支持。在一个操作类型中组合创建、修改和删除规则之前，请查看[无效组合](/docs/foundry/action-types/rules/#invalid-combinations)]。
:::

## 管理对象之间的链接

操作不仅可以维护对象的属性，也可以维护对象之间的关系。所需规则取决于[链接类型](/docs/foundry/object-link-types/link-types-overview/)的基数。

对于多对多链接类型，添加 **创建链接** 规则来关联通过对象引用参数传入的两个对象，或添加 **删除链接** 规则来移除它们之间的关系。

对于一对一或一对多链接类型，关系存储在对象的外键属性中。请使用 **修改对象** 规则设置或清除该属性，而不要使用链接规则。

您也可以在单个操作中创建一个对象及其多对多链接。配置 **创建对象** 规则，并为其选择包含多对多链接类型的对象类型，然后在 **添加属性** 下方选择 **添加链接**，以选择链接类型并配置链接。

## 使用函数运行自定义逻辑

规则以声明式映射描述编辑，但这并不总能满足所有需求。当您需要修改与用户所选对象链接的所有对象、根据读取多个对象的业务逻辑计算属性值，或创建多种类型的对象并将其链接在一起时，可以使用 [本体编辑函数](/docs/foundry/functions/edits-overview/)] 为操作提供支持。

添加单个 **运行函数** 规则，然后选择已发布的函数及要使用的版本。该函数的每个输入都会在操作类型上创建为参数，之后可以像约束其他参数一样对其进行约束。**运行函数** 规则不能与其他 [本体规则](/docs/foundry/action-types/rules/#ontology-rules)] 结合使用，因为仅凭函数代码就能表达这些规则的全部功能。

请按照 [基于函数的操作教程](/docs/foundry/action-types/function-actions-getting-started/)] 了解完整流程，其中包括如何 [更改操作引用的函数版本](/docs/foundry/action-types/function-actions-getting-started/#changing-function-version)]。默认情况下，操作会继续使用您选择的版本。您也可以启用 [自动升级](/docs/foundry/action-types/function-actions-getting-started/#auto-upgrades)]，改为在运行时解析版本范围；启用前，请查看其中所述的权限与破坏性变更之间的权衡。

## 使用 Webhook 调用外部系统

当 Foundry 外部的系统是某个流程部分的事实来源时，Webhook 规则会在应用操作期间向该系统发送请求。操作参数可以作为输入传递给 Webhook。

有两种规则可以发送请求，添加哪条规则决定了请求的执行时间：

* **Webhook：** 请求在对象编辑应用后发送。请从 **副作用** 组中添加此规则。一个操作类型可以包含多条此类规则；如果请求失败，不会向最终用户显示失败，而用户此时可能已经看到了成功消息。
* **回写 Webhook：** 请求在评估其他任何规则之前发送。请从 **外部请求** 组中添加此规则。如果请求失败，不会应用任何编辑，最终用户会看到失败信息。一个操作类型只能包含一条此类规则，其 [输出参数](/docs/foundry/action-types/webhooks/#output-parameters)] 可供后续规则使用。

在规则中选择 Webhook 之前，该 Webhook 必须已存在于 [数据连接](/docs/foundry/data-connection/webhooks-setup/)] 中。请按照 [设置 Webhook](/docs/foundry/action-types/set-up-webhook/)] 中的步骤进行配置，并查看 [Webhook](/docs/foundry/action-types/webhooks/)]，了解输入参数、输出参数和身份验证选项。

## 在操作应用时通知用户

**通知** 规则会告知用户操作已应用。收件人可以是固定的一组用户，也可以根据对象参数的某个属性动态确定；通知内容可以是引用操作参数的模板。根据各自的通知偏好，每位收件人会收到平台内推送通知、电子邮件或两者。

通知会在操作的所有编辑均应用后发送，但通知内容是根据这些编辑发生前的本体状态生成的。请参阅 [设置通知](/docs/foundry/action-types/set-up-notification/)] 中的示例，并查看 [通知](/docs/foundry/action-types/notifications/)]，了解所有收件人和内容选项。

## 触发构建

**调度** 规则会在操作应用时触发某个 [调度](/docs/foundry/data-integration/schedules/)] 的构建。请从 **高级** 组中添加此规则。这样，本体中的最终用户工作流就可以将重新计算数据集作为操作的一部分。该调度必须处于 [项目范围模式](/docs/foundry/data-integration/schedules/#project-scope)]。

包含调度规则的操作类型会在构建开始后应用其本体编辑，而不会等待构建完成。请查看 [触发调度构建](/docs/foundry/action-types/trigger-schedule-build/)]，了解如何向参数化调度传递值，以及如何将生成的调度运行 RID 记录到对象上。

## 合并场景编辑

在 [场景](/docs/foundry/ontology/overview-ontology-scenario/)] 内进行的编辑仅存在于该场景的沙箱中，不会影响主本体。合并操作会将所有暂存的编辑作为一个事务提交。合并操作需要一个 **场景** 参数，用于保存该场景的 RID；该值通常通过 Workshop（低代码应用构建器）变量或本体 SDK 应用程序传入。

创建合并操作有两种方式：

* 创建新的操作类型，并在创建向导中选择 **场景** 选项卡，然后通过添加相关的 **对象类型** 和 **链接类型** 定义合并范围。
* 在现有操作类型的 **规则** 选项卡中，添加 **应用场景** 规则。

无论采用哪种方式，都请使用操作类型的 **安全与提交条件** 选项卡定义哪些用户有权运行合并。请查看 [合并场景](/docs/foundry/ontology/merge-scenario/#configure-the-merge-action)]，了解完整配置。

:::callout{theme="neutral" title="测试版"}
本体场景仍处于[测试版](/docs/foundry/platform-overview/development-life-cycle/)开发阶段，您当前的订阅中可能尚不可用。请联系 Palantir 支持团队申请场景访问权限。
:::

## 对接口执行操作

每项本体编辑都有专用的接口规则：

* **创建接口对象**
* **修改接口对象**
* **删除接口对象**
* **在接口对象上创建链接**
* **在接口对象上删除链接**

每条规则都适用于实现该接口的任何对象类型，而非某个特定对象类型。修改和删除规则以接口引用参数取代对象引用参数。请参阅 [对接口执行操作](/docs/foundry/action-types/actions-on-interfaces/)。

## 在规则中映射结构体属性

结构体属性的值来自结构体参数，该参数的嵌套字段与属性的字段一一对应。在规则内映射该属性，并确保所有字段均已映射。请参阅 [对结构体执行操作](/docs/foundry/action-types/actions-on-structs/)。

## 后续步骤

* [通过测试运行验证操作类型。](/docs/foundry/action-types/test-run/)]
* [查看完整的规则参考。](/docs/foundry/action-types/rules/)]
* [使用参数界定用户可提交的内容。](/docs/foundry/action-types/parameter-overview/)]
* [通过提交条件限制操作的适用时机。](/docs/foundry/action-types/submission-criteria/)]
* [在平台中的其他位置使用操作。](/docs/foundry/action-types/use-actions/)]
