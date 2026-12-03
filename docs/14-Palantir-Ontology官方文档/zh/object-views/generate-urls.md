<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-views/generate-urls/
  原文标题: Documentation | Object Views > Generate Object View URLs
  所属栏目: object-views
  抓取时间: 2026-12-02
-->
# 生成对象视图 URL

在开发对象视图的过程中，您可能需要生成指向特定对象或用于搜索对象的 URL。

如果您要在 iframe 中嵌入这些视图，而不是将其作为链接提供，请附加 URL 查询参数 `embedded=true`，这样加载视图时将不会显示 Workspace 侧边栏。

有关如何创建指向搜索或 Exploration 的 URL，请参阅[生成对象浏览器 URL](/docs/foundry/object-explorer/generate-urls/)。

## 生成对象链接

您可以通过三种方式链接到对象。

**选项 1**

`/workspace/hubble/external/object/v0/<object-type-id>?<primary-key-property-id>=<primary-key-property-value>`

例如：

`/workspace/hubble/external/object/v0/aircraft?aircraftId=1234`

**选项 2**

`/workspace/hubble/external/search/v2/?objectId=<objectRid>`

如果主键属性值可能包含特殊字符，建议采用此方式。

此 URL 会在对象浏览器的上下文中加载对象视图。若要在不附加任何其他包装的情况下加载对象视图，请创建类似 `/workspace/hubble/objects/<objectRid>` 的 URL。若要在 iframe 中嵌入对象视图，请改用选项 3。

**选项 3**

`/workspace/object-view/<objectRid>`

此 URL 是独立的对象视图路由，始终不会显示 Workspace 侧边栏。若要在不显示页眉的情况下加载对象视图，请附加 URL 查询参数 `shouldHideHeader=true`。若要以深色模式加载视图，请附加 `inDarkMode=true`。例如：`/workspace/object-view/<objectRid>?shouldHideHeader=true&inDarkMode=true`。

页眉功能（如评论以及在对象浏览器中启动探索的选项）可能与 `/workspace/hubble/*` 路由有所不同。
