# Add Vertex graph template to a Marketplace product

Use [Foundry DevOps](/docs/foundry/devops/overview/) to include your [Vertex graph templates](/docs/foundry/vertex/graphs-template/) in [Marketplace products](/docs/foundry/devops/core-concepts/#product) for other users to install and reuse. [Learn how to create your first product.](/docs/foundry/foundry-devops/create-products/)

## Supported features

All Vertex graph template features are supported, including saved Search Arounds. The following limitations apply:

* Search Arounds saved in [Saved Search Around V1](/docs/foundry/vertex/saved-search-around-v1/) cannot be packaged. Open the Search Around in V2, review the migrated steps, parameters, and filters, and save it in V2 before packaging. For more information, refer to [Search Arounds saved in an earlier version](/docs/foundry/vertex/saved-search-around-v2/#search-arounds-saved-in-an-earlier-version).
* Search Arounds that use [intersection objects](/docs/foundry/vertex/saved-search-around-v2/#restrict-results-to-specific-objects) cannot be packaged. Remove the intersection from the affected step, or replace it with a filter that expresses the intended restriction.

:::callout{theme="neutral"}
[Saved Search Around V2](/docs/foundry/vertex/saved-search-around-v2/) must be available on your enrollment to migrate a V1 Search Around. Contact your Palantir administrator if V2 is not available. Review any migration warnings before saving, particularly warnings about filters that could not be loaded.
:::

## Adding Vertex graph templates to products

To add a Vertex graph template to a product, first [create a product](/docs/foundry/foundry-devops/create-products/), then [add outputs](/docs/foundry/foundry-devops/create-products/#add-outputs). Choose the **Add files** option to navigate to the graph template from within the [Compass](/docs/foundry/compass/overview/) filesystem and add it to your product.
