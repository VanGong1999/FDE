<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-views/standard-object-views/
  原文标题: Documentation | Object Views > Standard Object Views
  所属栏目: object-views
  抓取时间: 2026-12-02
-->
# 标准对象视图

当您在本体中创建并配置[对象类型](/docs/foundry/object-link-types/object-types-overview/)时，Foundry 会自动创建标准对象视图，以标准化呈现该类型的所有对象，确保其他用户能够全面了解其架构和链接。标准对象视图与对象类型的配置相匹配：突出显示重要属性；如果属性的[基础类型](/docs/foundry/object-link-types/base-types/)是时间序列、媒体引用或地理空间属性，则采用专用表格或其他视觉格式呈现。普通属性显示在常规表格中，隐藏属性则不可见。

虽然所有对象类型都提供标准对象视图，但您可以为任意对象类型创建[配置视图](/docs/foundry/object-views/config-object-views/)，根据该对象在本体中的功能，提供具备上下文且经过精心筛选的对象视图体验。创建配置对象视图后，Foundry 会将其作为用户的默认视图；不过，用户可以选择标准视图，以标准格式查看对象数据。

## 重要属性展示

Foundry 会将[重要属性](/docs/foundry/object-link-types/property-metadata/#metadata-reference)置于标准对象视图顶部，立即呈现对象最关键信息的上下文。

### 展示行为

标记为重要的属性会根据其类型获得增强的视觉呈现：

* **[媒体引用属性](/docs/foundry/object-link-types/base-types/#media-references)]：**使用专用媒体查看器呈现，以查看所有支持的媒体类型。
* **[时间序列属性](/docs/foundry/time-series/time-series-properties/)]：**显示为交互式图表，用于展示时间数据模式。
* **[地理空间属性](/docs/foundry/geospatial/ontology/)]：**如果对象具有重要的 geohash、geoshape 或地理时间序列引用（GTSR）属性，则会呈现在[地图](/docs/foundry/map/overview/)上。[用于表示对象随时间变化的经纬度](/docs/foundry/map/integrate-objects/#track-objects)的时间序列属性也会显示在地图上。
* **其他属性类型：**所有其他重要属性均采用尺寸更大的卡片式格式展示，并置于显示其余标准属性的表格上方。

## 关联对象组件

**关联对象**组件使您可以直接在标准对象视图内浏览[关联对象](/docs/foundry/object-link-types/link-types-overview/)。


使用标准对象视图的**关联对象**组件，您可以：

* 按链接类型对关联对象进行分组查看。
* 无需离开当前视图，即可内嵌预览关联对象的属性。
* 在新标签页中打开部分关联对象，以便进一步探索。
* 在标准对象视图的侧边面板中预览选定的关联对象。

## 面板形态的标准对象视图展示行为

您也可以通过标准对象视图的[面板](/docs/foundry/object-views/config-panel-views/)形态与其所有功能进行交互。
