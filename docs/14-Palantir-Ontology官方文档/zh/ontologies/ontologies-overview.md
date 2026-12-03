<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontologies/ontologies-overview/
  原文标题: Documentation | Ontologies > Overview
  所属栏目: ontologies
  抓取时间: 2026-12-02
-->
# 本体

本体是一种工件，用于存储本体资源或实体，包括以下内容：

* [对象类型](/docs/foundry/object-link-types/object-types-overview/)
* [链接类型](/docs/foundry/object-link-types/link-types-overview/)
* [操作类型](/docs/foundry/action-types/overview/)
* [接口](/docs/foundry/interfaces/interface-overview/)
* [共享属性](/docs/foundry/object-link-types/shared-property-overview/)
* [对象类型组](/docs/foundry/object-link-types/type-groups/)

我们将这些资源称为**本体资源**。本体既可以是私有的并分配给单个[组织](/docs/foundry/security/orgs-and-spaces/)，也可以由多个组织共享。共享本体允许不同组织的用户安全地共享数据和工作流。在本体中对实体进行分组，可确保只有指定组织的用户能够访问这些本体实体。

## 与空间的关系

本体与[空间](/docs/foundry/security/orgs-and-spaces/#spaces)一一对应。创建新空间时，会同时创建一个同名本体，并为其应用与该空间相同的组织[标记](/docs/foundry/security/markings/)。私有空间将映射到私有本体，而共享空间将映射到共享本体。

## 私有本体与共享本体

需要哪种类型的本体，取决于必须使用相同对象类型、链接类型和操作类型的[组织](/docs/foundry/security/orgs-and-spaces/#organizations)数量。组织会严格隔离不同的用户组和资源组，而大多数公司只有一个组织。只有已应用于某个本体的组织成员和访客成员，才可被授予访问该本体所持资源的权限。

| | 私有本体 | 共享本体 |
|---|---|---|
| **适用场景** | 所有需要这些对象的人员都属于同一个组织 | 两个或更多组织中的人员需要使用相同的对象 |
| **已应用的组织** | 一个 | 两个或更多 |
| **可被授予访问权限的人员** | 该组织的成员和访客成员 | 任一已应用组织的成员和访客成员 |
| **与之同时创建** | 私有空间 | 共享空间 |

### 何时使用私有本体

当所有需要这些对象的人员都属于同一个组织时，请选择私有体���。这适用于大多数工作流。

例如，Sky Industries 为其自身的支持团队构建了 Flight Alert Inbox 应用。该应用使用 `Flight`、`Flight Alert`、`Delay` 和 `Aircraft` 对象类型、连接这些类型的链接类型，以及其用户所应用的操作类型。所有这些内容都描述 Sky Industries 的运营情况，且只有 Sky Industries 的员工应当看到这些内容。Sky Industries 在其私有空间中构建该工作流，因此，映射到该空间的本体会将其中每一项资源都限制为仅供 Sky Industries 组织访问。

多个团队会共享这一个本体：使用该应用的运营人员、开发该应用的应用程序开发人员，以及维护其底层数据的管道开发人员。与其他团队协作并不构成创建第二个本体的理由。若要控制哪些团队可以访问哪些资源，请在持有这些资源的项目中向[组](/docs/foundry/security/users-and-groups/#groups)授予[角色](/docs/foundry/security/projects-and-roles/#roles)。

### 何时使用共享本体

当两个或更多组织中的人员必须使用相同的对象时，请选择共享本体。

继续这个示例，Sunrise Airline 希望减少维护问题导致的航班延误，并同意将其维护数据与 Sky Industries 的航班延误数据结合起来。这两家公司需要一套同时涵盖双方的对象类型：来自 Sunrise Airline 数据的维护问题对象，并与基于 Sky Industries 数据构建的 `Aircraft` 和 `Delay` 对象建立链接。两家公司的分析师都必须能够打开这些对象，并应用相同的操作类型。私有本体无法支持这一需求：它仅限单个组织使用，因此另一家公司的用户无法获得其资源的访问权限。

作为替代方案，管理员创建一个共享空间，并同时应用 Sky Industries 和 Sunrise Airline 两个组织标记。与该空间一并创建的共享本体带有两个组织的标记，因此可以向两家公司的分析师授予对联合对象类型、链接类型和操作类型的访问权限。每家公司仍保留自己的私有空间和私有本体，用于存放不希望共享的数据和工作流。

:::callout{theme="warning"}
创建共享本体本身并不会让所有已应用组织都能看到底层数据。如果将数据集从私有项目引用到共享项目中，该数据集仍会保留其来源组织的访问要求。在开发者移除继承的要求之前，另一组织中的用户仍无法查看该数据。有关详细信息，请参阅[移除继承的标记和组织](/docs/foundry/building-pipelines/remove-inherited-markings/)]。
:::

如需逐步了解此场景，包括如何创建组织、各个空间和共享项目，请参阅[工作流：跨组织协作](/docs/foundry/security/cross-organization-collaboration/)]。有关共享本体的更多详细信息，请参阅[共享本体](/docs/foundry/ontologies/shared-ontologies/)]。
