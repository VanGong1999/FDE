<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/link-types-overview/
  原文标题: Documentation | Link types > Overview
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 链接类型

**链接类型**是两个对象类型之间某种关系的模式定义。**链接**表示同一 Palantir 本体（Ontology）中两个对象之间该关系的一个具体实例。

例如，在本体管理器中，你可以在 `Employee` 对象类型与 `Company` 对象类型之间创建一个链接类型，用于定义 `Employee` 与 `Employer` 之间的关系。链接指向 `Employee → Employer` 链接类型的一个具体实例，例如假想员工“Melissa Chang”与其雇主“Acme, Inc.”之间的关系。

同样，在本体管理器中，你可以在 `Flight` 对象类型与 `Aircraft` 对象类型之间创建一个链接类型，用于定义 `Scheduled Flight` 与 `Assigned Aircraft` 之间的关系。链接指向 `Scheduled Flight → Assigned Aircraft` 链接类型的一个具体实例，例如“JFK → SFO 24-02-2021”与其指派飞机“Boeing 737-123”之间的关系。

同一类型的两个对象之间也可以存在链接。可以在 `Employee` 对象类型与其自身之间定义 `Direct Report ↔ Manager` 链接类型。

不支持跨不同本体连接对象类型。在这种情况下，你或许更适合使用共享本体。

## 方向性

链接类型是双向的：它始终具有两个**侧**，分别对应所关联的两个对象类型。链接类型的每一侧均可独立遍历，并拥有自己的显示名称和 [API 名称（TSv1）](/docs/foundry/functions/api-objects-links/)]。例如，单个 `Flight ↔ Aircraft` 链接类型包含 `Flight` 侧和 `Aircraft` 侧。在代码中，调用 `flight.assignedAircraft.get()` 会遍历该链接类型的 `Aircraft` 侧，以检索分配给某航班的飞机；调用 `aircraft.flights.all()` 则会遍历 `Flight` 侧，以检索分配给该飞机的航班。这些示例使用 TSv1 语法；其他语言通过相同的两个侧进行遍历。

在两个对象类型之间创建一个链接类型，不会隐式创建第二个反向链接类型。该单一链接类型本身已支持通过两侧进行双向遍历，因此无需分别定义从 `Aircraft` 到 `Flight` 的链接类型，以及从 `Flight` 到 `Aircraft` 的另一个链接类型来表示同一关系。

你可以在同一对对象类型之间定义多个彼此不同的链接类型，但每个链接类型都表示一种独立的现实关系，而不是现有链接类型的反向关系。例如，除了表示指派飞机的 `Flight ↔ Aircraft` 链接类型外，你还可以定义第二个独立的 `Flight ↔ Aircraft` 链接类型来表示计划维护记录。每个链接类型的各侧都需要具有唯一的 [API 名称](/docs/foundry/object-link-types/create-link-type/#define-link-type-names)]，以便应用程序区分这些关系。

支撑本体的概念与数据集结构中的概念类似。本体中链接类型的定义类似于两个数据集之间的连接，而链接的定义则类似于一行记录与另一个数据集中与之对应的同一行记录的字段之间的连接。例如，你可以将 `Employee` 数据集与 `Company` 数据集连接起来，以探索 `Employees` 与其 `Employers` 之间的关系。在连接后的数据集中，将“Melissa Chang”与其雇主“Acme, Inc.”连接在同一行中的记录表示一个链接。

Palantir 本体（Ontology）并非抽象的数据模型，而是将每个本体概念映射到组织的实际数据，使这一数据资产能够为现实世界中的应用提供支持。在本体管理器中，为链接类型所引用的对象类型添加支撑数据源，即可在用户应用中创建并显示链接。如果链接类型所关联的对象类型之间是多对多关系，则由数据源直接支撑该链接类型。要创建 `Employee → Employer` 类型的链接，组织需要为 `Employee` 和 `Company` 对象类型添加支撑数据源，并将其员工目录及其他企业数据接入本体。

首先了解如何[创建新的链接类型](/docs/foundry/object-link-types/create-link-type/)。
