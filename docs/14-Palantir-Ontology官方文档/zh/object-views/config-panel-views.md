<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-views/config-panel-views/
  原文标题: Documentation | Panel Object Views > Configure panel Object Views
  所属栏目: object-views
  抓取时间: 2026-12-02
-->
# 配置型面板对象视图

您可以构建两种配置型面板对象视图，用于显示某个对象类型的一个或多个对象：[*对象实例面板*](#object-instance-panels)显示单个对象，而[*对象集面板*](#object-set-panels)将多个对象显示为对象集。两种类型的配置型对象视图都共享相同的[编辑入口](/docs/foundry/object-views/config-overview/#edit-configured-object-views)和配置体验。

## 对象实例面板

默认的对象实例面板视图显示一个[属性列表小组件](/docs/foundry/workshop-widgets/property-list/)，用于展示对象类型单个实例的[突出属性](/docs/foundry/object-link-types/property-metadata/#metadata-reference)。

## 对象集面板

对象集面板以聚合视图的形式显示同一对象类型的多个实例。默认的对象集面板采用选项卡式布局，提供两个用于浏览对象集合的界面：

* **图表**选项卡最多显示五个 [XY 图表](/docs/foundry/workshop-widgets/xy-chart/)，将按属性值分组的对象聚合结果可视化。
* **列表**选项卡显示[对象列表小组件](/docs/foundry/workshop-widgets/object-list/)，每个对象最多展示三个属性，包括对象标题、突出属性以及存在时的媒体内容。

## 编辑配置型面板对象视图

如需更改任一类型的配置型面板对象视图，请使用某个[编辑入口](/docs/foundry/object-views/config-overview/#edit-configured-object-views)导航至配置型对象视图编辑器。进入编辑器后，您可以像自定义 [Workshop 模块](/docs/foundry/workshop/overview/)一样自定义配置型面板对象视图的内容。

如果您正在配置对象实例面板视图，但希望切换到对象集，请先从顶部功能区选择 **Object instance**，然后从下拉菜单中选择 **Object set**。您也可以使用同一菜单从 **Object set** 切换*至* **Object instance**。


在左侧面板的设置部分，**Module Type** 部分允许您配置编辑画布的大小，从而更轻松地构建紧凑型模块。

* **Edit display size：**从下拉菜单中选择某个选项后，画布中面板的预览大小会随之调整。面板的实际大小会因设备和应用程序而异，因此此功能仅供构建人员估算不同工作流中的可用空间。
  * 显示选项包括与不同平台应用程序中面板尺寸相匹配的**应用程序预设**、常用的**分辨率预设**，以及以像素为单位**手动输入**模块的高度和宽度。
* **Show resolution picker in canvas：**启用后，编辑器左下角将显示分辨率选择器，使构建人员可以直接在画布上编辑模块的显示大小。
* **Fit to canvas：**当分辨率尺寸超出画布尺寸时，分辨率选择器旁将出现一个按钮，用于在让整个面板适配视口和按标准缩放级别查看面板之间切换。
