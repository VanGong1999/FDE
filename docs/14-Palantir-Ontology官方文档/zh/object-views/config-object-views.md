<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-views/config-object-views/
  原文标题: Documentation | Full Object Views > Configure full Object Views
  所属栏目: object-views
  抓取时间: 2026-12-02
-->
# 已配置的完整对象视图

## 编辑已配置的完整对象视图

所有对象类型的默认已配置完整对象视图会显示一个[属性列表组件](/docs/foundry/workshop-widgets/property-list/)，用于展示对象类型的突出属性；还会显示一个[链接组件](/docs/foundry/workshop-widgets/links/)，用于展示该对象的链接（如果存在）。如需更改已配置的完整对象视图，请使用任一[编辑入口](/docs/foundry/object-views/config-overview/#edit-configured-object-views)导航至已配置的对象视图编辑器。进入编辑器后，即可像编辑常规 Workshop 模块一样，配置已配置完整对象视图的各个标签页内容。

### 编辑对象视图标签页

完整对象视图中有两部分可以编辑：标签页本身和标签页内容。每个对象视图标签页都由一个 Workshop 模块支撑，因此您可以使用 [Workshop](/docs/foundry/workshop/overview/)创建具备高级功能和特性的对象视图内容。您可以使用 Workshop 标签页来：

* 灵活控制[布局](/docs/foundry/workshop/concepts-layouts/)
* 使用 Workshop [变量](/docs/foundry/workshop/concepts-variables/)灵活、动态地加载信息
* 使用[场景](/docs/foundry/workshop/scenarios-overview/)展示模拟结果或模型支持的结果

### 使用对象视图编辑器

对象视图编辑器分为三个主要部分：**页眉**、**对象标题栏**和 **Workshop 模块**。

页眉中的面包屑导航会显示本体名称、对象类型和呈现形态。呈现形态是一个下拉菜单，用于在完整对象视图和面板对象视图的编辑模式之间切换。其下方会显示对象视图和当前 Workshop 模块的版本号。在右侧，您可以选择不同的对象进行预览、保存并发布编辑，以及在对象浏览器中打开该对象。


在对象标题栏中，您可以通过选择齿轮图标管理标签页。每个标签页对应一个 Workshop 模块。如果仅配置了一个标签页，则在查看对象视图时会隐藏该标签页的标题，尽管它在编辑模式下会显示。

选择齿轮图标会打开一个对话框，您可以在其中添加、重新排序、重命名和删除对象视图标签页。删除标签页时，也会删除该标签页所包含的 Workshop 模块。

此对话框还允许您配置标签页的[可见性设置](/docs/foundry/object-views/config-tabs/#tab-visibility)，或者在需要编辑其他[旧版配置选项](/docs/foundry/object-views/config-legacy-object-views/)时访问旧版对象视图编辑器。


标签页的内容可以像常规 Workshop 模块一样进行编辑。编辑完成后，**保存并发布**按钮会保存并发布标签页编辑以及对当前模块所做的编辑，[除非已禁用自动发布](/docs/foundry/object-views/manage-versions/#save-new-versions)。
