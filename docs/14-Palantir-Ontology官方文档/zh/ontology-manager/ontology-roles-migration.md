<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology-manager/ontology-roles-migration/
  原文标题: Documentation | Ontology Manager > Ontology roles migration [Legacy]
  所属栏目: ontology-manager
  抓取时间: 2026-12-02
-->
# 本体角色迁移 \[Legacy]

:::callout{theme="warning" title="Legacy"}
本页介绍的是一种旧版流程，该流程已不再是本体资源权限管理的最新方法。现在可以使用 Compass 文件系统为本体资源[授予权限](/docs/foundry/object-permissioning/ontology-permissions/)。如需迁移，请[查看迁移指南。](/docs/foundry/ontology-manager/migrate-to-project-based-permissions/)
:::

[本体角色](/docs/foundry/object-permissioning/ontology-permissions-legacy/#ontology-roles)是一种用于本体资源的旧版授权模型，用于取代[数据源派生权限](/docs/foundry/object-permissioning/ontology-permissions-legacy/#datasource-derived-permissions)。本体角色适用于对象类型、链接类型和操作类型，这些资源统称为“本体资源”。要使用本体中的最新功能（包括共享属性类型、接口等），必须使用本体角色。自 2023 年 9 月以来创建的所有新租户（Palantir 实例）默认都使用本体角色。

本体角色允许你直接在每个本体资源及其元数据上授予角色。所有元数据权限均在本体管理器中管理。本体角色允许你将本体资源（例如 `Aircraft` 对象类型）与其*数据*（例如[对象实例](/docs/foundry/object-link-types/object-types-overview/)，如表示为本体对象的特定飞机，以及链接实例）解耦；这些数据实例仍受其输入数据源权限的约束。详细了解[本体权限](/docs/foundry/object-permissioning/ontology-permissions-legacy/)。

每个本体都关联到一个或多个 [Foundry 组织](/docs/foundry/security/orgs-and-spaces/#organizations)。

有关角色权限的详细信息，请参阅[本体角色文档](/docs/foundry/object-permissioning/ontology-permissions-legacy/#ontology-roles)。

:::callout{theme="warning"}
迁移到本体角色的每个对象类型、链接类型和操作类型，都会为所有有权访问该特定本体的用户授予查看权限。因此，本体资源信息对该本体的所有用户都是可访问的。
:::

将本体资源迁移到本体角色不需要遵循明确的顺序，因此可以混用使用[数据源派生权限](/docs/foundry/object-permissioning/ontology-permissions-legacy/#datasource-derived-permissions)的对象类型和使用本体角色的其他对象类型。因此，针对此迁移，我们将 `able to edit an object type` 定义如下：

* **使用数据源派生权限的对象类型：** 用户对相应对象类型的输入数据源拥有 `Editor` 权限。
* **使用本体角色的对象类型：** 用户对对象类型拥有 `Ontology Editor` 权限，并且不需要对输入数据源拥有任何权限。此权限仅允许编辑本体资源及其元数据，不会授予对数据/数据源本身的任何权限。访问对象*数据*（而非*元数据*）仍受输入数据源所授予权限的约束。

## 迁移到本体角色

如果你的租户（Palantir 实例）已启用本体角色，但你尚未将拥有的本体资源迁移到角色授权模型，你将在本体管理器中看到一条横幅，提示你进行迁移。
此外，在查看本体资源表时，你可以筛选出由你拥有且仍使用“与后端数据源具有相同权限”的资源。

本体角色尚未适用于所有 Foundry 租户（Palantir 实例）。如果你无法使用本体角色，请联系 Palantir 支持团队。

### 前提条件

要执行迁移，用户必须拥有以下权限：

1. 在 Foundry 本体中进行更改的权限。

2. 针对每个单独资源的以下权限：

   * 对于对象类型，用户必须对输入数据源拥有 `Owner` 权限。
   * 对于一对多链接类型，用户不需要额外权限。只需对链接类型中引用的两个对象类型均拥有 `Viewer` 权限，并且用户必须是该链接类型本身或本体（Ontology）层面的 `Owner`。
   * 对于多对多链接类型，用户还必须对该链接类型的输入数据源拥有 `Owner` 权限。
   * 操作类型不需要额外权限。

:::callout{theme="warning"}
迁移到本体角色后，修改操作类型需要额外权限](/docs/foundry/object-permissioning/ontology-permissions-legacy/#permissions-for-editing-action-types)。要以角色方式修改操作类型，您需要对该操作类型所编辑的任何对象类型以及该操作类型本身拥有权限。
:::

### 迁移通知

迁移到本体角色通过 [Upgrade Assistant](/docs/foundry/upgrade-assistant/overview/) 进行管理。Upgrade Assistant 中有一项专门的任务会显示必须迁移的本体资源列表，以及拥有执行迁移权限的分配对象。从 Upgrade Assistant 打开某个资源后，用户会进入该资源的 **Security** 选项卡，在 Ontology Manager 应用中完成迁移。

如果用户拥有设置本体角色的权限，尚未迁移的本体资源会显示在 **Security** 选项卡下的迁移界面中，以便首次设置本体角色。本体资源迁移完成后，本体角色选择器会显示在 **Security** 选项卡下，并可由 `Ontology Owners` 更新。

### 使用 Ontology Manager 迁移

迁移本体资源（对象类型、操作类型、链接类型）到角色有两种方式：对本体资源进行[批量迁移](#bulk-migration-of-ontology-resources)，或对所有本体资源[逐个迁移](#one-by-one-migration-for-all-ontology-resources)。

#### 本体资源的批量迁移

您可以将本体资源批量迁移到角色。请在继续之前查看[前提条件](#prerequisites)。每次只能迁移 500 个资源。

要进行批量迁移，请进入 Ontology Manager 中的 **Advanced**，在 Migrations 区域选择 **continue with migration assistant**。

迁移向导将出现，并包含以下步骤。

1. **选择资源：** 选择所有希望应用相同角色的对象类型、链接类型或操作类型。下图展示了迁移向导中的资源选择界面：<br><br>
    <br><br>
2. **关联资源：** 仅当存在可迁移的关联资源（链接类型或操作类型）时，才会显示此步骤。
3. **分配角色：** 您可以手动设置希望分配给这些对象类型的群组/用户以及默认角色。目前角色迁移器尚不支持批量推荐角色。我们强烈建议在授予角色时优先使用 **user groups** 而非 **users**。迁移操作类型时，只向对所引用的对象类型以及该操作类型部署到的所有用例拥有充分上下文的用户授予权限。
4. **摘要：** 查看摘要，确认迁移带来的影响，然后完成迁移以应用角色。

:::callout{theme="danger" title="迁移到本体角色不可撤销"}
当您确认迁移带来的影响时，即表示您认可：此前从后端数据源派生的权限将被新授予的角色授权覆盖，且该迁移不可撤销。
:::

##### 批量迁移的例外情况

某些操作类型无法在不进行后续步骤的情况下批量迁移。

在以下情况下，操作类型无法迁移到角色：

* 该操作类型没有任何用于检查当前用户权限的提交条件。
  * 解决方案：在 Ontology Manager 中该操作类型的 **Security & Submission criteria** 选项卡（位于 **Submission criteria** 部分）内，添加一个基于当前用户的条件，然后保存至本体，再重新尝试迁移。
* 该操作类型由函数支持，必须先使用 `@edits decorators` 重新发布，然后才能进行迁移。
  * 解决方案：请参阅 [decorators](/docs/foundry/functions/decorators/#decorators) 文档中的步骤。

若要解决这些问题，请前往 **Action Types** 页面，并按 **Same permissions as backing datasource** 进行筛选，以显示因相关问题而尚未迁移的操作类型。解决所有未处理的问题后，对其余操作类型再次执行批量迁移。

#### 逐一迁移所有本体资源

在 Ontology Manager 主页上，选择要迁移的本体资源（对象类型、链接类型或操作类型），然后按 `Security setup` 至 `Same permissions as backing datasource` 以及 `permissions` = `owner` 进行筛选。

选择要迁移的实体，然后在页头选择 **Migrate to roles**，或在 Security 选项卡中选择 **Start using roles**。

迁移向导将显示两个建议的角色选项：**Datasource roles** 和 **Ontology admins and datasource roles**。这些选项允许用户使用并配置与其现有本体设置相匹配的角色。选择其中一个选项后，系统会预先填充建议角色列表；之后仍可更改这些角色。

* **Datasource roles：** 此选项会添加输入数据源上具有 `Editor` 或 `Owner` 角色的所有用户和用户组。
* **Ontology admins and datasource roles：** 此选项会根据[源自数据源的权限](/docs/foundry/object-permissioning/ontology-permissions-legacy/#type-specific-edit-permissions)，添加当前可以修改指定本体资源的所有用户。这些用户属于 `Ontology Administrators` 用户组，并在输入数据源上具有 Editor 或 Owner 角色。

下图显示了迁移向导中的角色建议：


选择所需的建议角色，查看建议的 [Ontology roles](/docs/foundry/object-permissioning/ontology-permissions-legacy/#ontology-roles) 以及对象类型的默认角色，并根据需要进行修改。接下来，查看摘要、确认相关影响，并完成迁移以应用这些角色。

下图展示了如何在迁移向导中分配角色：


##### 例外情况

如果出现以下情况，您可能无法尝试将操作类型迁移至 Roles：

* 该操作类型没有任何用于检查当前用户权限的提交条件。
  * 解决方案：在 Ontology Manager 中该操作类型的 **Security & Submission criteria** 选项卡（位于 **Submission criteria** 部分）内，添加一个基于当前用户的条件，然后保存至本体，再重新尝试迁移。
* 该操作类型由函数支持，必须先使用 `@edits decorators` 重新发布，然后才能进行迁移。
  * 解决方案：请参阅 [decorators](/docs/foundry/functions/decorators/#decorators) 文档中的步骤。

解决这些问题后，您就可以将操作类型迁移至 Roles。

#### 如果某些本体资源已不再需要

如果您不再需要某个需要操作的本体资源，可以使用[本体清理工具](/docs/foundry/ontology-manager/cleanup/)](https://www.palantir.com/docs/foundry/ontology/ontology-cleanup-tool)删除该资源。此工具可帮助您根据一组条件确定哪些对象类型可以安全删除（例如，数据源已移入回收站、弃用日期已过、索引失败、是否正在使用本体角色等）。

#### 迁移基于函数的操作类型

基于函数的操作类型要求对其后端函数进行迁移。Foundry 将尝试自动迁移函数，从而也允许您迁移该操作类型。不过，有些函数可能无法自动迁移，需要在函数中手动声明已编辑的对象类型。如果将操作类型迁移到本体角色后，基于函数的操作出现故障，请查看 [FAQ](#how-can-i-resolve-a-function-backed-action-that-is-failing-post-migration)](https://www.palantir.com/docs/foundry/ontology/ontology-faq)部分。

### 迁移常见问题

#### 对象感知型应用会发生哪些变化？

用户现在可能会在[本体管理器](/docs/foundry/ontology-manager/overview/)](https://www.palantir.com/docs/foundry/ontology/ontology-manager)中访问以前无法查看的对象类型和链接类型元数据，因为用户此前不具备对输入数据源的 `Viewer` 访问权限。这并不意味着用户将获得输入数据源中数据的访问权限；数据访问权限始终由这些数据源上的角色控制。用户能够查看哪些元数据，具体取决于其[本体角色](/docs/foundry/object-permissioning/ontology-permissions-legacy/#ontology-roles)](https://www.palantir.com/docs/foundry/ontology/ontology-roles)。

当对象类型完成迁移后，对象浏览器还会更新编辑对象视图时的权限检查。在迁移对象类型之前，用户需要加入 `Object View Administrators` 组，并拥有对输入数据源的 `Editor` 访问权限，才能编辑对象视图。对象类型迁移完成后，对象浏览器只会检查用户是否拥有对象类型本身的 `Ontology Editor` 权限。

#### 如何解决迁移后失败的基于函数的操作？

如果 Foundry 未能自动检测到某个本体编辑函数正在编辑的对象类型，该操作提交后将失败，并显示以下错误。


要解决此错误，请按照[函数文档](/docs/foundry/functions/edits-overview/)](https://www.palantir.com/docs/foundry/functions/overview)中的步骤操作。
