<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/structs-overview/
  原文标题: Documentation | Structs > Overview
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 结构体

**结构体**是一种本体属性[基础类型](/docs/foundry/object-link-types/base-types/)，它允许单个属性保存多个字段，而不是只保存一个值。定义属性时，你可以声明这些字段，每个字段都有自己的名称和类型。你可以用这种方式为许多常见的对象属性建模。例如，`Full Name`属性可以保存`firstName`和`lastName`字段，`Address`属性可以保存`street`、`city`、`postalCode`和`country`。

结构体属性由单个数据源列作为支撑，该列的类型本身也是结构体。在本体管理器中，创建结构体属性时，你需要将该列选为属性的**支撑列**](/docs/foundry/object-link-types/create-struct-type/)。字段值最初可以来自不同的数据源，只要在定义本体属性之前将它们合并到单个结构体类型列中即可。

## 结构体配置

结构体属性具有以下限制：

* 结构体属性不能包含另一个结构体。
* 结构体字段不能是数组，但结构体属性本身可以保存结构体数组。
* 结构体属性必须至少包含一个字段。
* 结构体属性字段目前仅支持以下类型：
  * `BOOLEAN`
  * `BYTE`
  * `DATE`
  * `DECIMAL`
  * `DOUBLE`
  * `FLOAT`
  * `GEOPOINT`
  * `INTEGER`
  * `LONG`
  * `SHORT`
  * `STRING`
  * `TIMESTAMP`

## 查询语义

结构体的索引方式与 [ElasticSearch 对象字段类型 ↗](https://www.elastic.co/docs/reference/elasticsearch/mapping-reference/object)] 类似，这意味着查询会独立评估每个字段条件。当结构体属性保存数组时，即使数组中的任何单个结构体都不满足所有条件，查询也可以匹配某个对象。

例如，假设有一个`Full Name`属性保存一组值。如果某个对象存储了`[{"firstName": "Ada", "lastName": "Chen"}, {"firstName": "Blake", "lastName": "Moreau"}]`，那么针对`"firstName": "Ada" AND "lastName": "Moreau"`的查询会匹配该对象。第一个值满足`firstName`条件，第二个值满足`lastName`条件，因此即使两个值单独来看都不同时满足两个条件，查询仍会同时满足这两个条件。

## 当前支持级别

对结构体属性的支持仍在扩展中，因此其可用性因 Palantir 平台中的应用而异。目前，以下应用和服务支持结构体：

* **[本体管理器](/docs/foundry/ontology-manager/overview/)：** 定义和编辑结构体。
* **[操作](/docs/foundry/action-types/overview/)：** [创建和修改结构体属性值](/docs/foundry/action-types/actions-on-structs/)。
* **[Pipeline Builder](/docs/foundry/pipeline-builder/overview/)：** 定义和编辑结构体。
* **[Workshop](/docs/foundry/workshop/overview/)：** 将结构体属性显示为变量并加以使用。
* **[Marketplace](/docs/foundry/marketplace/overview/)：** 打包和安装结构体属性。
* **[对象浏览器](/docs/foundry/object-explorer/search-objects/)：** 根据结构体属性值搜索对象。结构体字段搜索功能正在开发中。
* **[本体 SDK](/docs/foundry/ontology-sdk/overview/)：** 加载结构体属性，并根据结构体属性值搜索对象。并非所有本体 SDK 都支持结构体属性，请参阅[不支持的属性类型](/docs/foundry/ontology-sdk/unsupported-types/#object-types-unsupported-property-types)文档。
* **[函数](/docs/foundry/functions/overview/)：** TypeScript v2 和 Python 函数支持结构体参数和结构体属性编辑。有关结构体属性编辑的文档，请参阅 [TypeScript v2](/docs/foundry/functions/typescript-v2-ontology-edits/#edits-on-struct-properties)函数和 [Python](/docs/foundry/functions/python-ontology-edits/#edit-struct-properties)函数。

Object Storage v1（Phonograph）将不支持结构体。目前，您只能从数据集和受限视图创建结构体属性。
