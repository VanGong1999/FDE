<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ontology/osdk-scenario/
  原文标题: Documentation | Ontology building > Use scenarios with OSDK
  所属栏目: ontology
  抓取时间: 2026-12-02
-->
# OSDK 使用场景

:::callout{theme="warning" title="实验性功能"}
[本体 SDK（OSDK）](/docs/foundry/ontology-sdk/overview/)中的场景支持仍处于实验阶段，可能尚不适用于您的租户（Palantir 实例）；请注意，本页介绍的 API 接口正在积极开发中，可能会发生变化。
:::

[本体 SDK（OSDK）](/docs/foundry/ontology-sdk/overview/)允许您直接在应用程序代码中创建并与[本体场景](/docs/foundry/ontology/overview-ontology-scenario/)交互。限定场景的客户端与常规 OSDK 客户端的使用方式相同：您读取的每个对象、计算的每个聚合以及执行的每个操作，都会自动针对该场景的隔离沙箱进行评估，而不是主本体。

TypeScript 和 Python OSDK 均支持场景。以下各节分别介绍如何用这两种语言执行以下操作：

* 创建新场景或附加到现有场景。
* 在场景上下文中读取和查询对象。
* 在场景中执行操作和编辑。
* 将场景合并到主本体。
* 列出场景内编辑过的实体。

## TypeScript OSDK

场景支持适用于 `@osdk/client` 版本 `2.27.0` 及更高版本；请在 [Developer Console](/docs/foundry/developer-console/create-application/)中生成版本匹配的 SDK。

[自定义小组件](/docs/foundry/custom-widgets/overview/)使用 OSDK，也可以创建场景并与之交互。有关更多信息，请参阅[在组件集中使用本体 SDK（OSDK）](/docs/foundry/custom-widgets/use-osdk/)]。

### 创建场景或附加到场景

使用 `createScenario` 创建新场景，或使用 `withScenario` 通过 RID 附加到现有场景。这两个函数都会返回一个限定场景的客户端。

```typescript
import { createScenario, withScenario } from "@osdk/client/unstable-do-not-use";

// Create a new scenario. This is asynchronous because it calls the platform.
const scenario = await createScenario(client);

// Or attach to an existing scenario by RID. This is synchronous and makes no network call.
const existingScenario = withScenario(client, "ri.actions..scenario.0000-...");

// Retrieve the scenario reference (RID) to persist or share.
const scenarioRid: string = scenario.getScenarioReference();
```

如果基础 `client` 配置了分支，则由 `createScenario` 创建的新场景会以该分支为基础。

您也可以附加到以[持久化场景对象](/docs/foundry/ontology/persisted-scenario/)]形式存储的场景。持久化场景对象的主键是其场景引用，因此请将该对象的 `$primaryKey` 传递给 `withScenario`。

```typescript
// `scenarioObject` is a persisted scenario object you already have, for example from an object set query.
// The scenario object's primary key is the scenario reference (RID).
const scenario = withScenario(client, scenarioObject.$primaryKey);
```

### 在场景内查询对象

场景客户端的调用方式与常规 OSDK 客户端完全相同。所有读取操作都会自动限定在该场景内。

```typescript
import { Restaurant } from "@my-app/sdk";

// Load a page of objects as they appear within the scenario.
const page = await scenario(Restaurant).fetchPage();

// Filters and aggregations are also evaluated against the scenario.
const filtered = await scenario(Restaurant)
  .where({ numberOfReviews: { $gte: 100 } })
  .fetchPage();

const counts = await scenario(Restaurant).aggregate({
  $select: { $count: "unordered" },
});
```

### 在场景内执行操作

通过场景客户端执行操作，将编辑暂存到该场景的沙箱中。在场景合并之前，这些编辑不会影响主本体。

```typescript
import { addReview } from "@my-app/sdk";

const result = await scenario(addReview).applyAction({
  restaurantId: "restaurantId",
  reviewRating: 5,
  reviewSummary: "It was great!",
});
```

:::callout{theme="warning"}
在场景中应用操作时不支持批处理操作。场景也不能嵌套在其他场景中，或与事务结合使用。
:::

### 合并场景

要合并场景，请应用配置了 **Apply Scenario** 规则的操作类型。将此规则添加到操作后，会自动公开一个类型为 `scenarioReference` 的场景参数。将场景客户端直接作为该参数的值传入；OSDK 会自动将其解析为场景引用。

```typescript
import { applyScenario } from "@my-app/sdk";

// `applyScenario` is an action configured with an Apply Scenario rule, which
// exposes a scenario parameter named `scenario`.
await client(applyScenario).applyAction({ scenario });
```

操作名称和参数名称取决于你的本体。有关如何为操作类型配置 **Apply Scenario** 规则的说明，请参阅[合并场景](/docs/foundry/ontology/merge-scenario/)](#merge-scenarios)。

### 列出场景中已编辑的实体

场景客户端提供了一些方法，用于发现场景中已编辑的对象和链接。这些结果返回稀疏标识符：只有 `$apiName` 和 `$primaryKey` 字段会被填充。要加载完整的属性值，请通过场景客户端传回主键。

#### 已编辑的对象

使用 `getEditedEntityTypes` 发现发生更改的对象类型和链接类型，然后使用 `getEditedEntities` 分页浏览指定类型的已编辑对象，或使用 `editedEntitiesAsyncIter` 以流式方式获取这些对象。

```typescript
import { Restaurant } from "@my-app/sdk";

// Discover which object types and link types were edited in the scenario.
const { objectTypes, linkTypes } = await scenario.getEditedEntityTypes();

// Page through edited objects of a given object type.
const editedPage = await scenario.getEditedEntities(Restaurant, { pageSize: 500 });
for (const obj of editedPage.data) {
  console.log(obj.$apiName, obj.$primaryKey);
}

// Or stream all edited objects of a given object type. The iterator auto-paginates and dedupes by primary key.
for await (
  const obj of scenario.editedEntitiesAsyncIter(Restaurant, { pageSize: 500 })
) {
  console.log(obj.$primaryKey);
}
```

要加载已编辑对象的完整属性值，请通过场景客户端重新获取这些对象。

```typescript
const keys = editedPage.data.map((obj) => obj.$primaryKey);
const full = await scenario(Restaurant)
  .where({ $primaryKey: { $in: keys } })
  .fetchPage();
```

#### 已编辑的链接

使用 `getEditedLinkTypes`、`getEditedLinks` 和 `editedLinksAsyncIter` 检查已编辑的链接。每个已编辑的链接都会返回一个由 `source`、`target` 和 `linkType` 组成的有向三元组。系统仅返回多对多链接；已编辑的一对多链接会通过拥有外键的对象类型上的 `getEditedEntities` 呈现。

```typescript
import { Restaurant } from "@my-app/sdk";

// Discover which many-to-many link types for a given object type were edited.
const editedLinkTypes = await scenario.getEditedLinkTypes(Restaurant);

// Page through edited links for a given link type.
const linksPage = await scenario.getEditedLinks(Restaurant, "sisterRestaurants", {
  pageSize: 200,
});
for (const { source, target, linkType } of linksPage.data) {
  console.log(source.$primaryKey, "->", target.$primaryKey, `(${linkType})`);
}

// Or stream all edited links of a given link type.
for await (
  const { source, target } of scenario.editedLinksAsyncIter(
    Restaurant,
    "sisterRestaurants",
  )
) {
  console.log(source.$primaryKey, "->", target.$primaryKey);
}
```

## Python OSDK

Python OSDK 的 `2.209.0` 及更高版本支持场景。列出已编辑的对象和链接需要 `2.221.0` 或更高版本。场景支持是一项 beta 功能：你必须在 `AllowBetaFeatures` 上下文中运行场景代码。

### 创建或连接到场景

使用 `ScenarioClient.create` 创建新的场景，或使用 `ScenarioClient` 构造函数通过 RID 连接到现有场景。两者都会返回一个场景作用域客户端。

```python
from foundry_sdk_runtime import AllowBetaFeatures
from osdk import FoundryClient, ScenarioClient, UserTokenAuth

with AllowBetaFeatures():
    # Create a new scenario. This calls the platform to mint the scenario.
    scenario_client = ScenarioClient.create(client)

    # Or attach to an existing scenario by RID.
    scenario_client = ScenarioClient(
        client, scenario_rid="ri.actions..scenario.0000-..."
    )

    # Retrieve the scenario reference (RID) to persist or share.
    scenario_rid = scenario_client.scenario_rid
```

由 `ScenarioClient.create` 创建的新场景会继承基础 `client` 的本体和分支。传递给 `ScenarioClient` 的基础客户端本身不能是场景客户端。

你也可以连接到以[持久化的场景对象](/docs/foundry/ontology/persisted-scenario/)形式存储的场景。持久化场景对象的主键是其场景引用，因此请将该对象的主键传递给 `ScenarioClient` 构造函数。

```python
with AllowBetaFeatures():
    # `scenario_object` is a persisted scenario object you already have, for example from a query.
    # The scenario object's primary key is the scenario reference (RID).
    scenario_client = ScenarioClient(
        client, scenario_rid=scenario_object.get_primary_key()
    )
```

### 在场景中查询对象

通过 `scenario_client.ontology.objects` 读取和查询对象。所有读取操作都会自动限定在场景范围内。

```python
with AllowBetaFeatures():
    # Load a single object as it appears within the scenario.
    restaurant = scenario_client.ontology.objects.ExampleRestaurant.get("primaryKey")

    # Load a page of objects from within the scenario.
    page = scenario_client.ontology.objects.ExampleRestaurant.page(page_size=30)
```

### 在场景中应用操作

通过场景客户端应用操作，将编辑暂存到场景的沙箱中。在场景合并之前，这些编辑不会影响主本体。

```python
from foundry_sdk_runtime.types import ActionConfig, ActionMode

with AllowBetaFeatures():
    scenario_client.ontology.actions.add_review(
        action_config=ActionConfig(mode=ActionMode.VALIDATE_AND_EXECUTE),
        restaurant_id="restaurantId",
        review_rating=5,
        review_summary="It was great!",
    )
```

### 合并场景

要合并场景，请应用配置了 **Apply Scenario** 规则的任意操作类型。将此规则添加到操作后，系统会自动公开一个类型为 `scenarioReference` 的场景参数。将场景客户端（或其 `scenario_rid` 字符串）作为该参数的值传入。

```python
from foundry_sdk_runtime.types import ActionConfig, ActionMode

with AllowBetaFeatures():
    # `apply_scenario` is an action configured with an Apply Scenario rule, which
    # exposes a scenario parameter named `scenario`. The action and parameter names
    # are specific to your Ontology.
    client.ontology.actions.apply_scenario(
        action_config=ActionConfig(mode=ActionMode.VALIDATE_AND_EXECUTE),
        scenario=scenario_client,  # or scenario=scenario_client.scenario_rid
    )
```

有关在操作类型上配置 **Apply Scenario** 规则的指导，请参阅[合并场景](/docs/foundry/ontology/merge-scenario/)。

### 列出场景中已编辑的实体

场景客户端提供了一些方法，用于发现场景中哪些对象和链接发生了编辑。这些结果返回稀疏标识符：仅填充 `object_api_name` 和 `primary_key` 字段。要加载完整的属性值，请将主键传回场景客户端。

#### 已编辑的对象

使用 `get_edited_entity_types` 发现发生更改的对象类型和链接类型，然后使用 `get_edited_objects` 分页浏览指定类型的已编辑对象，或使用 `iterate_edited_objects` 以流式方式获取这些对象。

```python
from osdk.ontology.objects import ExampleRestaurant

with AllowBetaFeatures():
    # Discover which object types and link types were edited in the scenario.
    edited_types = scenario_client.get_edited_entity_types()
    print(edited_types.object_types)
    print(edited_types.link_types)

    # Load a page of edited objects of a given object type.
    edited_page = scenario_client.get_edited_objects(
        ExampleRestaurant, page_size=500
    )
    for obj in edited_page.data:
        print(obj.object_api_name, obj.primary_key)

    # Or stream all edited objects of a given object type. The iterator
    # automatically paginates and deduplicates by primary key.
    for obj in scenario_client.iterate_edited_objects(
        ExampleRestaurant, page_size=500
    ):
        print(obj.primary_key)

    # Or asynchronously stream all edited objects of a given object type.
    async for obj in scenario_client.async_iterate_edited_objects(
        ExampleRestaurant, page_size=500
    ):
        print(obj.primary_key)
```

要加载已编辑对象的完整属性值，请通过场景客户端重新获取这些对象。已删除的对象可能会返回 `None`。

```python
with AllowBetaFeatures():
    full = [
        scenario_client.ontology.objects.ExampleRestaurant.get(obj.primary_key)
        for obj in edited_page.data
    ]
```

#### 已编辑的链接

使用 `get_edited_link_types`、`get_edited_links` 和 `iterate_edited_links` 查看已编辑的链接。每个已编辑链接都会作为一个由 `source`、`target` 和 `link_type` 组成的有向三元组返回。仅返回多对多链接；已编辑的一对多链接可通过拥有外键的对象类型上的 `get_edited_objects` 查看。

```python
from osdk.ontology.objects import ExampleRestaurant

with AllowBetaFeatures():
    # Discover which many-to-many link types for a given object type were edited.
    edited_link_types = scenario_client.get_edited_link_types(ExampleRestaurant)

    # Load a page of edited links for a given link type.
    links_page = scenario_client.get_edited_links(
        ExampleRestaurant, "sisterRestaurants", page_size=200
    )
    for link in links_page.data:
        print(
            link.source.primary_key,
            "->",
            link.target.primary_key,
            f"({link.link_type})",
        )

    # Or stream all edited links of a given link type.
    for link in scenario_client.iterate_edited_links(
        ExampleRestaurant, "sisterRestaurants"
    ):
        print(link.source.primary_key, "->", link.target.primary_key)

    # Or asynchronously stream all edited links of a given link type.
    async for link in scenario_client.async_iterate_edited_links(
        ExampleRestaurant, "sisterRestaurants"
    ):
        print(link.source.primary_key, "->", link.target.primary_key)
```
