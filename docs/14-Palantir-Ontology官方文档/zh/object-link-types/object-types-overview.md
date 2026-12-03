<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/object-types-overview/
  原文标题: Documentation | Object types > Overview
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 对象类型

**对象类型**是现实世界实体或事件的模式定义。
**对象或对象实例**指对象类型的单个实例；一个对象对应一个现实世界实体或事件。
**对象集**指多个对象实例的集合；也就是说，对象集表示一组现实世界实体或事件。

例如，在本体管理器中，您可以创建一个 `Employee` 对象类型，用于定义“所有员工”或该类型下所有对象的特征。对象指 `Employee` 对象类型的单个实例，例如假设存在的员工“Melissa Chang”、“Akriti Patel”或“Diego Rodriguez”。“所有资深员工”之类的对象组表示一个对象集。

同样，在本体管理器中，您可以创建一个 `Flight` 对象类型，用于定义“所有航班”或该类型下所有对象的特征。对象指 `Flight` 对象类型的单个实例，例如“JFK → SFO 2021-02-24”或“TLV → LHR 2020-04-16”。“所有已抵达航班”之类的对象组表示一个对象集。

支撑本体的概念与数据集结构中存在类似的概念。本体中对象类型的定义类似于数据集的定义，而对象的定义类似于数据集中行的定义。对象集的定义类似于数据集中经过过滤的行集合。例如，`Employee` 数据集可以定义“所有员工行”的模式。在这种情况下，单行指单个员工，例如“Melissa Chang”、“Akriti Patel”或“Diego Rodriguez”。如果根据任期对数据集进行过滤，您将得到一组表示“所有资深员工”的行。

Foundry 本体并非抽象的数据模型，而是将每个本体概念映射到组织的实际数据，使这一数据资产能够支持现实世界中的应用。对象的创建和显示依赖于在用户应用中添加支持的数据源，或配置用于在本体管理器中创建对象类型的操作。要从现有数据中创建 `Employee` 类型的对象，组织可以为 `Employee` 对象类型添加支持的数据源，并将员工目录及其他企业数据接入本体。如果所有对象都将通过操作创建，则可以改为[创建不带支持数据源的对象类型](/docs/foundry/object-link-types/create-object-type/#create-an-object-type-without-a-backing-datasource)。

先了解如何[创建对象类型](/docs/foundry/object-link-types/create-object-type/)。
