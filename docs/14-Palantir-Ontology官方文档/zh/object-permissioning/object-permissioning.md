<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-permissioning/
  原文标题: Documentation | Object permissioning > Overview
  所属栏目: object-permissioning
  抓取时间: 2026-12-02
-->
# 对象权限

Foundry 本体（Ontology）允许对所有本体实体实施精细、稳健且灵活的安全控制。这些实体包括[对象类型](/docs/foundry/object-link-types/object-types-overview/)、[链接类型](/docs/foundry/object-link-types/link-types-overview/)和[操作类型](/docs/foundry/action-types/overview/)，以及[对象和链接](#objects-and-links)（即数据本身）。

我们可以从两个层面来理解本体的授权结构：本体资源，以及对象和链接。

## 本体资源

对象类型、链接类型和操作类型等本体资源定义了本体的模式。例如，对象类型可以包含显示名称、属性名称、属性数据类型和描述。这些资源不引用实际的属性值或主键值；实际的属性值和主键值包含在对象和链接中。

[详细了解本体资源的权限。](/docs/foundry/object-permissioning/ontology-permissions/)

## 对象和链接

对象和链接是本体中的数据，其中包含实际的主键值和属性值。例如，一个 Airplane 对象类型可以包含一个具有 `Plane ID` 属性（值为 `my_plane_id1`）以及一个 `Maximum Occupancy` 属性（值为 `240`）的对象。

[详细了解对象和链接的权限。](/docs/foundry/object-permissioning/managing-object-security/)
