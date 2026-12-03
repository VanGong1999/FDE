<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/base-types/
  原文标题: Documentation | Properties > Base types
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 基类型

属性基类型定义可存储在属性中的数据种类。有关所有受支持属性基类型的完整参考，请参阅 [属性概述](./properties-overview.md/#supported-property-types)。

**基类型**用于定义对象上的属性。属性的基类型决定用户应用程序中可为该属性执行的操作集合。除 `Map` 和 `Binary` 类型外，所有字段类型都是有效的基类型。

基类型还包括以下高级类型：

* **向量：**一种用于在对象上存储 [向量](/docs/foundry/announcements/2023-11/#configure-a-vector-property-type)，以供语义搜索使用的类型。
* **`Geopoint`：**一种用于定义表示地理[点](/docs/foundry/geospatial/ontology/#points)的属性的类型。
* **`Geoshape`：**一种用于定义表示地理[形状](/docs/foundry/geospatial/ontology/#polygons-and-lines)的属性的类型。
* **附件：**一种用于在对象上存储文件，以供[对象上的函数](/docs/foundry/functions/attachments/)使用的类型。
* **时间序列：**一种用于将属性定义为[时间序列](/docs/foundry/time-series/time-series-overview/)的类型。
* **地理时间序列：**一种用于将属性定义为对[地理时间序列](/docs/foundry/geospatial/geotemporal-series-overview/)的引用的类型。
* **媒体引用：**一种用于定义[媒体文件引用](/docs/foundry/media-sets-advanced-formats/media-overview/#media-references)的类型。
* **密文：**一种用于存储由 [Cipher](/docs/foundry/cipher/overview/) 编码的字符串值的类型。
* **Struct：**一种用于定义包含[多个字段](/docs/foundry/object-link-types/structs-overview/)的基于架构的属性的类型。

除 `Vector` 和 `Time series` 类型外，所有基类型均可用于数组，以表示属性的多个值。

## 复杂属性基类型

某些属性基类型需要额外配置或具有特定用例。有关以下属性基类型的信息，请参阅以下各节：

* **[媒体引用](#media-references)：**对存储在媒体集中的媒体项目的引用。
* **[Struct 类型](#structs)：**包含多个字段的复杂结构化数据。

### 媒体引用

**媒体引用**属性类型允许对象包含媒体内容，例如图像、视频、音频文件和文档。[媒体引用](/docs/foundry/media-sets-advanced-formats/media-overview/#media-references)指向[媒体集](/docs/foundry/data-integration/media-sets/)中的特定媒体项目。媒体引用包含有关媒体文件的信息，因此 Foundry 可以在使用媒体引用的任何位置显示相应的媒体。

#### 媒体引用格式

下面是一个媒体引用示例：

```json
{
  "mimeType": "image/png",
  "reference": {
    "type": "mediaSetViewItem",
    "mediaSetViewItem": {
      "mediaSetRid": "ri.mio.main.media-set.00000000-0000-0000-0000-00000000000",
      "mediaSetViewRid": "ri.mio.main.view.00000000-0000-0000-0000-00000000000",
      "mediaItemRid": "ri.mio.main.media-item.00000000-0000-0000-0000-00000000000"
    }
  }
}
```

媒体引用包括以下内容：

* **`mimeType`：**文件的媒体类型。
* **`reference`：**包含媒体集 RID、视图 RID 和特定媒体项目 RID 的引用。

#### 配置媒体引用属性

具有媒体引用属性的对象类型由数据集提供支持。相应的数据集必须包含一个媒体引用列，该列将映射到媒体引用属性。此列类型专为存储媒体引用值而设计，可确保您的本体对象与媒体集之间正确集成。


此外，媒体引用属性必须有一个或多个**媒体源**，可在对象类型的**功能**选项卡中配置。如果该属性有多个媒体源，您可以选择其中一个作为**上传目标**，以控制使用哪个媒体集存储通过对象编辑上传的媒体项。


### 结构体

**结构体**是一种本体属性基类型，允许用户创建包含多个字段的基于模式的属性。结构体属性由结构体类型的数据集列创建。有关结构体的更多信息，请参阅完整的[结构体](/docs/foundry/object-link-types/structs-overview/)文档。
