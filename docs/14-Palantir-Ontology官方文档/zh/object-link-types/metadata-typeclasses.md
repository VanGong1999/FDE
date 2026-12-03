<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/metadata-typeclasses/
  原文标题: Documentation | Metadata > Type classes
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 类型类

类型类可应用于属性、链接类型和操作类型。除 `analyzer` 类型类别（会影响 [索引](/docs/foundry/object-indexing/overview/) 行为）外，类型类还定义可由与本体交互的用户应用程序解读的额外元数据。例如，某些 `hubble` 属性类型类的规范会影响属性值在 [对象视图](/docs/foundry/object-views/overview/) 中的呈现方式。

下方图表列出了已知类型类。该图表中的列如下：

* **已弃用**列表示类型类是否仍受支持。
  * **已弃用**列还表示类型类现在是否应在 **功能**页面中配置。
    * 在本体管理器中，对象类型现在设有 **功能**页面，用于配置过去定义为类型类的功能。所有受支持类型类的配置都将迁移到 **功能**页面。
* **类型**列表示类型类应用于属性、链接类型（以前称为关系）还是操作类型。
* **类别**和**名称**列包含两个用户定义字段中的字符串值，这些字段的值是在本体管理器中添加类型类时设置的。Foundry 产品使用这些值为类型类添加标签。


* **描述**列说明：对于已添加表中所示类型类的属性值、链接或操作，用户应用程序与其交互时应具备的行为。
  * [对象浏览器](/docs/foundry/object-views/overview/) 是使用 `hubble` 类型类的应用程序。
  * [Quiver](/docs/foundry/quiver/overview/) 是使用 `timeseries` 类型类的应用程序。

|Deprecated        |类型	|类型类	|名称	| 描述                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|---	|---	|---	|---	|--- |
|	|Property	|hubble	|media\_url	| 在对象视图中显示该属性时，将其呈现为媒体项目。 |
|Deprecated	|Property	|hubble	|editable	| 在对象视图中显示该属性时，允许用户编辑该属性。请改用[内联编辑](/docs/foundry/action-types/inline-edits/#object-explorer-inline-edits)。 |
|	|Property	|hubble	|icon	| 指示存储为属性值的 URL 是否包含对象的图标。 |
|Deprecated	|Relation	|hubble	|creatable	| 允许用户从对象视图中的“关联对象视图”组件创建特定链接类型的新对象。该类型类应用于关系，允许用户创建一对多关系中“多”端的对象类型。有关允许用户创建新链接的受支持方式，请参阅[操作](/docs/foundry/action-types/overview/)。 |
|Deprecated	|Property	|hubble	|endorsement\_status:<br>endorsed	| 当添加到对象类型的主键属性时，将对象在对象浏览器和对象视图中标记为 `endorsed`。 |
|Deprecated	|Property	|hubble	|endorsement\_status:<br>not\_endorsed	| 当添加到对象类型的主键属性时，将对象在对象浏览器和对象视图中标记为 `work in progress`。 |
|Deprecated	|Property	|hubble	|thumbnail	| 将存储为属性值的 URL 用作搜索结果卡片的缩略图。<br><br>这仅适用于旧版对象浏览器。 |
|Deprecated	|Property	|hubble	|array	| 该类型类过去用于确保属性以数组格式显示，但数组现已是本体管理器中受正式支持的基础属性类型。 |
|Deprecated	|Property	|hubble	|default\_sort\_descending	| 在对象浏览器中自动按列的降序值排序。<br><br>这仅适用于旧版对象浏览器。 |
|Deprecated	|Property	|hubble	|quick\_filter	| 在对象浏览器列表视图中，这些属性可作为默认过滤器使用。<br><br>这仅适用于旧版对象浏览器。 |
|	|Relation	|hierarchy	|parent	| 表示链接类型中的链接方向代表层级中的父级。随后，对象视图将在该层级的对象视图顶部显示面包屑导航（例如，'Europe -> France -> Paris -> Rue Cler'）。 |
|	|Property	|choropleth\_map\_<br>config\_id	|\<map\_config\_id>	| 对于任何包含地理区域值（即国家/地区代码）且这些值可在地图上绘制的属性类型，都可以创建分级设色图。所需类型类为 `kind`，其类型为 `choropleth_map_config_id`，`name`取决于该属性包含的区域代码类型。<br><br>例如：<br>- 对于国家/地区，使用 `countries`<br>- 美国州 → `us_states`<br>- 美国县 → `us_counties`<br>- 美国邮政编码 → `us_zip_codes`<br><br>如需其他区域边界选项，或在添加此类型类时需要进一步协助，请联系 Palantir 代表。<br><br>配置选项包括更改聚合类型以及所用色阶。<br><br>要使用此类型类，必须将 `selectable` 或 `sortable` 渲染提示应用于该属性。 |
|Deprecated		|Property	|oe\_home\_page\_<br> object\_type\_group	|\<your\_object\_type\_ <br> group\_name>	| 将此类型类添加到对象类型的主键属性，以把该对象类型添加到某个组中。<br><br>请确保拼写正确，以免重复创建分组。配置的对象类型分组会显示在对象浏览器的主页上。<br><br>如果已配置分组，任何未添加到分组且未隐藏的对象类型都会显示在页面底部的“其他”组下。此功能已由对象类型分组能力取代。 |
|	|Action type	|hubble-oe	|hide-action	| 在对象浏览器和对象视图中隐藏该操作类型；否则，它们会自动显示在 `Actions` 按钮的下拉菜单中。 |
|   |Action type    |hubble-oe-object-set-rid    |\<object\_type\_RID>   | 用于创建动态对象集的研究型功能。 |
|   |Action type    |hubble-oe-security-rid      |\<compass\_RID>   | 用于创建动态对象集的研究型功能。 |
|	|Action type	|actions	|generate\_uuid	| 将字符串参数替换为 UUID。 |
|	|Action type	|actions	|prefill\_current\_user	| 将字符串参数替换为当前用户。 |
|	|Action type	|actions	|view\_object\_with\_type	| 在成功通知中显示已创建或修改的对象。 |
|Deprecated	|Property	|analyzer	|not\_analyzed	| 防止 [Lucene ↗](https://lucene.apache.org/) 对该属性进行分词；适用于包含短横线等字符的标识符属性。<br><br>要配置分析器，请前往 **Properties > Interaction**，其中包含用于选择分析器的下拉菜单。|
|Deprecated	|Property	|analyzer	|simple / standard / whitespace / english / french / japanese / arabic / korean / german / combined\_arabic\_english| 适用于特定语言和使用场景的分析器。其中大多数基于 Lucene 内置分析器实现，但少数是自定义插件。<br>旧版 [Object Storage v1](/docs/foundry/object-databases/object-storage-v1/) 不支持韩语和德语。<br><br>要配置分析器，请前往 **Properties > Interaction**，其中包含用于选择分析器的下拉菜单。|
|Deprecated	|Property	|analyzer	|not\_indexed	| 防止 Lucene 对该属性建立索引；适用于无需搜索或聚合的属性。<br><br> 此类型类不再用于管理属性是否应建立索引，因为此功能现由 `searchable` [渲染提示](/docs/foundry/object-link-types/metadata-render-hints/) 管理。 |
|Deprecated	|Property	|multipass	|user\_id	| 当应用于值包含 Multipass UID 的属性时，该属性在对象浏览器和对象视图中将呈现为用户的用户名（由 multipass:given-name 和 multipass:family-name 属性组成）。<br><br>此类型类不再用于确保属性以用户名格式显示；本体管理器的值格式化功能现已支持 Multipass UID。 |
|Deprecated	|Property	|global	|\<your\_property\_id>	| 可用于将属性标记为全局属性。只要需要按此属性筛选的每个对象类型上的属性具有相同的 property\_id 和全局类型类，就可以按一个公共属性筛选多个对象类型。<br><br>这仅适用于旧版对象浏览器。	|
|Deprecated	|Property	|geo	|geojson	| 指示该属性包含 GeoJSON 数据（例如多边形、线条等）。[地图应用](/docs/foundry/map/overview/)会在地图上呈现此 GeoJSON。已弃用：请改用 `geoshape` 属性类型。	|
|Deprecated	|Property	|geo	|latitude	| 指示该属性包含用于 [地图应用](/docs/foundry/map/overview/)的纬度。已弃用：请改用 `geopoint` 属性类型。 |
|Deprecated	|Property	|geo	|longitude	| 指示该属性包含用于 [地图应用](/docs/foundry/map/overview/)的经度。已弃用：请改用 `geopoint` 属性类型。 |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|geo	|altitude	| 指示该属性包含相对于海平面的高度/海拔（以米为单位），用于启用 3D 模式的 [地图应用](/docs/foundry/map/overview/)。 |
|    |Property   |vertex   |link\_merge    | 对于 Vertex 和 Vortex 的关联对象“搜索周边”，始终将此对象视为中介对象：此对象不再显示在“关联对象”列表中，但其二级链接仍会显示，并且该对象会在图中呈现为边。将类型类应用于对象的主键。    |
|    |Relation   |vertex   |link\_merge\_incoming    | 与 `link_merge` 相同，但仅适用于此特定关系：合并链接的对象是该关系的目标端/to 端。    |
|    |Relation   |vertex   |link\_merge\_outgoing    | 与 `link_merge` 相同，但仅适用于此特定关系：合并链接的对象是该关系的源端/from 端。    |
|    |Relation   |vertex   |component   | 对于 Vertex 图表，指示与基础对象链接的对象，这些对象将用于图表。    |
|    |Property   |vertex   |component\_subtype    | 对于 Vertex，允许比对象类型更细粒度的分组。将类型类应用于对象的主键。    |
|    |Property   |vertex   |event\_intent.\<intent\_>    | 在事件的主键属性上设置此项，以在 Vertex 和 Vortex 中使用该事件，其中 `intent` 表示事件/警报的颜色/严重程度（danger、warning、primary 或 success）。例如：`event_intent.danger`    |
|    |Property   |vertex   |event\_value    | 指示表示事件数值的属性。    |
|    |Property   |vertex   |event\_value\_unit.\<unit\_>    | 将此项与 `event_value` 一同设置，其中 `unit` 是事件数值的计量单位。例如：`event_value_unit.Kilograms`    |
|    |Property   |vertex   |event\_property    | 在 Vertex 和 Vortex 的事件卡片中显示此属性。    |
|    |Property   |vertex   |min    | 对于时间序列对象：当序列值低于此最小值时，Vertex 将发出警报。 |
|    |Property   |vertex   |max    | 对于时间序列对象：当序列值超出此最大值时，Vertex 将发出警报。 |
|    |Property   |vertex   |threshold\_measure.\<measure\_>    | 对于 Vertex，请在对象的主键属性上设置此项，以指定用于设定阈值的度量。例如：`threshold_measure.Temperature`    |
|    |Property   |vertex   |threshold\_high\_limit    | 与 `threshold_measure` 结合使用，以指定表示上限阈值的属性。 |
|    |Property   |vertex   |threshold\_low\_limit    | 与 `threshold_measure` 结合使用，以指定表示下限阈值的属性。 |
|    |Property   |vertex   |threshold\_exceed\_intent.\<intent\_>    | 将此项与 `threshold_measure` 一同设置在对象的主键属性上，其中 `intent` 表示阈值突破的颜色/严重程度（danger、warning、primary 或 success）。例如：`threshold_exceed_intent.danger`    |
|    |Property   |vertex   |key\_measure.\<measure\_>    | 在此处列出的度量将显示在 Vertex 主页上。例如：`key_measure.Temperature`    |
|Deprecated    |Property   |vertex   |enum\_values    | 对于时间序列对象：由数值映射到字符串值的 JSON 映射。该类型类不再受支持。    |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|timeseries\_id	| 当应用于时间序列对象的主键时，此类型类指定该对象的*序列标识符*（`seriesId`）。该属性必须在所有时间序列对象中全局唯一，并且是使对象能够在 Quiver 中被发现的唯一必需类型类。 |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|timeseries\_measure	| 指定时间序列对象[度量](/docs/foundry/quiver/timeseries-overview/)的属性。<br><br>注意：`timeseries.timeseries_sensor_type` 类型类过去用于相同目的；该类型类仍可继续使用，但为保持一致性，请使用 `timeseries.timeseries_measure`。 |
|Deprecated	|Property	|timeseries	|timeseries\_sensor\_type	| 参见上文 `timeseries_measure`。 |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|timeseries\_units	| 指定时间序列对象*数值*单位的属性（例如，股票价格时间序列可能以 `dollars` 为数值单位）。 |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|timeseries\_internal\_interpolation	| 指定时间序列对象默认*内部插值方式*的属性。内部插值是 Quiver 推断相邻数据点之间序列值的方法。 |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|timeseries\_root\_object\_id	| 指定时间序列对象[根对象](/docs/foundry/quiver/timeseries-overview/)的属性。每个时间序列对象只能有一个根对象。 |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|timeseries\_is\_enum	| 对于任何包含枚举值的时间序列，都必须设为 `true` 的布尔属性。<br><br>注意：此要求为临时要求，未来可能会更改。 |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|timeseries\_is\_deprecated	| 对于时间序列，设为 `true` 时会将其从对象浏览器和对象视图的搜索结果中筛除的布尔属性。<br><br>注意：这只会将相应时间序列从 Quiver 的结果中筛除，不会影响其他应用程序中的搜索结果。 |
|	|Relation	|timeseries	|parent	| 描述时间序列对象与各父对象之间的链接，类似于 `hierarchy.parent`。 |
|   |Property   |timeseries |timeseries\_is\_value\_inverted | 设为 true 时，此布尔属性会自动反转 Quiver 中时间序列的 y 轴值，使数值向下递增。这适用于绘制时间与深度关系序列，例如跟踪地下钻探作业随时间变化的进度。   |
|   |Property   |timeseries |timeseries\_depth\_units  | 应用于包含复杂序列（深度序列、完井序列和光纤序列）深度单位的属性。常规 `timeseries.timeseries_units` 属性用于深度序列和完井序列的数值单位。   |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|event\_id	| 指定事件对象*事件标识符*（`eventId`）的属性。该标识符应在所有事件对象中全局唯一。 |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|event\_start\_time	| 指定事件对象开始时间的属性。该字段应为时间值（例如，`TIMESTAMP)`。 |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|event\_end\_time	| 指定事件对象结束时间的属性。该字段应为时间值（例如，`TIMESTAMP)`。 |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|event\_description	| 指定事件对象字符串描述的属性。如果事件对象类型将用于[标注回写](/docs/foundry/quiver/timeseries-overview/)，则此属性为必需项。 |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|event\_root\_object\_id	| 指定事件对象[根对象](/docs/foundry/quiver/timeseries-overview/)的属性。每个事件对象只能有一个根对象。 |
|Configure in <br>**Capabilities** page <br>of object type	|Property	|timeseries	|event\_linked\_series\_id	| 指定事件对象所关联的[序列对象](/docs/foundry/quiver/timeseries-overview/)的属性。该字段支持字符串数组和单个字符串。 |
