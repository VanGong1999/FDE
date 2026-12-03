<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontologies/
  原文标题: Documentation | Ontologies > Overview
  所属栏目: ontologies
  抓取时间: 2026-12-02
-->
# 本体

本体是一种存储本体资源或实体的构件，包括以下内容：

* [对象类型](/docs/foundry/object-link-types/object-types-overview/)
* [链接类型](/docs/foundry/object-link-types/link-types-overview/)
* [操作类型](/docs/foundry/action-types/overview/)
* [接口](/docs/foundry/interfaces/interface-overview/)
* [共享属性](/docs/foundry/object-link-types/shared-property-overview/)
* [对象类型组](/docs/foundry/object-link-types/type-groups/)

我们将这些资源称为**本体资源**。本体可以是私有的，并分配给单个[组织](/docs/foundry/security/orgs-and-spaces/)，也可以在多个组织之间共享。共享本体允许不同组织的用户安全地共享数据和工作流。在本体中对实体进行分组，可确保只有指定组织的用户能够访问这些本体实体。

## 与空间的关系

本体与[空间](/docs/foundry/security/orgs-and-spaces/#spaces)一一对应。创建新空间时，会同时创建一个同名本体，该本体具有与空间相同的组织[标记](/docs/foundry/security/markings/)。私有空间将映射到私有本体，而共享空间将映射到共享本体。

## 私有本体与共享本体

您需要哪种本体，取决于必须使用相同对象类型、链接类型和操作类型的[组织](/docs/foundry/security/orgs-and-spaces/#organizations)数量。组织会对用户组和资源组实施严格的隔离，在大多数情况下，一家公司只有一个组织。只有应用于某个本体的组织成员和访客成员，才能被授予访问该本体所持资源的权限。

| | 私有本体 | 共享本体 |
|---|---|---|
| **适用场景** | 所有需要这些对象的人员都属于同一个组织 | 两个或更多组织中的人员需要使用相同的对象 |
| **应用的组织** | 一个 | 两个或更多 |
| **可被授予访问权限的人员** | 该组织的成员和访客成员 | 任一已应用组织的成员和访客成员 |
| **同步创建对象** | 私有空间 | 共享空间 |

### 何时使用私有本体

当所有需要这些对象的人员都属于同一个组织时，请选择私有本体。这适用于大多数工作流。

例如，Sky Industries 为其自己的支持团队构建了一款 Flight Alert Inbox 应用。该应用使用 `Flight`、`Flight Alert`、`Delay` 和 `Aircraft` 对象类型、连接这些对象类型的链接类型，以及其用户所应用的操作类型。所有这些内容都描述了 Sky Industries 的运营情况，且只有 Sky Industries 的员工应当能够看到它们。Sky Industries 在其私有空间中构建该工作流，因此，映射到该空间的本体会将所有这些资源限制在 Sky Industries 组织内。

多个团队共享这个单一本体：使用该应用的运营人员、构建该应用的应用程序开发人员，以及维护其底层数据的管道开发人员。与其他团队协并不需要成为创建第二个本体的理由。若要控制哪些团队可以访问哪些资源，请在持有这些资源的项目中向[组](/docs/foundry/security/users-and-groups/#groups)授予[角色](/docs/foundry/security/projects-and-roles/#roles)。

### 何时使用共享本体

当两个或更多组织中的人员必须使用相同的对象时，请选择共享本体。

继续这个示例，Sunrise Airline 希望减少维护问题导致的航班延误，并同意将其维护数据与 Sky Industries 的航班延误数据结合起来。这两家公司需要一套同时涵盖二者数据的对象类型：来自 Sunrise Airline 数据的维护问题，链接到基于 Sky Industries 数据构建的 `Aircraft` 和 `Delay` 对象。两家公司的分析师都必须能够打开这些对象并应用相同的操作类型。私有本体无法支持这一点：私有本体仅限于单个组织使用，因此另一家公司的用户无法被授予访问其资源的权限。

取而代之的是，管理员创建一个共享空间，并同时应用 Sky Industries 和 Sunrise Airline 两个组织。与该空间一并创建的共享本体带有两个组织的标记，因此可以向两家公司的分析师授予对联合对象类型、链接类型和操作类型的访问权限。每家公司仍保留自己的私有空间和私有本体，用于存放不希望共享的数据和工作流。

:::callout{theme="warning"}
创建共享本体本身并不会让所有已应用组织都能查看底层数据。如果从私有项目引用到共享项目中的数据集仍保留其来源组织的访问要求，那么其他组织的用户仍无法查看该数据，直到开发者移除继承的要求。有关详细信息，请参阅[移除继承的标记和组织](/docs/foundry/building-pipelines/remove-inherited-markings/)]。
:::

有关此场景的分步操作演练，包括如何创建组织、空间和共享项目，请参阅[工作流：跨组织协作](/docs/foundry/security/cross-organization-collaboration/)]。有关共享本体的更多详细信息，请参阅[共享本体](/docs/foundry/ontologies/shared-ontologies/)]。
