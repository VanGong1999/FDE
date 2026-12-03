<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-views/widgets-apps-files/
  原文标题: Documentation | Legacy Object Views > Apps and Files
  所属栏目: object-views
  抓取时间: 2026-12-02
-->
# 应用与文件

**应用与文件小组件**支持在当前对象视图中嵌入、显示和链接其他 Foundry 应用。这些嵌入式小组件可以支持基于其他应用构建的资产，例如 [Quiver](/docs/foundry/quiver/overview/) 或 [Slate](/docs/foundry/slate/overview/)。此外，它们还支持在对象视图中显示媒体、上传文件、添加超链接，以及针对该对象发表评论和发起对话。

如果您有意构建更复杂的对象视图，请考虑创建一个[由 Workshop 支持的选项卡](/docs/foundry/object-views/config-object-views/)。

以下部分小组件不感知对象。这意味着它们与对象视图中其他小组件的交互受到限制。
\* 示例 1：使用评论小组件时，评论仅保存在该特定对象视图中，不会回写到实际对象。如果这些评论可能在特定对象的上下文之外发挥作用，请考虑使用操作来捕获它们。
\* 示例 2：使用“关联文件”添加的文件会保存在 Foundry 中，但不会与该对象关联。如果希望这些文件能够重复使用，请考虑使用[操作附件](/docs/foundry/action-types/upload-attachments/)。
\* 示例 3：嵌入 Slate 或 Contour 确实允许传递参数，但无法发布或使用过滤器，也不支持与图表小组件等其他小组件进行交叉筛选。

## Quiver 仪表板

有关如何在对象视图中嵌入 Quiver 仪表板的详细步骤，请参阅 [Quiver 仪表板文档](/docs/foundry/quiver/dashboards-object-view/)。

## Slate 应用

此小组件在对象视图中显示 [Slate 应用](/docs/foundry/slate/overview/)，并支持两个应用之间共享状态和实现交互。从对象视图到 Slate 应用，当前对象上下文和活动的过滤器状态均可用。从 Slate 应用到对象视图，Slate 中提供了一组事件，这些事件映射到对象浏览器中的行为，例如打开新的对象或探索选项卡，以及更新对象视图过滤器。

### 配置

**Slate 资源**
选择要显示的 Slate 资源。请确保所有有权查看该对象的用户也有权查看该应用。

为 Slate 资源采用“响应式”设计将获得最佳效果，因为应用会根据对象视图布局和可用屏幕尺寸自动调整大小。

**默认参数**
默认情况下，当前对象及其对象类型的 ID 会传递给 Slate 仪表板，并可映射到变量。可以关闭这些参数，或更改其目标变量。默认变量名称为 `objectId` 和 `objectTypeId`。请在 Slate 应用中确保已在变量选项卡中手动创建对应的变量。

**自定义参数**
使用额外的自定义参数，将属性值或静态预定义值传入 Slate 应用。在 Slate 应用中创建对应的变量，以捕获这些参数并在应用中使用。

### 在 Slate 中使用参数

配置好的参数会在 Slate 应用加载时传入。配置 Slate 应用时，每个参数都必须在变量面板中有一个对应的变量。[详细了解如何使用变量。](/docs/foundry/slate/concepts-variables/) 要检查从对象浏览器传递给 Slate 的参数的键和值，可以从对象视图编辑器内的调试工具栏中选择“查看参数”。

### 访问对象视图过滤器

对象视图过滤器采用 `IObjectSetFilter` 格式共享，以便在 Slate 中提供的对象集 API 中轻松使用。过滤器发生变化时，系统会通过跨框架 `postMessage` 自动将其发送到 Slate；也可以通过从 Slate 向对象浏览器发送事件来手动请求过滤器。该请求事件可用于在 Slate 仪表板首次准备好接收过滤器时，触发过滤器的发送。

若要在 Slate 中捕获过滤器，应配置 `slate.getMessage` 事件处理程序：接收 post message 有效负载，将其解析为 JSON，然后将结果设置到变量中。[详细了解事件。](/docs/foundry/slate/concepts-events/) 以下内容足以将过滤器捕获到变量中：

```js
const payload = {{slEventValue}}["payload"]
return JSON.parse(payload);
```

过滤器可采用两种格式供使用。一种格式包含所有过滤器，但不包含其可能基于的起始对象类型；另一种格式按对象类型对过滤器进行分组，并为不基于特定对象类型的过滤器提供单独的列表。

所有过滤器的有效负载具有以下结构：

```json
{
    "type": "HUBBLE_SLATE_WIDGET // ACTIVE_FILTERS_UPDATED",
    "payload": <IObjectSetFilter[]>
}
```

按对象类型分组的过滤器有效负载具有以下结构：

```json
{
    "type": "HUBBLE_SLATE_WIDGET // ACTIVE_FILTERS_BY_OBJECT_TYPE_ID_UPDATED",
    "payload": {
        "filtersByObjectType": {
            [objectTypeId]: <IObjectSetFilter[]>
        },
        "globalFilters": <IObjectSetFilter[]>
    }
}
```

### 从 Slate 触发事件

Slate 可用于在对象浏览器中触发的事件类型包括：

* 在对象浏览器中打开新的对象选项卡（使用对象 RID）
* 在对象浏览器中打开新的对象选项卡（使用对象主键）
* 在对象浏览器中为指定对象集打开新的探索选项卡
* 将对象集过滤器发布到对象视图
* 清除对象视图上的对象集过滤器
* 刷新当前对象视图上的数据
* 请求将对象视图过滤器重新发送到 Slate

使用 `slate.sendMessage` 操作触发这些事件。在该操作中，从自定义逻辑返回事件消息对象。[详细了解事件。](/docs/foundry/slate/concepts-events/) 每个事件的预期格式如下。如需调试事件集成，请使用对象视图编辑器的调试工具栏。当系统捕获到 post message，但事件有效负载存在某种错误时，该工具栏会显示警告。

**在对象浏览器中打开新的对象选项卡（使用对象 RID）**
此事件主要依赖 `objectRid` 参数，但也可以选择使用 `tabId`，以便在特定选项卡中打开对象视图。

```json
{
    "type": "HUBBLE_SLATE_WIDGET // OPEN_OBJECT_BY_RID",
    "payload": {
        "objectRid": "...",
    },
}
```

**在对象浏览器中打开新的对象选项卡（使用对象主键）**
如果不知道对象 RID，也可以使用对象的主键属性及其对象类型 ID 加载对象视图。

```json
{
    "type": "HUBBLE_SLATE_WIDGET // OPEN_OBJECT_BY_PRIMARY_KEY",
    "payload": {
        "objectTypeId": "...",
        "primaryKey": {
            ...
        },
    },
}
```

**在对象浏览器中为指定对象集打开新的探索选项卡**
通过提供对象集，可以打开新的搜索/探索选项卡。为避免在探索 UI 中表示对象集时出现问题，这些对象集的复杂度应保持较低。

```json
{
    "type": "HUBBLE_SLATE_WIDGET // OPEN_NEW_SEARCH_FOR_OBJECT_SET",
    "payload": {
        "objectSet": {
            ...
        }
    },
}
```

**将对象集过滤器发布到对象视图**
许多对象视图组件可以发布过滤器，从而影响同一视图中的其他组件。Slate 组件可以通过发送此事件来发布过滤器。最新发布的过滤器将替换此前由同一 Slate 组件发布的任何过滤器，因此，应在 Slate 内部管理这些过滤器的状态。这些过滤器应采用对象集过滤器的格式，与调用 Object Set Service APIs 时使用的格式相同。可以为特定对象类型（`filtersByObjectType`）或全局属性（`globalFilters`）提供过滤器。

```json
{
    "type": "HUBBLE_SLATE_WIDGET // PUBLISH_OBJECT_SET_FILTER",
    "payload": {
        "filtersByObjectType": {
            ...
        },
        "globalFilters": {
            ...
        }
    },
}
```

**清除对象视图上的对象集过滤器**
可以使用此事件快速清除对象视图中已发布的过滤器。该事件无需携带有效载荷。

```json
{
    "type": "HUBBLE_SLATE_WIDGET // CLEAR_PUBLISHED_FILTERS"
}
```

**刷新当前对象视图中的数据**
如果对象视图中的数据已更新，可能需要触发数据刷新。可以使用此事件执行刷新。该事件无需携带有效载荷。

```json
{
    "type": "HUBBLE_SLATE_WIDGET // REFRESH_OBJECT_VIEW"
}
```

**请求将对象视图过滤器重新发送至 Slate**
如上文“访问对象视图过滤器”部分所述，其他组件发布到对象视图的过滤器会通过 post message 发送给 Slate。当 Slate 仪表板完成初始化并准备好处理过滤器时，应触发此事件以请求过滤器。随后，Hubble 将发送另一个事件，其中包含这些过滤器。可以请求两种类型的过滤器：一种格式包含所有过滤器，不区分其来源对象类型；另一种格式按来源对象类型对过滤器进行分组。这些请求均无需携带有效载荷。

发送所有过滤器：

```json
{
    "type": "HUBBLE_SLATE_WIDGET // REQUEST_ACTIVE_FILTERS"
}
```

发送按对象类型分组的过滤器：

```json
{
    "type": "HUBBLE_SLATE_WIDGET // REQUEST_ACTIVE_FILTERS_BY_OBJECT_TYPE"
}
```

## 媒体预览

此组件会根据附件属性或指向某种媒体（图片、PDF 等）URL 的属性，在页面中显示单个大型媒体预览。


### 配置

要使用媒体预览组件，需要配置当前视图中的对象，使其包含一个附件属性。附件属性会将相关媒体存储在 Foundry 中，并通过继承添加媒体所在对象的权限，确保媒体权限设置正确。有关如何将媒体添加到附件属性，请参阅[此页面](/docs/foundry/action-types/upload-attachments/)。

此外，媒体预览组件也可用于显示 Foundry 中现有的媒体，方法是使用存储在属性中的 URL。查看对象视图的用户需要同时拥有对象以及媒体存储位置的访问权限。要将媒体添加到对象视图，请按照以下步骤操作：

1. **将媒体上传到 Foundry：** 可以使用数据集存储一组任意文件。要创建此类数据集，可以先将文件上传到文件夹中，然后在弹出的窗口中选择**将所有文件打包为单个数据集**。如果仅上传单个文件，此选项将显示为**上传到无模式的数据集**。


数据集创建后，可以根据需要添加其他文件。为此，点击数据集预览右上角的**导入**。


在弹出的对话框中，选择要上传的其他文件。


2. **添加 URL 列：** 在当前视图中对象的后备数据集中，添加一个新列，其中包含每一行对应媒体文件的 URL。URL 的格式应为：`https://{my-foundry-url}/foundry-data-proxy/api/web/dataproxy/datasets/{dataset rid}/transactions/{transaction rid}/{filename}` OR `https://{my-foundry-url}/foundry-data-proxy/api/web/dataproxy/datasets/{dataset rid}/views/{branch name}/{filename}`
   * 示例：`https://{my-foundry-url}/foundry-data-proxy/api/web/dataproxy/datasets/ri.foundry.main.dataset.39ce332b-1d74-40ca-be35-5a5b48459a9a/transactions/ri.foundry.main.transaction.00000000-0000-30d2-8067-4b5d9c819f4c/sample-doc.pdf`
   * 注意：如果使用的是 PDF，URL 应以 `/foundry-data-proxy/api/dataproxy` 开头，而不是 `/foundry-data-proxy/api/web/dataproxy`
3. **在本体中将该列标记为 `hubble:media_url`：** 在本体中为该列创建一个属性，并为其指定一个 Typeclass，其中 kind = `hubble`，name = `media_url`。
   * 其他媒体 Typeclass：其他可选项为 `hubble:icon` 和 `hubble:thumbnail`。它们分别会将此 URL 用作对象的图标，或用作搜索结果卡片中的缩略图。
4. **在对象浏览器的对象视图中添加媒体组件：** 目前有两种内置媒体组件：*媒体预览*和*媒体缩略图*。如果编辑对象视图并点击 **添加分区**，就可以看到每种分区类型的说明。该组件需要设置 **媒体属性**，即包含你希望预览的媒体 URL 的属性。

可配置的其他参数：

* 标题（必填）：显示在组件标头中的标题。
* 图标（必填）：显示在组件标头中的图标。
* 帮助信息：在工具提示中显示额外的帮助信息。
* 高度：渲染媒体组件时使用的高度（以像素为单位）。

## 超链接

超链接组件会创建一个按钮，用作指向网页的简单链接。你可以在对象视图中添加任意数量的链接，每个链接既可以是静态的（即所有对象实例使用相同的链接），也可以是针对各个对象的动态链接。


### 配置

1. *打开链接位置* - 选择在浏览器同一标签页中打开（默认）、在不同标签页中打开，还是在弹出窗口中打开。弹出窗口的可靠性较低；可能会根据浏览器或已安装扩展程序的设置而出现问题或被拦截。此设置将应用于所有对象
2. *链接意图* - 5 种链接“意图”，用于确定链接按钮的颜色。[蓝图意图 ↗](https://blueprintjs.com/docs/#core/components/button.css) 应用到按钮的 CSS 类（默认为无）：
   1. “无” - 灰色
   2. “主要“ - 蓝色
   3. “成功” - 绿色
   4. “警告” - 橙色
   5. “危险” - 红色
3. *URL 类型* - 3 种 URL 配置方式：
   1. 属性 - 一种动态属性，其中包含用作超链接目标位置的 URL。
      1. 配置方法：`site_URL` 选择对象类型（通常是当前视图中的对象）；`site_URL` 选择链接所对应的属性列。如果值为 null，可以使用切换选项隐藏超链接按钮。
      2. 例如，您可以在本体中定义 2 个“Website”对象，并为两者设置 `site_URL` 字段，其中对象 1 的 `site_URL` 设置为 `https://palantir.com`，对象 2 的 `site_URL` 设置为 `https://palantir.com/uk`。
   2. 硬编码 - 显示在所有对象上的静态 URL。只需复制并粘贴 URL，并确保其中包含 `https://`
   3. 模板化 - 模板化 URL 允许您根据对象的属性自定义链接。通过用单层花括号括起来，可以在 URL 中引用任意属性 `{ }`。
      1. 例如，如果有一个作为属性 `report_rid` 保存的报告 RID，您可以使用 URL 模板 `/workspace/report/{report_rid}`，创建一个用于打开与各个对象关联的报告的按钮。
4. *链接标题* - 显示在超链接按钮上的文本标签。此标题对所有对象都相同。

**常见问题和注意事项：**

* 如果超链接失效，用户将被重定向到对象浏览器的着陆页面。

## 关联文件

关联文件控件允许用户将当前视图中的对象与文件关联起来，既可以通过资源选择器浏览并选择 Foundry 中已有的文件，也可以从本地计算机将新文件上传到 Foundry。


### 配置

此部分没有自定义选项。您仍可以在“格式”选项卡中更改标题和其他常规格式设置。

**常见问题和注意事项：**

* 通过此控件上传的文件不会作为本体的一部分回写，即不会保存为当前对象上的属性。如需实现此目的，请考虑使用带回写功能的 Foundry Forms。
* 目前无法隐藏两个选项中的一个，因此始终会同时显示“上传文件”和“关联新文件”。
* 目前无法为文件上传设置默认目标位置，因此用户每次上传时都必须在 Foundry 中浏览并选择目标位置。

## Iframe

您可以在对象视图中嵌入 Slate 仪表板或其他 Foundry 应用程序的内联框架，形成“网页中的网页”。使用 iframe 可以将当前对象中的值传递给 Slate 中的筛选变量或地理要素（Contour）中的参数。

### 配置

要嵌入 iframe，您需要使用下述 Handlebar 语法，将链接配置为正确的 Foundry 地址。

1. **必需：** 复制要嵌入页面的完整链接，并移除 `/workspace/` 之前的所有文本。
   * Report 示例：对于 `https://EXAMPLE.palantirfoundry.com/workspace/report/ri.report.main.report.ABCDEF-1234-5678`，应保留 `/workspace/report/ri.report.main.report.ABCDEF-1234-5678`。
   * Slate 示例：对于 `https://EXAMPLE.palantirfoundry.com/workspace/slate/documents/SLATE_DOCUMENT_NAME`，应保留 `/workspace/slate/documents/SLATE_DOCUMENT_NAME`。
2. **必需：** 添加 `embedded=true` 以直接显示完整视图。如果 `embedded=true` 是唯一的语句，则添加前缀 `/?`；如果 `embedded=true` 与其他语句关联，则添加前缀 `&`。
   * Report 示例：`/workspace/report/ri.report.main.report.ABCDEF-1234-5678/?embedded=true`
   * Slate 示例：`/workspace/slate/documents/SLATE_DOCUMENT_NAME/latest?&embedded=true`
3. **可选：** 向 Slate 传递值，以筛选特定变量/参数。请在对象浏览器中使用对象类型 ID、特定对象 ID 或特定属性 ID。使用 `&`，并在花括号内注明要注入 Slate 的值，例如 `{{propertyID}}`。这是基于 Handlebar 语法实现的。
   * Report 示例：`/workspace/report/ri.report.main.report.ABCDEF-1234-5678/?PARAMETER_NAME={{propertyID}}&embedded=true`
   * Slate 示例：`/workspace/slate/documents/SLATE_DOCUMENT_NAME/latest?VARIABLE_NAME={{propertyID}}&embedded=true`

#### 其他配置

* 标准 iframe 与无标题 iframe 的区别在于，无标题 iframe 会隐藏组件的标题栏；组件标题栏通常包含一个图标、一个标题，以及在配置的 **格式** 选项卡下为组件添加标题的选项。
* iframe 组件支持设置组件高度。默认值为 500，需要手动调整。
* 设置 iframe 后，你会在对象视图中组件下方看到一个辅助窗口（仅在编辑模式下显示）。该辅助窗口包含与对象相关的提示，并显示可以传递给 Slate 和其他 Foundry 应用的属性及 ID。
* 通过在 URL 中添加以下内容，可以隐藏 Report 标题栏：`&__rp_headerBar=hidden`。
* 在满足安全和策略要求的前提下，也可以嵌入 Foundry 之外的外部网站。如果你的用例需要此功能，请联系 Palantir 代表。

## 评论

此组件支持为用户协作处理对象时打开本地对话框，并可以选择提及其他用户（通过标记 `@user_name`）。

这些评论不会捕获到对象本身，也不会支持未来跨 Foundry 搜索或复用此对话。

### 配置

此部分没有自定义选项。你仍然可以在 **格式** 选项卡下更改标题和其他常规格式设置。

### 源数据集更改时的评论行为

如果更改了对象类型的源数据集，对应的评论流将会消失。

### 评论回写

通过此组件添加的评论不会作为本体的一部分回写；也就是说，这些评论不会保存为当前对象上的属性。如果你的评论用例涉及搜索、分析或从评论中学习，请考虑使用操作。
