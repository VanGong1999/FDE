<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/persisted-scenario/
  原文标题: Documentation | Ontology building > Store scenario metadata as objects
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# 将场景元数据存储为对象

:::callout{theme="neutral" title="Beta"}
本体场景仍处于[测试阶段](/docs/foundry/platform-overview/development-life-cycle/)]，可能尚无法在您的租户（Palantir 实例）中使用。如需使用本体场景接口，请联系 Palantir Support。
:::

您可以在本体中定义并存储场景元数据，其中每个对象代表一个场景，从而创建一个**持久化**场景。

场景存储在本体中后，即可共享和协作。团队可以并排比较多个持久化场景，添加包括描述和作者在内的丰富元数据，并将场景链接到相关对象以便组织管理。持久化场景继承 Foundry 的权限和治理模型，确保实施适当的访问控制，并为决策流程建立持久、可追溯的审计记录。

## 配置场景对象类型

如需在 Ontology Manager 中配置场景对象类型，请按照以下步骤操作：

1. 在 Ontology Manager 中，导航至 **Object types** 选项卡，然后选择 **+ New object type**。

2. 按照配置向导操作。在第 3 步（**Properties**）中，选择 **Add** 一个接口，然后搜索 **Ontology Scenario** 接口。确保将 **Scenario Reference** 映射到对象类型的主键，然后完成其余步骤。<br><br>
    <br><br>

3. 新对象类型创建完毕后，打开 **Properties** 选项卡，确认 **Primary Key** 属性的值类型已设置为 **Scenario Reference**。

4. **Expiration Time** 接口属性控制场景的过期时间。如果未设置过期时间，场景将在[默认生存时间](/docs/foundry/ontology/overview-ontology-scenario/#time-to-live)后过期。您可以添加一个基础类型为 **Timestamp** 的属性，并将其映射到 **Expiration Time** 接口属性，以修改过期时间。任何更新此时间戳属性的操作也会同步更新场景的过期时间。请注意，过期时间距离当前时间不得超过 31 天。

5. 根据需要，可添加其他属性来存储有关场景的元数据，例如 **Created By** 或 **Description**。保存配置并等待初始同步完成。

## 配置创建/保存操作

1. 在 Ontology Manager 中找到您的场景对象类型。如果初始设置期间未配置 **Create Object** 操作，请在 **Action types** 卡片中选择 **+ New** 以创建一个操作。

2. 在 **Create Object** 操作配置中，添加一个类型为 **String** 的额外参数。在 **Constraints** 卡片中，将其值类型设置为 **Scenario Reference Value**。然后关闭 **Visibility** 开关，以向最终用户隐藏该参数。<br><br>
    <br><br>

3. 在操作配置页面的 **Rules** 选项卡中，确保 **Unique ID** 属性已映射到新的 **Scenario Reference** 参数。<br><br>
    <br><br>

## 持久化现有临时场景

继续操作前，请确保已完成[临时场景配置教程](/docs/foundry/ontology/temporary-scenario/)。设置好第一个临时场景后，请在 Workshop 中按照以下步骤操作：

1. 向应用程序中添加一个 **Button Group** 控件，用于保存场景。

2. 将按钮的操作设置为场景对象类型上配置的 **Create Object** 操作。

3. 在 **Default Value** 配置中，将 **Scenario Reference** 参数设置为由 **Scenario Manager** 小组件生成的 Active Scenario 变量填充。<br><br>
    <br><br>

## 创建新的场景对象

在 Workshop 中进行以下调整，以显示持久化场景：

1. 在 **Create or Save Scenario** 操作中，**Scenario reference** 参数无需设置默认值；执行操作时将自动生成该值。

2. 将 **Scenario Manager** 小组件替换为 **Object List** 小组件（或任何其他对象显示小组件），并将其配置为列出持久化的场景对象。

3. 将 **Scenario Object Type** 设置为新添加小组件的数据源。<br><br>
    <br><br>

4. 将 **Active Scenario** 变量替换为 **Object-backed scenario** 变量，并将其值设置为 **Object List** 小组件中的 **Active Object**。你还应更新其他小组件中的变量选择。<br><br>
    <br><br>

## 控制对持久化场景的访问并进行治理

如需控制谁可以查看和编辑持久化场景，并管理审查工作流，请使用对象属性、[对象安全策略](/docs/foundry/object-permissioning/object-security-policies/)和[操作提交条件](/docs/foundry/action-types/submission-criteria/)。之所以可以使用这些控制项，是因为每个持久化场景都由一个对象表示。

例如，团队可以配置如下场景审批工作流：

* 场景所有者可以查看自己的场景，并将草稿提交审查。
* [审批组](/docs/foundry/security/users-and-groups/#groups)的成员可以查看所有场景，并批准或拒绝正在审查中的场景。
* 其他用户无法查看持久化场景对象。

具体操作如下：

1. 在 Ontology Manager 中，向场景对象类型添加以下属性：

   * **Created By：** 标识场景所有者。
   * **Status：** 跟踪场景处于 `Draft`、`In review`、`Approved`或 `Rejected` 状态。
   * **Reviewed By：** 可选，记录审查者。
   * **Reviewed At：** 可选，记录审查发生的时间。<br><br>
      <br><br>
     在 **Create Object** 操作中，使用操作规则将 **Created By** 设置为 **Current user**，并将 **Status** 设置为静态值 `Draft`。<br><br>
      <br><br>

2. 导航至场景对象类型上的 **Security** 标签页，并配置对象安全策略，使满足以下任一条件时允许访问：

   * 当前用户的 ID 与场景对象的 **Created By** 属性匹配。
   * 当前用户的组 ID 包含审批组。

   定义策略时，应使用审批组稳定的组 ID 而非名称来引用该组，这样即使组被重命名，策略也不会受到影响。用户还必须具有查看场景对象类型定义的权限。<br><br>
    <br><br>

3. 将场景对象类型配置为 **仅允许通过操作进行编辑**。然后为每个允许的状态转换分别创建操作：

   | 操作 | 结果 | 提交条件 |
   | --- | --- | --- |
   | **提交审核** | 将 `Draft` 状态更改为 `In review`。 | 当前用户与 **Created By** 匹配，且当前状态为 `Draft`。 |
   | **批准场景** | 批准场景，将 `In review` 状态更改为 `Approved`，并可选择填写 **Reviewed By** 和 **Reviewed At**。 | 当前用户的组 ID 包含审批组，且当前状态为 `In review`。 |
   | **拒绝场景** | 将 `In review` 状态更改为 `Rejected`，并可选择填写 **Reviewed By** 和 **Reviewed At**。 | 当前用户的组 ID 包含审批组，且当前状态为 `In review`。 |

   对于 **Approve scenario** 操作，您还可以向该操作添加一个 **Apply Scenario** 规则，使审批和[合并场景](/docs/foundry/ontology/merge-scenario/)通过同一个受治理的操作完成。
