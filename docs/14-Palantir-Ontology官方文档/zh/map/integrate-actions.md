<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/integrate-actions/
  原文标题: Documentation | Integrate data for the map > Ontology Actions for the map
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 本体操作

您可以在本体中配置[操作](/docs/foundry/action-types/overview/)，用户可以在地图应用中将其应用于地理空间对象。例如，这些操作可用于根据选中的点以及在地图上绘制的多边形或线来创建或编辑对象。

## 点操作

当用户右键单击地图或点对象时，操作菜单将显示所有适用于地理空间点的本体操作。要定义适用于点的操作，该操作必须具有以下两者之一：

* 一个 `String` 参数，其类型类别为：Kind：`geo` Value：`geopoint`（数据将是 `latitude,longitude` 的字符串），或 <br><br>
   <br><br>

* 两个 `Double` 参数：
  * 一个用于传入纬度，其类型类别为：Kind：`geo` Value：`latitude`，以及
  * 一个用于传入经度，其类型类别为：Kind：`geo` Value：`longitude`。



## 形状操作

当用户选择多边形对象或在地图上绘制形状时，**操作**菜单将显示所有适用于地理空间形状的本体操作。要定义适用于形状的操作，该操作必须具有一个 `String` 参数，其类型类别为：Kind：`geo`，Value：`geojson`，其中数据将是 GeoJSON 几何字符串。


## 使用操作编辑对象 `geoshape` 属性

可以对操作进行配置，以允许用户在地图上编辑对象的 `geoshape` 属性。用户可以选择该对象，从 **操作**菜单中选择相关操作，然后根据需要修改形状（例如，添加或移动点、执行缓冲区分析或平移形状）。


要配置操作以允许用户在地图上编辑对象的 `geoshape` 属性，请为所需的对象类型创建一个 "Modify object" 操作，该操作包含一个满足以下要求的参数：

* 是一个 `String` 参数
* 映射到要更新的对象的 `geoshape` 属性
* 默认值为禁用
* 类型类别为：Kind：`geo`，Value：`geojson`
* 类型类别为：Kind：`geo`，Value：`prefill`
