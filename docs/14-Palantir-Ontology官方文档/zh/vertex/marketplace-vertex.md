<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/marketplace-vertex/
  原文标题: Documentation | Vertex > Add Vertex graph templates to a Marketplace product
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 将 Vertex 图模板添加到 Marketplace 产品

使用 [Foundry DevOps](/docs/foundry/devops/overview/)，将 [Vertex 图模板](/docs/foundry/vertex/graphs-template/) 包含在 [Marketplace 产品](/docs/foundry/devops/core-concepts/#product) 中，供其他用户安装和复用。[了解如何创建您的第一个产品。](/docs/foundry/foundry-devops/create-products/)

## 支持的功能

支持所有 Vertex 图模板功能，包括已保存的 Search Around。存在以下限制：

* 保存在 [Saved Search Around V1](/docs/foundry/vertex/saved-search-around-v1/) 中的 Search Around 无法打包。请在 V2 中打开该 Search Around，检查迁移后的步骤、参数和过滤器，并在打包前将其保存到 V2 中。有关更多信息，请参阅[早期版本中保存的 Search Around](/docs/foundry/vertex/saved-search-around-v2/#search-arounds-saved-in-an-earlier-version)。
* 使用[交集对象](/docs/foundry/vertex/saved-search-around-v2/#restrict-results-to-specific-objects) 的 Search Around 无法打包。请从受影响的步骤中移除交集，或使用能够表达预期限制条件的过滤器替换该交集。

:::callout{theme="neutral"}
[Saved Search Around V2](/docs/foundry/vertex/saved-search-around-v2/) 必须已在您的租户（Palantir 实例）中提供，才能迁移 V1 Search Around。如果 V2 不可用，请联系您的 Palantir 管理员。保存前，请查看所有迁移警告，尤其是有关无法加载的过滤器的警告。
:::

## 将 Vertex 图模板添加到产品

要将 Vertex 图模板添加到产品，请先[创建产品](/docs/foundry/foundry-devops/create-products/)]，然后[添加输出](/docs/foundry/foundry-devops/create-products/#add-outputs)]。选择 **Add files** 选项，从 [Compass](/docs/foundry/compass/overview/)] 文件系统中导航至该图模板，并将其添加到您的产品中。
