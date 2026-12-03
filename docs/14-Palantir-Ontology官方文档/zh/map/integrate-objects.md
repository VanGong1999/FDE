<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/integrate-objects/
  原文标题: Documentation | Integrate data for the map > Ontology objects for the map
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 本体对象

地图应用程序支持附加了地理空间数据的本体对象。

## 本体原生表示

可以在本体中使用 `geopoint` 或 `geoshape` 属性类型指定点、线和多边形几何形状。有关更多详细信息，请参阅[地理空间文档中的本体部分](/docs/foundry/geospatial/ontology/)。

## 圆形

可以通过在对象类型的 **功能** 选项卡的 **地理空间** 部分中选择 **半径** 属性，为对象类型指定圆形几何形状。半径属性可以是任意以米为单位度量的数值属性。


:::callout{theme="warning"}
圆形几何形状仅在地图上呈现，不会建立搜索索引。如果您需要根据圆形几何形状对对象进行地理空间搜索，则需要使用[多边形](#ontology-native-representation)来近似表示圆形。
:::

## 分级设色图

要呈现[分级设色可视化](/docs/foundry/map/visualize-choropleths/)，您需要配置本体，使对象能够按区域分组。可以采用两种方式：**边界标识符**和**链接对象**。

### 边界标识符

地图支持为采用某些常见区域标识符类型配置的对象呈现分级设色图 -- 包括 ISO 3166 国家代码、美国州缩写等。地图应用程序内置了这些边界类型的多边形几何形状；如果您的数据已经附加了这些标识符类型之一，数据集成将更加容易。配置这些标识符时，需要将特定的[值类型](/docs/foundry/object-link-types/value-types-overview/)附加到要映射的对象类型的某个属性上。

要配置边界标识符，请先在 Marketplace 中搜索并安装 "Choropleth Value Types" 产品。该产品包含地图应用程序能够呈现为分级设色图的本体值类型。


当前支持的区域类型及其标识方式如下：

* Admin 0 (全球行政级别 0 边界)
  * ISO 3166 alpha-2 国家代码
  * ISO 3166 alpha-3 国家代码
* 美国州
  * FIPS 代码
  * ANSI 代码
* 美国县
  * FIPS 代码
  * ANSI 代码

如果您的对象类型已有一个包含上述某个标识符的属性，请在本体管理器中该属性的 **值类型** 下拉菜单里选择相应的值类型。


如果您想为上述某种区域类型显示分级设色图，但数据中包含的是纬度/经度点而不是受支持的标识符，请使用 Marketplace 中的 "Choropleth Boundary Datasets" 产品来附加区域标识符。该产品包含一些数据集，其中含有各区域的实际几何形状和其他元数据。使用 Pipeline Builder 的[几何形状相交连接](/docs/foundry/pipeline-builder/transforms-geospatial/#geometry-intersection-joins)查找每个点所在的区域并附加相应的区域标识符，然后在本体管理器中配置相应的值类型。

### 链接对象

如果您想使用上述未涵盖的区域类型显示分级设色图，或者希望进一步控制区域的几何形状及各区域上的属性，可以创建一个对象类型，并为其设置所选的区域几何形状。然后，创建一个从要聚合的对象类型到该区域对象类型的多对一链接。

例如，假设您希望显示一张分级设色图，展示每个销售区域所下订单的总价值。配置本体以实现此需求的一种简单方式是：

* 一个 "Sales region" 对象类型，其地理形状属性包含每个销售区域的几何形状。
* 一个 "Order" 对象类型，具有以下属性：
  * "Sales region"，包含每笔订单下单所在区域的主键
  * "Value"，包含订单的总金额
* 从 "Order" 到 "Sales region" 的多对一关系

要显示分级设色图：

1. 使用 [搜索对话框](/docs/foundry/map/add-to-map/#add-ontology-objects) 将您的 "Order" 对象添加到地图
2. 为 "Order" 图层 [添加 **Choropleth** 显示](/docs/foundry/map/visualize-objects/#displays)
3. 在 [**Regions** 部分](/docs/foundry/map/visualize-choropleths/#grouping-objects-into-regions)] 中选择 **Linked object** 选项，并选择将 "Order" 对象与其关联的 "Sales region" 相连的链接类型。
4. 在 [样式聚合](/docs/foundry/map/visualize-choropleths/#styling-by-aggregation) 中使用 "Value" 属性，控制每个区域的颜色

## H3 六边形

对象可以包含字符串属性，其中保存来自 [H3 地理空间索引系统 ↗](https://h3geo.org/docs/) 的 H3 单元格 ID。这些 ID 将在地图上呈现为对应的六边形。

要指定某个字符串属性包含 H3 单元格 ID，请在对象类型的 **Capabilities** 选项卡中，在地理空间部分的 **H3 cell** 下选择该属性。


:::callout{theme="warning"}
H3 六边形仅会渲染在地图上，不会针对搜索建立索引。如果您需要让对象能够基于 H3 六边形进行地理空间搜索，则需要将 H3 单元格 ID 转换为 GeoJSON Polygon，并按照上述说明将其包含在 `geoshape` 属性中。
:::

## 地理校正影像

对象可以附加地理校正影像，例如卫星照片、航空影像或实体地图的扫描图。地理校正影像需要以下两个属性：

* 一个图像 URL `String` 属性，包含待渲染图像的 URL。支持的图像文件扩展名包括 `.webp`、`.webp`、`.webp`、`.webp`、`.webp`、`.bmp`、`.ico` 和 `.svg`。图像 URL 属性的 ID 用于配置图像边界属性。
* 一个图像边界 `geoshape` 属性，包含一个 GeoJSON Polygon，其中以四边形表示图像的地理校正边界范围。多边形必须按顺时针顺序指定各顶点，并从左下角开始。
  * 图像边界属性必须具有一个类型类，用于指明图像 URL 属性的 ID，格式如下：
    * Kind: `geo`
    * Value: `bounds.<image URL property ID>`，其中 `<image URL property ID>` 是图像 URL 属性的 ID。
  * 例如，如果图像 URL 属性 ID 为 `image_url`，则 typeclass 为：Kind: `geo`，Value: `bounds.image_url`


与所有 `geoshape` 属性一样，带有地理校正影像的对象也会被索引以支持地理空间搜索。

## 来自媒体集的切片影像 \[Beta]

:::callout{theme="neutral" title="Beta"}
在地图中使用媒体引用仍处于 [测试版](/docs/foundry/platform-overview/development-life-cycle/) 开发阶段，您当前的环境中可能尚不可用。该功能在积极开发过程中可能发生变化。
:::

地理参考栅格影像也可以按切片显示，方法是将 GeoTIFF 影像（`.tiff`、`.tif`）上传到 [媒体集](/docs/foundry/data-integration/media-sets/)。随后，可以将带有 [媒体引用属性](/docs/foundry/media-sets-advanced-formats/media-overview/#media-references) 的对象类型添加到地图中；当用户在地图上平移或缩放时，只会加载影像的可见部分。

## 跟踪对象

对象可以具有数值型[时间序列属性](/docs/foundry/time-series/time-series-overview/)]，用于表示对象随时间变化的纬度和经度，使用户既能查看对象随时间移动的路径，也能确定其在任意时间点的位置。

要为对象类型配置轨迹，请在对象类型的 **功能** 选项卡中，选择 **地理空间** 部分下的 **Track Latitude** 和 **Track Longitude** 属性。这两个属性都必须是数值型时间序列属性，用于表示对象随时间变化的位置。有关配置时间序列的更多信息，请参阅[时间序列设置](/docs/foundry/time-series/time-series-setup/)]；有关在地图中可视化轨迹时可用选项的更多信息，请参阅[轨迹显示](/docs/foundry/map/visualize-tracks/)]。


## 事件对象

事件对象是在某个时间点或时间段内发生的本体对象。通过在对象类型的 **功能** 选项卡中指定 **事件** 部分下的 **Event start time** 和 **Event end time** 时间戳属性，可以将对象类型配置为事件对象。


### 地图中的事件对象

如果将事件对象添加到地图中，可以将其配置为仅在当前有效时显示（即所选时间戳位于该事件的持续时段内）。

### 与地图上对象链接的事件对象

如果地图上的对象链接了事件对象，便可以将这些事件对象添加到 **时间序列** 面板中以进行时序分析，也可以在对象标签中添加当前事件计数指示器。例如，`road` 对象可以在地图上表示为线条，而 `road` 对象可能链接了 `traffic accident` 事件；用户随后可以使用这些指示器，查看任意时间点每条道路的交通事件计数。

要实现这一点，必须在对象类型的 **功能** 选项卡的 **事件** 部分中配置 **Event intent**，以指明事件的严重程度。
