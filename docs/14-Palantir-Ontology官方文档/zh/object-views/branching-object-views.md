<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-views/branching-object-views/
  原文标题: Documentation | Object Views > Branching object views
  所属栏目: object-views
  抓取时间: 2026-12-02
-->
# 对对象视图进行分支化

## 概述

对象视图与全局分支集成，可支持在安全、隔离的环境中开发对象视图配置。本文档介绍如何在分支上使用对象视图，包括添加和修改资源、跨应用程序兼容性、合并要求、变基以及已知限制。

有关全局分支概念和工作流的通用信息，请参阅[全局分支文档](/docs/foundry/global-branching/overview/)。

## 添加、移除和修改资源

要将对象视图添加到分支，请在分支上使用[对象视图编辑器](/docs/foundry/object-views/config-object-views/#use-the-object-view-editor)保存对象视图版本。

对象视图支持两种与分支兼容的资源类型：

* **OV 管理的模块：** 捕获在分支上对对象视图所做的 Workshop 内容更改。每个完整对象视图选项卡、对象实例面板和对象集面板都会分别创建一个 OV 管理的模块。Workshop 应用程序中提供的所有分支感知功能，也都可以在对象视图内使用。
* **完整的对象视图选项卡：** 捕获对象视图选项卡的结构性更改，包括添加、删除、重命名、配置文件更改和可见性条件修改。

以下示例展示了 `Museum` 对象类型在某个分支上的不同资源。从上到下依次为：完整的对象视图选项卡资源、`Museum` 对象类型本身、完整对象视图的 **Museum History** 选项卡，以及[面板对象视图](/docs/foundry/object-views/config-panel-views/#object-instance-panels)。


你可以使用分支任务栏单独移除分支上的任意对象视图资源。移除完整的对象视图选项卡资源时，会自动从该分支中移除其所有关联选项卡。


## 跨应用程序兼容性

对象视图可以针对分支上本体（Ontology）的最新状态进行编辑，包括在分支上创建的对象类型和操作类型。也可以使用对象视图小部件，将分支化对象视图嵌入独立的 Workshop 应用程序中。在本体管理器的 **对象视图** 选项卡中，可以预览分支上的对象视图。

## 合并要求

### 可部署性检查

将分支上的对象视图部署到 `main` 之前，必须通过以下可部署性检查：

* **用户具有发布权限：** 必须具有[编辑对象视图的权限](/docs/foundry/object-views/config-overview/#permissions)。这与在 `main` 上发布新对象视图版本时执行的权限检查相同。

* **对象视图必须与 main 变基：** 合并之前，必须将分支上的每个对象视图资源与 `main` 上的最新更改进行变基。

* **未修改 Legacy 字段：** 验证分支上未修改新对象视图编辑器不支持的任何功能。此检查应当始终通过。如果检查失败，请联系 Palantir Support。

### 审批检查

对象视图使用[审批](/docs/foundry/global-branching/resource-protection-and-approval-policies/)来判断在分支上做出更改的用户是否拥有合并这些更改所需的权限。具体所需权限取决于对象视图所关联对象类型的[权限模型](/docs/foundry/object-permissioning/ontology-permissions/)。

#### 对象类型使用数据源派生权限

当对象类型使用[数据源派生权限](/docs/foundry/object-permissioning/ontology-permissions-legacy/#datasource-derived-permissions)时，贡献者或审批复核者必须具备：

* `View` 对对象类型的访问权限，以及 `Editor` 对其所有支持数据源的访问权限。
* [Control Panel](/docs/foundry/administration/enrollments-and-organizations-permissions/)] 中的 `Object View Admin` 应用权限。发布 Object Explorer 中的对象视图时需要此权限。在 `main` 上[发布新的对象视图版本](/docs/foundry/object-views/config-overview/#permissions)] 时，也需要相同的应用权限。

:::callout{theme="warning" title="合并时数据源权限的限制更为严格"}
上述数据源权限要求比分支之外使用的标准编辑权限检查更为严格。在 `main` 上编辑对象视图时，只需对对象类型的**任意**支持数据源拥有 `Editor` 角色权限。但从分支合并更改时，必须对**每个**支持数据源拥有 `Editor` 角色权限。
:::

#### 对象类型使用本体角色或基于项目的权限

当对象类型使用[本体角色](/docs/foundry/object-permissioning/ontology-permissions-legacy/#ontology-roles)]或[基于项目的权限](/docs/foundry/object-permissioning/ontology-permissions/)]时，贡献者或审批审阅者只需拥有对象类型的编辑访问权限。通常可通过本体角色下的 `Ontology Editor` 角色授予，或通过基于项目的权限下的 `Editor` 项目角色授予。对象类型的编辑访问权限已涵盖在 Object Explorer 中发布对象视图，因此无需单独授予 `Object View Admin` 应用权限。

#### 继承的项目审批策略

对象视图以及构成对象视图标签页和面板的 Workshop 模块，都是父对象类型的逻辑子级。如果对象类型受到[保护](/docs/foundry/global-branching/resource-protection-and-approval-policies/#resource-protection)]，且位于采用[项目审批策略](/docs/foundry/global-branching/resource-protection-and-approval-policies/#project-approval-policies)]的项目中，则该策略同样适用于对象视图及其模块。两者的审批请求都必须满足该策略，之后才能合并提案。

:::callout{theme="warning" title="从父对象类型继承保护机制"}
继承式资源保护功能正在开发中，很快就会发布。该功能上线后 whenever 父对象类型受到保护，将阻止直接编辑对象视图或其模块中的 `main`。在此之前，即使父对象类型受到保护，仍可在 `main` 上直接编辑对象视图及构成其标签页和面板的模块。
:::

## 变基与冲突解决

分支上的每个对象视图资源都必须在部署前与主分支进行变基。对象视图模块资源可以使用 [Workshop 变基](/docs/foundry/workshop/branching-integration/#rebasing-and-conflict-resolution)] 进行变基。[完整对象视图标签页资源](/docs/foundry/object-views/use-full-views-in-platform/)] 中的标签页配置更改必须与标签页内容更改分别进行变基。对完整对象视图进行变基时，[对象视图编辑器](/docs/foundry/object-views/config-object-views/#edit-object-view-tabs)] 的对象视图部分下方会显示一条通知消息。

对象视图变基对话框显示三列：

* 主分支状态
* 您的分支状态
* 拟定的变基结果

`main` 与您的分支之间没有冲突的更改将被自动接受并纳入结果。如果存在冲突，您必须针对每个受影响的标签页，选择保留 `main` 中的版本还是您分支中的版本。结果列会预览变基后的最终状态。在完成变基之前，您可以修改任何已自动接受的更改。

下面是对象视图变基对话框的示例。该示例展示了两项没有冲突且已自动接受的更改。检测到 `Louvre` 标签页的两处编辑之间存在冲突。


若要解决冲突，请选择分支或 `main` 版本。这样即可成功完成变基。您可以展开冲突所在行，查看可见性详情。


## 已知限制

[旧版对象视图选项卡](/docs/foundry/object-views/config-legacy-object-views/)]无法在分支上编辑。
