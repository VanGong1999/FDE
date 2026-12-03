<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-views/use-panel-views-in-platform/
  原文标题: Documentation | Panel Object Views > Use panel Object Views in the platform
  所属栏目: object-views
  抓取时间: 2026-12-02
-->
# 使用面板对象视图

面板对象视图可嵌入 Palantir 平台各处的应用程序中，让用户在工作流中获得一致的对象数据体验。所有对象类型默认都提供[标准对象视图](/docs/foundry/object-views/standard-object-views/)面板，您也可以构建[已配置的面板对象视图](/docs/foundry/object-views/config-panel-views/)，用于显示*对象实例*或*对象集*。

## 平台应用程序中的面板对象视图

面板对象视图可以出现在 Palantir 平台的各类应用程序中，例如 [Vertex](/docs/foundry/vertex/overview/)、[Map](/docs/foundry/map/overview/) 和 Gaia。

### 对象实例面板

对象实例面板显示单个对象类型的一个实例，并出现在应用程序的选择面板中。


### 对象集面板

对象集面板以聚合视图的形式显示单个对象类型的多个实例。当您选择由同一对象类型的多个实例组成的对象集时，这些面板会出现在应用程序中。


## Workshop 应用程序中的面板

您可以在自定义的 Workshop 应用程序中使用面板，以提供对象数据的紧凑视图。为此，请使用 Workshop 的 [Object View 组件](/docs/foundry/workshop-widgets/object-view/)，并将其配置为显示面板形式。
