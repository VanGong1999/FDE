<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/
  原文标题: Documentation | Object and link types > Types reference
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 类型参考

定义您的 Palantir 本体（Ontology）时，可以使用多种类型来表示您导入 Foundry 的数据在现实世界中的定义。Foundry 中使用的类型分为*本体*类型或*数据*类型：

* **本体类型**用于将现实世界领域建模到本体中。
* **数据**类型用于表示数据值。Foundry 中的数据类型借鉴了 [RDF ↗](https://w3c.github.io/rdf-concepts/spec/#section-Datatypes)、[OWL ↗](https://www.w3.org/TR/owl-ref/#Datatype) 和 [XSD ↗](https://www.w3.org/TR/xmlschema-2/#datatype) 中类似的概念。

## 本体资源

以下类型可用于构建和定义您的本体。

### 对象类型

**对象类型**是对现实世界实体或事件的模式定义，由各个对象组成。例如，`JFK` 和 `LHR` 都可以是某个 `Airport` 对象类型的对象。

[进一步了解对象类型。](/docs/foundry/object-link-types/object-types-overview/)

#### 属性

对象类型的**属性**是用于表征现实世界实体或事件的特征。例如，如果 `LHR` 是 `Airport` 对象类型的一个对象，则 `name` 和 `country` 是 `Airport` 的属性。对于 `LHR` 对象，其属性值如下：

* **名称：** LHR
* **国家：** 英国

[进一步了解属性。](/docs/foundry/object-link-types/properties-overview/)

### 共享属性

**共享属性**是可用于本体中多个对象类型的属性。共享属性支持跨对象类型的一致数据建模，以及属性元数据的集中管理。

[进一步了解共享属性。](/docs/foundry/object-link-types/shared-property-overview/)

### 链接类型

**链接类型**是两个对象类型之间关系的模式定义。**链接**指向两个对象之间该关系的一个实例。

[进一步了解链接类型。](/docs/foundry/object-link-types/link-types-overview/)

### 操作类型

**操作类型**是对用户可一次性对对象、属性值和链接进行的一组更改或编辑的模式定义。操作类型还包括操作发生时产生的副作用行为。在本体中配置操作类型后，最终用户可以通过应用操作来更改对象。

[进一步了解操作类型。](/docs/foundry/action-types/overview/)

### 对象类型组

对象类型组是一种分类原语，可帮助用户更有效地搜索和浏览其本体。

[进一步了解对象类型组。](/docs/foundry/object-link-types/type-groups/)

### 接口

**接口**是一种本体类型，用于描述对象类型的结构及其能力。接口为对象类型提供多态性，从而支持以一致方式对具有共同结构的对象类型进行建模和交互。

进一步了解[接口](/docs/foundry/interfaces/interface-overview/)。

## 对象类型与对象的区别

下面通过示例阐明对象类型与对象之间的区别；链接类型与链接之间的区分也同理。

### 对象类型定义

对象类型定义（有时简称“对象类型”）是指有关本体实体（例如对象类型、链接类型和操作类型）的类型级信息。例如，对象类型的元数据可以包括显示名称、属性名称、属性数据类型和描述。元数据并非指对象类型的属性或主键中的实际数据或值；这些实际数据和值被视为本体数据。

### 对象实例

对象实例（有时简称为“对象”）是本体中特定实体实例的实际主键和属性值。例如，`Airplane` 对象类型可以有一个对象实例，其中 `Plane ID` 属性的值为 `my_plane_id1`，`Maximum Occupancy` 属性的值为 `240`。

## 值类型

**值类型**是围绕字段类型构建的语义封装，由元数据和约束组成，可增强类型安全、提升表达力并提供额外的上下文。值类型封装特定领域的数据类型，并以可在整个平台中复用的方式执行数据验证。常用的值类型包括电子邮件地址、URL、UUID 和枚举。

字段类型和基础类型采用静态定义，而值类型则针对给定的[空间](/docs/foundry/security/orgs-and-spaces/)进行定制。因此，用户无法创建新的字段类型或基础类型，但可以动态创建**值类型**。

[详细了解值类型。](/docs/foundry/object-link-types/value-types-overview/)
