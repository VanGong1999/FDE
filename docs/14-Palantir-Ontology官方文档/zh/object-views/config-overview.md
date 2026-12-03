<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-views/config-overview/
  原文标题: Documentation | Object Views > Configured Object View overview
  所属栏目: object-views
  抓取时间: 2026-12-02
-->
# 配置化对象视图概览

配置化对象视图（Configured Object Views）是对象数据的可定制、可复用呈现形式。你可以通过 [Workshop（低代码应用构建器）模块](/docs/foundry/workshop/overview/) 为某个对象类型构建[完整](/docs/foundry/object-views/use-full-views-in-platform/)和[面板](/docs/foundry/object-views/use-panel-views-in-platform/)两种对象视图，从而灵活决定对象在整个平台中的呈现方式。

Foundry 默认会为所有对象类型创建一个[标准对象视图](/docs/foundry/object-views/standard-object-views/)。当你创建了一个配置化对象视图后，它会成为用户默认使用的视图，不过用户仍可通过随该对象视图一同提供的切换按钮切回标准对象视图。此外，在使用了自定义页眉的 Palantir 应用（如 Gaia 或 Vertex）中，用户可以将鼠标悬停在对象视图内的省略号抽屉图标上，在标准视图与配置化视图之间切换。


目前在 Workshop 中尚无法在标准对象视图与配置化对象视图之间切换。

## 默认配置

系统会为每个对象类型自动创建默认的配置化对象视图。默认的完整对象视图包含一组重点属性（若无重点属性，则包含全部非隐藏属性）以及该对象的链接列表。默认面板视图包含相同的属性列表。这些默认视图会动态更新，以反映对对象类型所做的更改，例如新增属性或属性重命名；但一旦对象视图被编辑过，它就转为由用户管理，此后所有更新都必须手动进行。

### 权限

编辑某个对象类型的对象视图所需的权限，取决于该对象类型采用的权限模型：

* 如果对象类型使用旧式的数据源派生权限，用户必须拥有 [Control Panel](/docs/foundry/administration/enrollments-and-organizations-permissions/) 中的 `Object View Admin` 应用权限，同时在该对象类型的任一输入数据源上拥有 `Editor` 角色。
* 如果对象类型使用[本体角色](/docs/foundry/ontology-manager/ontology-roles-migration/)，用户只需在该对象类型上拥有 `Ontology Editor` 角色。
* 如果对象类型使用[基于项目的权限](/docs/foundry/object-permissioning/ontology-permissions/)，用户只需在包含该对象类型的 Compass 项目上拥有 `Editor` 角色。

除非你通过旧式配置选项手动将对象视图标签页对应的 Workshop 模块转换为独立模块，否则该 Workshop 模块的权限将由对象类型统一管理。这样可以确保模块与对象类型之间的权限保持一致，从而让有权编辑或查看该对象类型的用户，同样能够编辑或查看对象视图内的所有模块。

### 编辑配置化对象视图

访问配置化对象视图配置的方式有很多种。

在本体管理器（Ontology Manager）的 **Object views** 标签页中，可以预览某个对象类型的对象视图。在页眉中，你可以选择并固定一个默认展示对象用于预览。你还可以预览完整和面板两种形态，并测试对象视图在浅色模式与深色模式下的显示效果。通过页眉右侧的 **Edit** 选项可以进入配置化对象视图的编辑界面。


在对象浏览器（Object Explorer）中，查看对象时可通过选择 **More > Advanced > Edit object view** 访问该对象类型的配置化对象视图。


在应用程序中查看面板对象视图（Object View）时，将鼠标悬停在省略号下拉按钮上并选择 **编辑**，即可访问配置。只有拥有对象视图编辑权限的用户才能看到该下拉按钮。


这些编辑入口会进入已配置的对象视图编辑器，在其中可以管理对象视图选项卡，并使用 Workshop（低代码应用构建器）模块的全部标准功能编辑内容。发布后，所做的编辑将应用于该对象类型的所有对象。有关更多编辑信息，请参阅[完整的对象视图配置](/docs/foundry/object-views/config-object-views/)和[面板对象视图配置](/docs/foundry/object-views/config-panel-views/)。
