# API: Object sets

This page covers TypeScript v1 (TSv1). TypeScript v2 (TSv2) and Python query the Ontology through the Ontology SDK: see the [TypeScript](/docs/foundry/ontology-sdk/typescript-osdk/) and [Python](/docs/foundry/ontology-sdk/python-osdk/) OSDK references. The [migration guide](/docs/foundry/functions/typescript-v2-migration/) maps each TSv1 operator to its TSv2 form.

An **object set** represents an unordered collection of objects of a single type. You can use the functions APIs to filter object sets, perform Search Arounds to other object types based on defined link types, and compute aggregated values or retrieve the concrete objects. In addition to passing individual objects as inputs into a function, you can search for object sets at any time using the object search APIs.

In TypeScript v1, filtering, ordering, and aggregations only work on properties that have the `Searchable` [render hint](/docs/foundry/object-link-types/metadata-render-hints/) enabled, as these properties have been indexed for search. You can enable this render hint in Ontology Manager.

As function inputs, object sets are more efficient than object arrays because they defer loading until needed. Review [Optimize performance](/docs/foundry/functions/optimize-performance/) for best practices on using object sets efficiently.

## Object search

The `Objects.search()` interface allows you to initiate a search for any of the object types imported into your project. In this example, the function uses the given `airportCode` to find all flights that departed from that airport. Then, it finds all the distinct destinations of those flights and returns them.

For TSv2, see [Filtering](/docs/foundry/ontology-sdk/typescript-osdk/#filtering).

```typescript tab="TypeScript v1"
import { Function } from "@foundry/functions-api";
import { Objects } from "@foundry/ontology-api";

export class FlightFunctions {
    @Function()
    public currentFlightDestinations(airportCode: string): Set<string> {
        const flightsFromAirport = Objects.search()
            .flights()
            .filter(flight => flight.departureAirportCode.exactMatch(airportCode))
            .all();

        const destinations = flightsFromAirport.map(flight => flight.arrivalAirportCode!);

        return new Set(destinations);
    }
}
```

Object sets can also be created from a list of objects, list of object resource identifiers, or an object set resource identifier by passing them as an argument to the searched object type. For example: `Objects.search().flights([flight])`.

Once you have an object set of a given type, you can perform various operations on the set as documented below.

## Filtering

In TypeScript v1, the `.filter()` method on an object set allows you to filter the object set based on the searchable properties of the objects. The filter method takes a filter definition, which is based on the type of the property you are filtering on. For the TypeScript v2 equivalents, see the [filter operator mapping](/docs/foundry/functions/typescript-v2-migration/#filter-operator-mapping) table in the migration guide. The TypeScript v1 filter methods are as follows:

* All property types support the `.exactMatch()` filter, which filters to objects with an exact match on that property value. This is useful to filter for exact matches on strings (as in the example above), or to filter on the primary key of an object (for example,`.filter(object => object.primaryKey.exactMatch(PrimaryKey))`).
  * To check whether a property is `null` or `undefined`, use the `hasProperty()` method.
  * To pass multiple values, use the spread operator `.exactMatch(...listVariable)`. If an empty array is passed in, the filter will be ignored.
* String properties support several keyword filters. See the documentation on each method in Code Assist for full details.
  * `.phrase()` splits the search query into tokens, which are usually individual words. It filters values that contain every token in order with no other tokens between them. Underscores and periods do not split property values into separate tokens. For example, a search for `banana` does not return `banana_pudding` or `banana.pudding`.
  * `.phrasePrefix()` is almost identical to `phrase()`, but the last token will also match tokens starting with that token. For example, a `.phrasePrefix()` search for `fresh banana` would match the property value `fresh banana_pudding`, but not the property value `banana_pudding fresh`. A `.phrasePrefix()` search for `pudding` would not match the property value `banana_pudding`.
  * `.prefixOnLastToken()` splits the search query into tokens and then filters values based on whether they contain all of the given tokens, where the last token will also match tokens starting with that token. For example, `big app` would match `big apples` as well as `apples from the big tree`, though it would not match `apples from the biggest tree`.
  * `.matchAnyToken()`, `.fuzzyMatchAnyToken()` split the search query into tokens and then filter values based on whether they contain any of the given tokens. The `fuzzy` version allows approximate values to match.
  * `.matchAllTokens()`, `.fuzzyMatchAllTokens()` split the search query into tokens and then filter values based on whether they contain all of the given tokens. The `fuzzy` version allows approximate values to match.
    * Fuzzy filters can take an optional `Fuzziness` parameter imported from `@foundry/functions-api`.
    * Explanations of the available `Fuzziness` options can be found in the [ElasticSearch documentation ↗](https://www.elastic.co/guide/en/elasticsearch/reference/current/common-options.html#fuzziness). More information can also be found below.
* Numbers, dates, and timestamp properties support `.range()` filters.
  * Range filters have a set of `.lt()`, `.lte()`, `.gt()` and `gte()` methods for performing less than / less than or equal to / greater than / greater than or equal to (respectively) comparisons.
* Boolean properties support `.isTrue()` and `.isFalse()` filters.
* Geopoint properties support `.withinDistanceOf()`, `.withinPolygon()`, and `.withinBoundingBox()` filters.
* GeoShape properties support `.withinBoundingBox()`, `.intersectsBoundingBox()`, `.doesNotIntersectBoundingBox()`, `.withinPolygon()`, `.intersectsPolygon()`, and `doesNotIntersectPolygon()` filters.
* Link filters can be used to filter objects that do or do not have any linked objects of a specific type using the `.isPresent()` method.
* Array properties support the `.contains()` filter, which filters to objects whose array property values contain *any* of the given values.

### Combining filters

In TypeScript v1, you can compose filters together using the `Filters` API exported from `@foundry/functions-api`. The available methods are:

* `and()` filters the object set to objects that pass all the given filters
* `or()` filters the object set to objects that pass any of the given filters
* `not()` negates the given filter

For TSv2, see the [`Not`](/docs/foundry/ontology-sdk/typescript-osdk/#not-filter), [`And`](/docs/foundry/ontology-sdk/typescript-osdk/#and-filter), and [`Or`](/docs/foundry/ontology-sdk/typescript-osdk/#or-filter) filters.

In the example below, we can filter an object set of flights by flight destination using `and()`:

```typescript tab="TypeScript v1"
import { Filters } from "@foundry/functions-api";

Objects.search()
    .flights()
    .filter(flight => Filters.or(
        Filters.and(flight.destination.exactMatch("SFO"), flight.passengerCount.gt(100)),
        Filters.and(flight.destination.exactMatch("LAX"), flight.passengerCount.gt(300)),
    ))
```

The above code would filter to flights that either arrived at SFO with more than 100 passengers or arrived at LAX with more than 300 passengers.

:::callout{theme="warning" title="Combine filters with Filters methods, not logical operators"}
In TypeScript v1, the `.filter()` method on an object set does not use the operators `&&` or `||`. To apply multiple filters, you must use one of the methods on `Filters` listed above (or call `.filter()` multiple times to achieve an `and` condition).
:::

### Filtering on string properties with fuzzy search

Specifying the optional `fuzziness` parameter can provide more fine-tuned control over Fuzzy matching behavior. If you do not specify fuzziness, then an automatic edit distance is allowed based on the length of the token you are searching for. You will need to import `Fuzziness` from `@foundry/functions-api` to specify edit distance.

`Fuzziness` is a TypeScript v1 concept with no TypeScript v2 counterpart; for details, see [Capabilities with no TypeScript v2 equivalent](/docs/foundry/functions/typescript-v2-migration/#capabilities-with-no-typescript-v2-equivalent) in the migration guide.

#### Fuzzy match any token

```typescript tab="TypeScript v1"
Objects.search().employee().filter(employee => employee.firstName.fuzzyMatchAnyToken("Michael", { fuzziness: Fuzziness.LEVENSHTEIN_TWO })).all();
```

The code above returns any employees with a first name within two edits of the provided search term (with Levenshtein distance of two). In this example, that would include `Michael`, `Micheal`, `Mikhael`, `Michel`, `Mikhail`, `Mihail` (but not `Miguel` for example). If you have more certainty in the accuracy of your search term, you can search with a smaller edit distance (with different Levenshtein distances), refining your search results a little more.

#### Fuzzy match all tokens

```typescript tab="TypeScript v1"
Objects.search().employee().filter(employee => employee.fullName.fuzzyMatchAllTokens("Michael Smith", { fuzziness: Fuzziness.LEVENSHTEIN_ONE })).all();
```

You can also use fuzzy filters on a multiple token phrase. The code above would match on employees whose full name contains **both** `Michael` and `Smith` with up to one edit in each token - for example, `Mikhael Smitt` (that is, each with a Levenshtein distance of one each). The ordering of tokens is not taken into account with a `fuzzyMatchAllTokens` or `fuzzyMatchesAllTokens` filter.

#### Fuzzy match on string array properties

All filters on array-based properties can use the methods available to their underlying type. For example, string array properties can be filtered based on any methods available to string properties, though the naming of the methods may differ slightly. Filtering on array properties requires a single match among the array elements in order for that object to be returned.

## Search Around

:::callout{theme="warning" title="Search around limits in TypeScript v1"}
The following limits are documented for the TypeScript v1 Objects API. Object sets loaded into memory with `.all()` or `.allAsync()` are allowed to have a **maximum of 3 search arounds**. If more than 3 search arounds are used, an error is thrown. When performing a search around from object set A to object set B in Object Storage v2, the resulting object set B cannot have more than 10 million object instances, or an error will be thrown. For Object Storage v1, the limit is 100,000 object instances.
:::

Based on the object type of your object set, *Search Around* methods are generated to enable traversing [links](/docs/foundry/object-link-types/link-types-overview/) based on the object type of your object set. In the below example, we filter to an object set of Flights based on the departure code, then Search Around to the passengers on those flights. This results in an object set of Passengers, which can be further filtered or searched around on.

TypeScript v1 generates one Search Around method for each link type, named after the link. TSv2 replaces them with a single `pivotTo()` method; see [Links](/docs/foundry/ontology-sdk/typescript-osdk/#links).

```typescript tab="TypeScript v1"
const passengersDepartingFromAirport = Objects.search()
    .flights()
    .filter(flight => flight.departureAirportCode.exactMatch(airportCode))
    .searchAroundPassengers();
```

Search Around methods will only be generated for link types that are imported into your project. Refer to [the tutorial](/docs/foundry/functions/foo-getting-started/#import-ontology-types) for details on how to import link types.

In TypeScript v1, for performance reasons, the number of Search Around operations you can conduct in a single search is currently limited to 3. If you attempt to run a search with more than three levels of Search Around depth, the search will fail at runtime.

## K-nearest neighbors (KNN)

:::callout{theme="warning" title="KNN limits"}
KNN is only supported on object types indexed into [OSv2](/docs/foundry/object-backend/overview/). In TypeScript v1, the k value is limited to the range 0 < K <= 100. Also, the search vector must be the same size as the one used for indexing and has a 2048 dimension limit. An error will be thrown if any of these limits are exceeded.
:::

Object types with embedding properties will be available for KNN searches. These searches will return the k value objects that have an embedding property nearest to the provided embedding parameter. The following example returns the most similar movies to a provided movie script. Embeddings can be generated in transformation tools such as [Pipeline Builder](/docs/foundry/pipeline-builder/pipeline-builder-aip/#text-to-embeddings); or at function query time [using a Palantir-provided embedding model](language-models.md#embeddings) or [your own model in a function](/docs/foundry/functions/functions-on-models/).

Make sure that your functions repository's `functions.json` configuration file has the `enableVectorProperties` entry set to `true`.

Both versions call `nearestNeighbors()`, but the signature differs: TypeScript v1 passes a callback that names the vector property and the search vector, while TSv2 takes the query, the neighbor count, and the property as positional arguments, and accepts up to 500 neighbors rather than 100. See [Nearest neighbors](/docs/foundry/ontology-sdk/typescript-osdk/#nearest-neighbors).

```typescript tab="TypeScript v1"
import { Objects } from "@foundry/ontology-api";

const kValue: number = 2;
// Vector can be generated from FML Live or come from an existing object
const vector: Double[] = [0.7, 0.1, 0.3];
const movies: Movies[] = Objects.search()
        .movies()
        .nearestNeighbors(obj => obj.vectorProperty.near(vector, { kValue }))
        .orderByRelevance()
        .take(kValue);
```

The example above also orders by relevance before taking the first `kValue` results.

For an example of a full semantic search workflow, review the [semantic search workflow guide](/docs/foundry/ontology/using-palantir-provided-models-to-create-a-semantic-search-workflow/).

## Set operations

In TypeScript v1, object sets of the same object type can be combined in various ways using set operations:

* `.union()` creates a new object set composed of objects present in any of the given object sets.
* `.intersect()` creates a new object set composed of objects present in all of the given object sets.
* `.subtract()` removes any objects present in the given object sets.

TSv2 exposes the same three methods under the same names; see [Set operations](/docs/foundry/ontology-sdk/typescript-osdk/#set-operations).

## Retrieving all objects

In TypeScript v1, the `.all()` and `.allAsync()` methods retrieve all objects in the object set, but your function will fail to execute if you attempt to load too many objects at once. In TypeScript v1, the maximum number of objects you can load is 100,000. However, loading more than 10,000 objects may also cause your function execution to time out. [Learn more about time and space limits in functions.](/docs/foundry/functions/manage-functions/#enforced-limits)

You can use the `.allAsync()` method to retrieve a Promise that resolves to all the objects in the object set. `.allAsync()` loads the same data as `.all()` and avoids blocking. It is useful for loading multiple independent object sets in parallel: start each `.allAsync()` call, then wait for them together with `Promise.all()`, rather than loading one object set after another.

Both methods load every object in full into memory, so use them only on object sets that are known to be small. Before calling `.all()` or `.allAsync()`, consider whether you need to:

* **Compute a count, sum, or group by:** Use [backend aggregations](#computing-aggregations) such as `.count()` or `.groupBy()` instead, which do not load objects.
* **Return a bounded result, a sample, or a list for display:** Use [`.orderBy(...).take(n)`](#ordering-and-limiting) instead.
* **Process an input that is already bounded:** `.all()` is appropriate when the input is known to be small, such as the visible rows that Workshop passes to a [function-backed column](/docs/foundry/functions/optimize-performance/#optimize-derived-column-generation).
* **Cover every matching object:** Keep `.all()`. Do not replace a traversal that must be complete with `.take(n)`, which silently truncates the result.

### Paging consistency and snapshots

`.all()` and `.allAsync()` page through results using the [Object Set Service (OSS)](/docs/foundry/ontologies/oss-limitations/) endpoints that retrieve all objects in an object set. These endpoints read successive pages from a consistent snapshot. Consistent snapshots are not guaranteed for streaming datasources. Paging consistency checks cannot be disabled for these endpoints. A traversal can fail with `PagingInconsistencyDetected` if the service detects an inconsistency between pages. A long-running traversal can also fail if its snapshot expires. Bounded `.take(n)` reads do not require consistency across pages, but `n` can be at most 10,000. If the function run itself has a snapshot, such as when an Action runs in [snapshot isolation](/docs/foundry/action-types/consistency-guarantees/#snapshot-isolation) mode, every read in the run is pinned to it, including `.take(n)`.

If a full traversal fails with a snapshot error, consider the following options:

* Compute the result with a backend aggregation instead.
* Use a bounded `.take(n)` read of up to 10,000 objects, if a partial result is acceptable for the function's needs.
* Filter to a stable subset of the data.
* Keep inputs small, so that the traversal finishes quickly.
* If the function is safe to repeat, retry it from the beginning to start a new traversal.
* Snapshots have a limited lifetime. If a long-running function fails because its snapshot expired, reassess whether the workflow requires a consistent view across reads. If it does not, you can disable snapshots in the [function configuration](/docs/foundry/functions/manage-functions/#consistent-snapshots). Function-backed actions that use snapshot isolation require snapshots to remain enabled. This setting does not entirely prevent paging inconsistency errors, because the `.all()` and `.allAsync()` methods enforce paging consistency regardless of the function configuration.

For the TSv2 equivalent, see [Load objects into memory](/docs/foundry/functions/typescript-v2-migration/#load-objects-into-memory).

## Ordering and limiting

Instead of retrieving all objects, you can load a limited number by applying an ordering clause to your object set, then specifying a specific number of objects to load. In TypeScript v1, you can use the following methods:

* `.orderBy()` specifies a searchable property to order by, and allows you to specify an ordering direction. Only properties whose types can be ordered (numbers, dates, and strings) are available for selection in this method. You can call `.orderBy()` multiple times to sort by multiple properties.
* `.orderByRelevance()` specifies that the objects should be returned in order of how well they match the provided filters, with the most relevant listed first. Relevance for a query term against a property value on a given object is a complex determination that takes into account the frequency of the term appearing in the property value, the frequency of the term appearing across all objects, and more. Relevance is less appropriate when performing only `.exactMatch()` filters or filtering on non-string properties. Only one of `.orderBy()` and `.orderByRelevance()` may be used in a single search.
* `.take()` and `.takeAsync()` enable you to retrieve a specified number of objects from the set. These methods are only available after you have specified an ordering.

`.orderBy(...).take(n)` returns at most `n` objects and silently drops the rest; it is not a way to paginate through an object set. Use it only when a partial result is correct. If your function needs only a summary, use a [backend aggregation](#computing-aggregations). To process a stable object set in batches, sort ascending on a unique, non-null property that supports range filters. The sort key must be unique so that advancing past the last value in a batch does not skip other objects with that value. For each subsequent batch, use `.range().gt(lastValue)` to filter to values greater than the last value in the previous batch. This pattern assumes that the matching objects and their sort-key values remain unchanged across queries. String properties do not support range filters in TypeScript v1, so a string primary key cannot be used for this pattern.

For TSv2, see [Load ordered results](/docs/foundry/ontology-sdk/typescript-osdk/#load-ordered-results); [Ordering and loading](/docs/foundry/functions/typescript-v2-migration/#ordering-and-loading) lists the TSv1 capabilities with no TSv2 form.

For example, the following code would retrieve the ten employees with the earliest start dates:

```typescript tab="TypeScript v1"
Objects.search()
    .employees()
    .orderBy(e => e.startDate.asc())
    .take(10)
```

As another example, imagine an object type `claims` which contains text of accident claims for an insurance company. Suppose you want to find a specific claim involving a red car and a deer. Without the `.orderByRelevance()` line, any results containing any of the words `red`, `car`, `collision`, `with`, or `deer` may have been returned in the top 10 results. With the `.orderByRelevance()` line, the first 10 results will be the claims that contain the most search terms, so that the most relevant claims will appear first.

The following example filters the claims and orders them by relevance:

```typescript tab="TypeScript v1"
const results = Objects.search()
    .claims()
    .filter(doc => doc.text.matchAnyToken("red car collision with deer"))
    .orderByRelevance()
    .take(10)
```

## Computing aggregations

:::callout{theme="warning" title="Aggregation limits in TypeScript v1"}
Aggregations returned from the TypeScript v1 Objects API are limited to **10,000 total buckets**. An error will be thrown if this limit is exceeded. <br><br>
When bucketing using `.topValues()`, results will be approximate if the data has more than 1,000 distinct values. The list of top values may not be accurate in that case.
:::

### Grouping objects by properties

In many cases, it is unnecessary to load all of the objects in your object set. Instead, you can simply load a bucketed aggregation of values to conduct further analysis.

To begin computing an aggregation, call the `.groupBy()` method on an object set. This allows you to specify bucketing on one of the searchable properties of the object type in the object set.

For TSv2, see [Types of group bys](/docs/foundry/ontology-sdk/typescript-osdk/#types-of-group-bys).

For example, this code groups employees by their start date:

```typescript tab="TypeScript v1"
Objects.search()
    .employees()
    .groupBy(e => e.startDate.byDays())
```

When specifying which property to bucket by, you will have to provide additional information about how the bucketing should be done depending on the property type. For TSv2, see the [group-by strategy mapping](/docs/foundry/functions/typescript-v2-migration/#group-by-strategy-mapping). The TypeScript v1 bucketing methods are as follows:

* For `boolean` properties, the only option is `.topValues()`. This returns two buckets, one for `true` and one for `false`.
* For string properties, there are two options:
  * `.topValues()`: For rapid response times and properties with a smaller cardinality. This buckets by the top 1,000 values for the string property. This limit is to ensure that the returned aggregation is not excessively large.
  * `.exactValues()`: For more exact aggregations and the possibility to consider up to 10,000 buckets for high cardinality properties. The amount of considered buckets can be specified via `.exactValues({"maxBuckets": numBuckets})` where `numBuckets` must be an integer value between 0 and 10,000. The response time for this method can take longer, as more results have to be considered.
* For numeric properties (for example, `Integer`, `Long`, `Float`, `Double`), the two bucketing options are:
  * `.byRanges()` allows you to specify the exact ranges that should be used. For example, you could use `.byRanges({ min: 0, max: 50 }, { min: 50, max: 100 })` to bucket objects into the two ranges of \[0, 50] and \[50, 100] that you specify here. The `min` of the range is inclusive and the `max` is exclusive. You may omit either `min` or `max` to represent a bucket containing values from -∞ to `max` or `min` to ∞ respectively.
  * `.byFixedWidth()` specifies the width of each bucket. For example, you could use `.byFixedWidth(50)` to bucket objects into ranges that each have a width of 50.
* For `LocalDate` properties, various convenience methods are provided for easy bucketing:
  * `.byYear()`
  * `.byQuarter()`
  * `.byMonth()`
  * `.byWeek()`
  * `.byDays()` buckets values into days. You may pass in a number of days to use for bucket widths.
* For `Timestamp` properties, the same bucketing options apply as for `LocalDate`, as well as the following additions:
  * `.byHours()` buckets values by hours. You may pass in a number of hours to use for bucket widths.
  * `.byMinutes()` buckets values by minutes. You may pass in a number of minutes to use for bucket widths.
  * `.bySeconds()` buckets values by seconds. You may pass in a number of seconds to use for bucket widths.
* For `Array` properties, the bucketing options are determined by the type of the elements in the array. In particular, you get the same bucketing methods for `Array<PropertyType>` as you would get for the `PropertyType` (for example, `Array<boolean>` gets the same bucketing methods as `boolean`).
  * For example, if you have an object set called `employeeSet` consisting of Alice and Bob, whose `Array<string>` property `pastCountries` holds `["US", "UK"]` and `["US"]` respectively, then `employeeSet.groupBy(e => e.pastCountries.exactValues()).count()` will return `{ "US": 2, "UK": 1 }`.

After grouping by one property, you may optionally call the `.segmentBy()` method to perform further bucketing. This allows you to compute a three-dimensional aggregation bucketed by two searchable properties. TypeScript v2 buckets by a second property through a second key in the same `$groupBy` object, which returns a different result shape; see [Capabilities with no TypeScript v2 equivalent](/docs/foundry/functions/typescript-v2-migration/#capabilities-with-no-typescript-v2-equivalent) in the migration guide.

For example, you could group employees by their start date as well as their role as follows:

```typescript tab="TypeScript v1"
Objects.search()
    .employees()
    .groupBy(e => e.startDate.byDays())
    .segmentBy(e => e.role.topValues())
```

### Choosing an aggregation metric

After grouping your object set, you can call various aggregation methods to compute aggregation metrics on each bucket. In TypeScript v1, methods that require a property only accept properties marked searchable. For the TypeScript v2 equivalents, see the [aggregation metric mapping](/docs/foundry/functions/typescript-v2-migration/#aggregation-metric-mapping) table in the migration guide. Possible TypeScript v1 aggregation methods are:

* `.count()` simply returns the number of objects in each bucket
* `.average()` returns the average number for the given numeric, timestamp, date property
* `.max()` returns the maximum value for the given numeric, timestamp, date property
* `.min()` returns the minimum value for the given numeric, timestamp, date property
* `.sum()` returns the sum of values for the given numeric property
* `.cardinality()` returns the approximate number of distinct values for the given property

In TypeScript v1, calling one of these methods returns either a `TwoDimensionalAggregation` or `ThreeDimensionalAggregation`. A `ThreeDimensionalAggregation` is returned if you called `.segmentBy()` before calling one of the final aggregation methods.

[Learn more about the structure of these aggregation types, including **valid bucketing types**.](/docs/foundry/functions/types-reference/#aggregation-types)

The resulting aggregations are wrapped in a `Promise`, as computing the aggregation requires loading data from a remote service. You can use the [async/await ↗](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function) syntax to unwrap the `Promise` result.

Below is a full TypeScript v1 example of loading an aggregation and returning it as a result:

```typescript tab="TypeScript v1"
import { Double, Function, ThreeDimensionalAggregation } from "@foundry/functions-api";
import { Objects } from "@foundry/ontology-api";

export class AggregationFunctions {
    @Function()
    public async employeesByRoleAndOffice(): Promise<ThreeDimensionalAggregation<string, string, Double>> {
        return Objects.search()
            .employee()
            .groupBy(e => e.title.topValues())
            .segmentBy(e => e.office.topValues())
            .count();
    }
}
```

In TypeScript v1, a grouped aggregation already has the shape of `ThreeDimensionalAggregation`, so the function can return it directly, as above. In TSv2, `.aggregate()` returns a flat array of rows, so the function must assemble the aggregation type itself. See [Aggregation types](/docs/foundry/functions/types-reference/#aggregation-types) and [Grouping](/docs/foundry/functions/typescript-v2-migration/#grouping).

Below is a full example of aggregating without `groupBy` statements. TypeScript v1 defends against an undefined count with `?? 0`:

```typescript tab="TypeScript v1"
import { Double, Function } from "@foundry/functions-api";
import { Objects } from "@foundry/ontology-api";

export class AggregationFunctions {
    @Function()
    public async employeesStats(): Promise<Double> {
        // Count of all employees, default to zero if count() returns undefined
        return Objects.search().employee().count() ?? 0;
    }
}
```

You can also perform other aggregations without `groupBy` by replacing the appropriate line in the TypeScript v1 code example above, such as:

* Count of all employees: `Objects.search().employee().count();` (as seen in example above)
* Average tenure of employees: `Objects.search().employee().average(e => e.tenure);`
* Maximum tenure of employees: `Objects.search().employee().max(e => e.tenure);`
* Minimum tenure of employees: `Objects.search().employee().min(e => e.tenure);`
* Sum of all employee salaries: `Objects.search().employee().sum(e => e.salary);`
* Number of offices: `Objects.search().employee().cardinality(e => e.office);`

For an example of manipulating aggregation results in memory, try the guide for [creating custom aggregations](/docs/foundry/functions/create-custom-aggregation/).
