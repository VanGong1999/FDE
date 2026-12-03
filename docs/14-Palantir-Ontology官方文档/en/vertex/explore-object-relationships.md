# Explore object relationships

Vertex allows you to visualize and quantify cause and effect across the digital twin of your real-world organization. Using Vertex, you can access and explore existing graphs that have been published by your organization or build new graphs.

## Start a new exploration

Vertex can be launched from the Foundry workspace sidebar's **Apps** section, under the **Operational Applications** header. To launch a new exploration, select **Vertex** from the list of applications and select the **+ New Graph** icon.

When starting a new exploration, a blank workspace opens where you can choose to **+ add objects** to get started. From the object search pop-up, select the objects you want to explore to begin creating your graph.


### Object selection panel

When you select an object on the graph, the selection panel automatically opens to display the object's properties.


Select the **(+)** symbol at the bottom right of the selection panel to add [derived property functions](/docs/foundry/vertex/derive-property-functions/). In this case, a simple function calculates the total number of alerts on routes related to the airport. Derived properties are shown at the top of the selection panel.


## Explore related objects

Vertex allows you to traverse operational relationships to build out your graph visualization. From an individual node or group of nodes, you can right-click to see your selection, layout, and exploration options.

### Search Around

Select from the list of related objects to add them to the graph. The total number of objects of each type is shown within the dropdown list. With many objects, consider selecting **Open** next to the number of objects to include additional filters. This opens the **Search Around** panel, where you can add filters and search across multiple steps.

The **Search Around** menu also includes the following default options for common use cases:

* **All linked objects:** Adds every linked object to the graph immediately. This option is also available from the **Add all linked objects** quick-edit button and the `Cmd+Shift+S` (macOS) or `Ctrl+Shift+S` (Windows) keyboard shortcut.
* **Shortest path:** Finds the shortest path from the first selected object to the second, and stops at the first result. This option is only available when exactly two objects are selected.
* **Links to objects on graph:** Discovers links between the selected objects and other objects already on the graph. This option is also available from the `Cmd+Option+S` (macOS) or `Ctrl+Alt+S` (Windows) keyboard shortcut.


:::callout{theme="neutral"}
For [object-backed link types](/docs/foundry/object-link-types/create-link-type/#object-backed-links), the **Search Around** menu lists the object type on the far side of the link. The menu hides links between the starting object and the backing object. For example, if a `Flight Manifest` object type backs a link between `Aircraft` and `Flight`, searching around from an `Aircraft` lists `Flight` but not `Flight Manifest`. After you run the Search Around, the backing object appears as the edge between the two objects; select the edge to view its properties. Searching around directly from a backing object shows links to both sides of the object-backed link.
:::

### Types of Search Around

Vertex supports three types of Search Around:

* **Ontology Search Arounds:** Also called relations, these traverse the [link types](/docs/foundry/object-link-types/link-types-overview/) defined in your Ontology. Relations defined in your Ontology automatically appear in Vertex Search Around menus.
* **Search Around functions:** Run a [function](/docs/foundry/vertex/generate-graph-functions/) that starts from one or more objects and returns a graph of results. Functions are useful for traversals that may not have a direct ontological relationship.
* **Saved Search Arounds:** Build a Search Around step by step in the **Search Around** panel, then save it as a resource to reuse across graphs and templates. Depending on your enrollment, refer to [Saved Search Around V1](/docs/foundry/vertex/saved-search-around-v1/) or [Saved Search Around V2](/docs/foundry/vertex/saved-search-around-v2/).

## Navigate the current graph selection

To explore objects already loaded on the graph, use the selection operations:

* Press `L` to select linked objects.
* Press `Shift+L` to expand the current selection to linked objects.
* Use the selection menu to select linked objects by type or follow a particular link.

These operations change the selection. Use a Search Around when you want to retrieve additional objects from the Ontology.

Press `?` to view keyboard shortcuts. Where the operation palette is enabled, use `Cmd+K` (macOS) or `Ctrl+K` (Windows) to find operations.

## Histogram filters

Once you have built your object graph, you can explore and filter the graph using the histogram filters. The histogram displays the properties for selected objects and provides the total values for each. Selections made in the histogram are reflected in the graph, giving you additional granularity in exploration.
