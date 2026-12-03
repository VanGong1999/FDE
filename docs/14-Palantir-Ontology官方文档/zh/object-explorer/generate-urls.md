<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-explorer/generate-urls/
  原文标题: Documentation | Object Explorer > Generate Object Explorer URLs
  所属栏目: object-explorer
  抓取时间: 2026-12-02
-->
# 生成对象浏览器 URL

在开发对象视图期间，或将对象视图集成到 Slate 应用或外部系统时，你可能需要生成指向特定对象或用于搜索对象的 URL。

要了解如何创建指向特定对象视图的 URL，请参阅[在对象视图文档中生成对象视图 URL](/docs/foundry/object-views/generate-urls/)。

## 仅关键词搜索

如果文本包含特殊字符或空格，则需要对其进行编码：

`encodeURIComponent("hello world");`

创建 URL：

`<BASEURL>/hubble/external/keyword/v0/<MY_ENCODED_TEXT>`

## 链接到探索

对象浏览器可以打开指向特定对象类型、已保存的探索，或带有 URL 中所述过滤条件的新搜索的链接。所有类型的链接都可以在默认的探索视图中打开，其中图表会显示聚合结果；也可以在以表格形式展示的结果视图中打开，方法是在链接 URL 末尾附加参数 `perspectiveId=results`。

**打开对象类型以进行探索**

可以使用 `objectTypeId` URL 参数打开针对特定对象类型的探索。例如：

`/workspace/hubble/exploration?objectTypeId=aircraft`。

若要在结果视图中打开，请附加 `perspectiveId=results` 参数：

`/workspace/hubble/exploration?objectTypeId=aircraft&perspectiveId=results`

**加载已保存的探索或对象集**

使用 `saved` 路由打开已保存的探索或对象集。

`/workspace/hubble/exploration/saved/ri.object-set.main.versioned-object-set.4b117663-06d7-4bd1-a2be-8e1ba20998cb`

若要加载由另一个 Foundry 应用创建的对象集，请使用 `external/objectSet` 路由。

`/workspace/hubble/external/objectSet/v0/ri.object-set.main.object-set.f6916120-5b52-4312-8be4-9f5764983907`

## \[高级] 生成复杂搜索

按如下形式生成你的过滤器集合：

```json
{
  "keyword": "",
  "objectTypes": [
    "google-reviews"
  ],
  "filters": [
    {
      "type": "propertyFilter",
      "objectType": "google-reviews",
      "propertyType": "Description",
      "value": {
          "type": "textFilter",
          "text": "hello"
      }
    },
    {
      "type": "propertyFilter",
      "objectType": "google-reviews",
      "propertyType": "rating",
      "value": {
          "type": "valuesFilter",
          "values": ["3", "4"]
      }
    },
    {
      "type": "propertyFilter",
      "objectType": "google-reviews",
      "propertyType": "creation-date",
      "value": {
          "type": "dateRangeFilter",
          "dateRangeFilter": {
              "start": "2000-01-10",
              "end": "2000-01-11"
          }
      }
    },
    {
      "type": "linkFilter",
      "objectType": "google-reviews",
      "linkType": "restaurant-to-review",
      "value": {
          "type": "presenceFilter",
          "matchType": "MUST_HAVE"
      }
    }
  ]
}
```

上面的示例可能已过时。请参阅以下说明以获取最新格式。

还有更多类型的过滤器可用，包括：

* **numberRangeFilter:** `min`（可选数字），`max`（可选数字）
* **relativeDateFilter:** `sinceDaysAgo`（可选数字），`untilDaysAgo`（可选数字）
* **timestampRangeFilter:** `startMillis`（可选数字），`endMillis`（可选数字）
* **relativeTimestampFilter:** `sinceMillisAgo`（可选数字），`untilMillisAgo`（可选数字）

值的类型必须与对象浏览器中针对该属性默认显示的控件类型相匹配。例如：直方图控件对应 `valuesFilter`；文本框对应 `textFilter`。

生成这些过滤器的推荐方式是：

1. 打开对象浏览器并构建一个示例搜索，为所有希望生成的过滤器选取示例值。

2. 打开 Chrome 控制台（*右键单击* -> *检查元素*）。请确保检查的是对象浏览器提供的元素（例如结果计数），而不仅仅是打开 Chrome 控制台。

3. 在控制台中运行 `await hubble_get_current_search()`。

这将返回当前筛选器集合对应的 JSON，您可以用它确定正确的格式，并为这些值添加替换项。

:::callout{theme="warning"}
您可以设置多个*属性*筛选器，但只能设置 1 个*链接*筛选器。
:::

4. 对其进行 URL 编码：

`encodeURIComponent(<MY_FILTERS>);`

5. 创建 URL：

`<BASEURL>/hubble/external/search/v2/{<ENCODED-URL-FROM-ABOVE>}`
