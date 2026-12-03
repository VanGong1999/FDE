# Interfaces

An **interface** is an Ontology type that describes the shape of an object type and its capabilities. Interfaces allow for consistent modeling of and interaction with object types that share a common shape. For example, a `Facility` interface may include `Facility Name` and `Location` properties. `Facility` could be implemented by object types such as `Airport`, `Manufacturing Plant`, or `Maintenance Hangar`, which could each contain additional type-specific properties.


By using the `Facility` interface, workflows can interact with `Airport`, `Manufacturing Plant`, and `Maintenance Hangar` object types, either in aggregate or independently, without needing to know specific details about those object types. Additionally, if new object types that implement the `Facility` interface are introduced, the workflow will be immediately compatible with the new object types without additional refactors.

Review the [current levels of support](/docs/foundry/interfaces/interface-overview/#current-levels-of-support) to learn more about where you can use interfaces in the platform.

## Interface features

An interface is composed of interface properties, [link type constraints](/docs/foundry/interfaces/interface-link-types-overview/), [action type constraints](/docs/foundry/interfaces/interface-action-type-constraints/), and [metadata](/docs/foundry/interfaces/interface-metadata/) about the interface. Interface properties can be defined locally on the interface (recommended) or using [shared properties](/docs/foundry/object-link-types/shared-property-overview/). An interface can be implemented by multiple object types.

Much like interfaces in programming languages, you can [extend an interface](/docs/foundry/interfaces/extend-interface/) to create a child interface that inherits the properties of the original interface, then add new, more specific properties to the child interface. Object types can then [implement the interface](/docs/foundry/interfaces/implement-interface/) to indicate that they conform to the interface definition. Object types can implement multiple interfaces, for use in different workflows. Interfaces can also extend multiple other interfaces, including interfaces that themselves extend other interfaces, resulting in properties that are inherited through layers of interfaces.

## Differences between interfaces and object types

There are both functional and stylistic differences between interfaces and object types within the Ontology.

Object types are concrete; they have schemas defined by shared or local properties, are backed by datasets containing property values, and can be instantiated as objects.

By contrast, interfaces are abstract; they have schemas defined by interface properties, are not backed by datasets, and cannot be instantiated directly but must be instantiated as a specific object type.

Stylistically, interfaces are visually distinguished from object types in the platform by having dashed lines around their icons.


## Interface searchability

Every interface is configured as either searchable or non-searchable. Searchability determines whether you can query all objects of an interface at once and how many object types can implement the interface. New interfaces are searchable by default.

| | Searchable | Non-searchable |
|---|---|---|
| Search, filter, and sort across all objects of the interface in a single object set | Supported | Not supported |
| Use an object set of an implementing object type cast as the interface | Supported | Supported |
| Maximum implementing object types | 90 | 5,000 |

**Searchable interfaces** let you start an object set from the interface itself, such as an [interface-based object set in Workshop](/docs/foundry/workshop/ontology-interfaces/#create-an-interface-based-object-set). The resulting object set searches across every object type that implements the interface. Because each query spans every implementing object type, searchable interfaces are limited to 90 implementing object types.

**Non-searchable interfaces** can be implemented by up to 5,000 object types, but you cannot query all objects of the interface at once. Instead, start from an object set of one or more specific implementing object types. Then [cast it as the interface](/docs/foundry/workshop/ontology-interfaces/#cast-as-an-interface-or-object-type) to work with the object set through the interface's properties and links. Use a non-searchable interface when you want a consistent shape across many object types but do not need to search them all together.

The implementation limit counts every object type that implements the interface, either directly or by implementing an interface that extends it.

You can view and change whether an interface is searchable with the **Searchable** toggle in the interface's metadata panel in [Ontology Manager](/docs/foundry/ontology-manager/overview/). To find interfaces by searchability, use the **Supports object set search** filter on the interfaces page.

:::callout{theme="warning" title="Changing an interface to non-searchable"}
Workflows that query all objects of an interface at once depend on the interface being searchable. Examples include interface-based object sets in Workshop and Ontology SDK applications. Before you make an interface non-searchable, update these workflows to start from specific implementing object types instead.
:::

## Interface permissions

Interfaces are permissioned through [Ontology roles](/docs/foundry/object-permissioning/ontology-permissions-legacy/#ontology-roles).

## Current levels of support

As support for interface Ontology types expands, availability will vary across the Palantir platform.

Interfaces are currently supported in the following applications and services:

* **[Ontology Manager](/docs/foundry/ontology-manager/overview/):** Define, edit, and implement interfaces.
* **[Marketplace](/docs/foundry/marketplace/overview/):** Package and install interfaces.
* **[Functions](/docs/foundry/functions/overview/):** TypeScript v2 functions.

Interfaces are partially supported in the following applications and services:

* **[Actions](/docs/foundry/action-types/overview/):** Define actions to create, modify, delete, or link objects implementing an interface. Interface action type constraints are in beta and can be used to define expected action capabilities across object types implementing an interface.
* **[Object Set Service](/docs/foundry/object-backend/overview/#object-set-service-oss):** Search and sort objects by interfaces. Support for aggregating by interfaces is in development. Support for interface link types is in development.
* **[Ontology SDK](/docs/foundry/ontology-sdk/overview/):** Use interfaces as an API layer for interacting with implementing object types. Support varies by language; TypeScript is currently supported and support for Java and Python is in development.
* **[Workshop](/docs/foundry/workshop/ontology-interfaces/):** Create interface-based object sets and use interface properties in supported widgets. Widget support varies, so some widgets treat interface-based object sets as object type-based object sets.

Interfaces are under active development, but not yet supported in the following:

* **[Functions](/docs/foundry/functions/overview/):** TypeScript v1 and Python functions

## Get started with interfaces

To add interfaces to your Ontology, you can [create](/docs/foundry/interfaces/create-interface/) new interfaces or [extend](/docs/foundry/interfaces/extend-interface/) existing ones. Once you have an interface, you can then [implement](/docs/foundry/interfaces/implement-interface/) that interface with an object type of the appropriate shape or [edit](/docs/foundry/interfaces/edit-interface-definition/) it to better fit your Organization as your Ontology evolves.
