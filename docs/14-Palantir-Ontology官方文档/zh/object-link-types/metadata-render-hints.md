<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/metadata-render-hints/
  原文标题: Documentation | Metadata > Render hints
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 渲染提示

Foundry 使用**渲染提示**，向 [Object Storage v1 (Phonograph)](/docs/foundry/object-databases/object-storage-v1/)] 和平台中的用户应用传达有关 [Palantir 本体（Ontology）属性](/docs/foundry/object-link-types/properties-overview/)] 使用方式的信息。例如，字符串属性上的 `sortable` 渲染提示会通知应用允许用户按该属性排序，例如在时间线或图表中。

许多渲染提示与对象类型的重建索引性能有关。例如，您可以使用渲染提示向 [Object Storage v1 (Phonograph)](/docs/foundry/object-databases/object-storage-v1/)] 表明某项属性在应用中无需聚合或排序，从而减少 Object Storage v1 在索引这些属性时需要执行的工作。

您可以在属性编辑器的属性窗格中选中和取消选中渲染提示（见下图）。


下表列出了每种可用渲染提示的**名称**和**描述**。表中还提供了渲染提示的两项技术细节：“添加原始索引？”和“需要重建索引？”（如下所述）。

* **添加原始索引？**
  * 为了应用会添加原始索引的渲染提示，Object Storage v1 (Phonograph) 会在存储底层数据集时创建另一个索引，以存储渲染提示信息。
  * 由于存在这个额外索引，对于已应用渲染提示的属性，有两列会计入索引到 Object Storage v1 (Phonograph) 的列总数。
  * 这也解释了为什么取消选中这些渲染提示可以提升向 Object Storage v1 (Phonograph) 重建索引的性能。
* **需要重建索引？**
  * 有些渲染提示在本体管理器中保存其选中状态后，就会立即在用户应用中生效。
  * 对于其他需要重建索引的渲染提示，必须先将对象类型的底层数据源重新索引到 Objects Storage V1 (Phonograph)，然后更改才会反映在用户应用中。
  * 您可以等待下一次触发的重建索引，也可以通过导航至对象类型的 **Datasources** 选项卡，然后选择 **Phonograph** 窗格中的蓝色 **Reindex** 按钮，手动启动重建索引。

|名称   |描述    |添加原始索引？    |需要重建索引？  |
|---    |---    |---    |---    |
|Disable formatting |- **启用**（如果属性值不应按照浏览器所在地区的本地数值格式标准在对象视图中进行格式化）。   |   |   |
|Identifier |- **启用**以提高重建索引性能，并指定主键和外键：这些键的基础类型为数值，且无需进行格式化或按数字处理。 <br>    - 例如，对象视图不会将属性值格式化为数字，对象浏览器也不会提供按范围筛选这些键的功能。    |   |   |
|Keywords   |- **启用**以在对象视图中显示属性时，在专属部分中突出显示此属性。     |   |   |
|Long text  |- **启用**（如果属性值包含大量文本）。 <br>    - 例如，对象视图将以更易读的格式显示此属性的值。    |   |   |
|Low cardinality    |- **启用**以向应用程序表明此属性可能取值不多。 <br>    - 例如，某些对象视图小组件仅允许筛选可能取值不多的属性。 <br>- 必须将 Searchable 渲染提示与 Low cardinality 一并选中。     |yes    |yes    |
|Selectable |- 对于字符串属性，**启用**以允许用户对该属性执行聚合。 <br>    - 例如，对象浏览器中的直方图和对象视图中的图表将对该属性进行聚合。 <br>- 对于数值和日期属性，**启用**以允许用户对精确词项值执行聚合，而不只是对分布执行聚合。 <br>- 如果应用程序不会对该属性进行聚合，**禁用**此项以提高重建索引性能。 <br>- **启用**此项以使用 Exact Match 过滤功能。 <br>- 必须将 Searchable 渲染提示与 Selectable 一并选中。     |yes    |yes    |
|Sortable   |- 对于字符串属性，**启用**以允许用户按此属性排序。 <br>    - 数值和日期属性始终可排序。 <br>    - 例如，对象视图中的时间线和图表将按此属性排序。 <br>- 如果应用程序不会按此属性排序，**禁用**此项以提高重建索引性能。 <br>- **不推荐用于数组**，因为数组将根据数组中的最小值进行排序。 <br>- 必须将 Searchable 渲染提示与 Sortable 一并选中。     |yes    |yes    |
|Searchable |- 如果应用程序不会搜索此属性或按此属性排序，**禁用**此项以提高重建索引性能。 <br>    - 如果属性包含很长的字符串，性能提升将尤为显著。 <br>- 必须选中 Searchable，应用程序才能使用 Selectable、Sortable 或 Low cardinality 渲染提示。     |yes    |yes    |
|Enable leading wildcards   |- 对于字符串属性，**启用**以支持前导通配符查询。 <br>- 必须将 Searchable 渲染提示与 Enable leading wildcards 一并选中。     |yes    |yes    |
|Enable regex queries   |- 对于字符串属性，**启用**以支持正则表达式查询。 <br>- 必须将 Searchable 渲染提示与 Enable regex queries 一并选中。     |yes    |yes    |
