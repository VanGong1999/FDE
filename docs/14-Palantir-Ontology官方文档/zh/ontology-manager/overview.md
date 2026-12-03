<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology-manager/overview/
  原文标题: Documentation | Ontology Manager > Overview
  所属栏目: ontology-manager
  抓取时间: 2026-12-02
-->
# 本体管理器

**本体管理器**（有时称为本体管理应用程序，或 OMA） enables you to 构建和维护组织的本体。你可以使用本体管理器开展与本体相关的各种活动，包括创建新的对象类型和定义新的操作类型、将数据连接到本体，以及调查数据是否正在用户应用程序中更新。

## 访问应用程序

你可以通过以下三种方式中的任意一种访问应用程序：

* 从工作区侧边栏的 **Apps** 部分选择 **Ontology Manager** 图标；
* 在 Data Lineage 中右键单击对象类型，然后选择 **Configure object type**；或
* 在 Foundry 主页 URL 的末尾添加 `/workspace/ontology`（例如，`https://example.website.com/workspace/ontology`）。

## 用户界面

本体管理器界面由以下元素组成，文档中将反复引用这些元素：

* [本体管理器导航](#ontology-manager-navigation)
* [Discover 视图](#discover)
* [对象类型视图](#object-type-view)
* [属性编辑器视图](#property-editor-view)
* [链接类型视图](#link-type-view)
* [操作类型视图](#action-type-view)
* [函数类型视图](#function-type-view)

### 本体管理器导航

本体管理器中始终保留的两个元素是顶部栏和侧边栏。顶部栏和侧边栏作为导航元素，为应用程序中的各项功能、功能模块和版块提供直观访问方式。

顶部栏具有三项主要功能。它允许用户搜索本体资源、创建新的本体资源，以及在分支之间导航或创建新分支。

侧边栏提供便捷的导航方式，用于在本体管理器中的不同资源、页面或应用程序之间切换。


### Discover

Discover 视图提供了一个高度可定制的落地页面，可根据你的偏好进行配置。默认情况下，Discover 视图会展示收藏的对象类型、最近查看的对象类型和收藏的组。


如果用户刚接触本体，将展示两个专门的版块：一个版块显示该本体中最近修改过的所有对象类型，另一个版块显示所有重要的对象类型。


Discover 视图允许灵活配置页面上显示的版块，并控制每个版块中显示的项目数量。可用的版块包括“最近查看的对象类型”“收藏的对象类型”和“收藏的组”。此外，你还可以为特定组添加单独的版块，以便浏览该组中的所有对象类型。



### 对象类型视图

选择对象类型后，会打开对象类型视图，该视图包含以下组成部分：

* 包含页面选择项的侧边栏（位于下方图片左侧）
* 所选页面（位于下方图片右侧）


对象类型的 **Overview** 页面包含以下版块，编号如下方图片所示：

1. 对象类型元数据
2. 属性
3. 操作类型
4. 链接类型图
5. 依赖项
6. 数据
7. 使用情况


### 属性编辑器视图

从对象类型 **Overview** 页面的 **Properties** 部分选择一个属性，即可打开该应用的属性编辑器视图。


### 链接类型视图

从对象类型 **Overview** 标签页的链接类型图中选择一个链接类型（见下图），即可打开链接类型视图，其中包含 **Overview** 和 **Datasources** 页面。


### 操作类型视图

从对象类型 **Overview** 标签页的操作类型部分选择一个操作类型，即可打开操作类型视图，并可进一步访问 **Overview**、**Logic** 和 **Observability** 页面。


#### 查看操作指标和监控规则

**Observability** 标签页显示过去 30 天该操作的近实时[使用情况](/docs/foundry/action-types/action-metrics/)，以及为该操作定义的所有[监控规则](/docs/foundry/monitoring-views/overview/)及其状态。有关操作监控规则配置选项的详细信息，请参阅[查看操作规则](/docs/foundry/monitoring-views/rules-reference/#action-rules)。


### 函数类型视图

从对象类型 **Overview** 标签页的函数类型部分选择一个函数类型，即可打开函数类型视图，并可进一步访问 **Overview**、**Configuration** 和 **Observability** 页面。

#### 函数的使用历史

Usage History 面板记录了使用过函数任意版本的应用及其相应的版本信息。您可以通过此面板导航至这些应用，以升级函数的版本。

#### 查看函数的先前版本

默认情况下，系统会显示函数的最新版本。要查看其他版本，请使用左侧面板中的版本下拉选择器。

#### 导航至 Functions Code Repository

只能通过 Functions Code Repository 修改函数。要导航至该代码仓库，请使用实体视图右上角的 **Open in Code Repository** 按钮。


#### 查看函数指标和监控规则

**Observability** 标签页显示过去 30 天该函数的近实时[使用情况](/docs/foundry/functions/function-metrics/)，以及为该函数定义的所有[监控规则](/docs/foundry/monitoring-views/overview/)及其状态。有关函数监控规则配置选项的详细信息，请参阅[查看函数规则](/docs/foundry/monitoring-views/rules-reference/#function-rules)。
