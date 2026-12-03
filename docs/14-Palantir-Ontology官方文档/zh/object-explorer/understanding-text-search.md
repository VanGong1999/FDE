<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-explorer/understanding-text-search/
  原文标题: Documentation | Search and explore objects > Understanding text search
  所属栏目: object-explorer
  抓取时间: 2026-12-02
-->
# 了解文本搜索

整个 Foundry 平台中的文本搜索（包括对象浏览器、Workshop 和 Functions API 中的文本搜索）依赖底层搜索引擎，该引擎通过称为**分析器**的机制处理文本。了解分析器的工作原理有助于您编写更有效的搜索查询，并在应用程序中构建更好的搜索体验。

## 文本分析的工作方式

为搜索建立字符串属性索引时，平台会通过分析器处理其值。默认分析器称为**标准分析器**（请参阅 [Lucene StandardAnalyzer ↗](https://lucene.apache.org/core/10_2_0/core/org/apache/lucene/analysis/standard/StandardAnalyzer.html)），它会执行以下步骤：

1. 在空白字符和标点符号的边界处，将文本拆分为称为**词元**的单个词。
2. 将所有词元转换为小写。

例如，属性值 `The Quick Brown Fox` 会存储为词元 `the`、`quick`、`brown` 和 `fox`。搜索 `quick` 时，搜索引擎会将该词元与已存储的词元进行匹配，并找到匹配项。

这种基于词元的方法具有以下重要影响：

* 默认情况下，搜索**不区分大小写**，因为在建立索引时，所有词元都会被转换为小写。
* 非短语查询会分别匹配各个词元。例如，搜索 `brown fox` 时，会分别评估 `brown` 和 `fox` 词元，因此会匹配任何同时包含这两个词元的属性，而不考虑顺序或距离。若要要求词元按顺序一起出现，请使用短语搜索（`"brown fox"`）。
* 搜索 `rown` **不会**匹配 `brown`，因为 `rown` 不是完整的词元。

### 分析器类型

字符串属性所用的分析器在 Palantir 本体（Ontology）中进行配置。可用的分析器类型如下：

| 分析器 | 行为 | 示例值 | 生成的词元 |
| ----- | ----- | ----- | ----- |
| 标准（默认） | 按空白字符和标点符号拆分，并转换为小写 | `The Quick-Brown Fox` | `the`、`quick`、`brown`、`fox` |
| 简单 | 在任意非字母字符处拆分，并转换为小写（丢弃数字和标点符号） | `The Quick-Brown Fox 42` | `the`、`quick`、`brown`、`fox` |
| 不分析 | 将整个值存储为单个词元 | `The Quick-Brown Fox` | `The Quick-Brown Fox` |
| 空白字符 | 仅按空白字符拆分，保留大小写 | `The Quick-Brown Fox` | `The`、`Quick-Brown`、`Fox` |
| 语言 | 应用特定于语言的词元化、词干提取和停用词移除 | `Running quickly`（英语） | `run`、`quick` |

语言分析器支持以下语言：`english`、`french`、`german`、`japanese`、`korean`、`arabic` 和 `combined_arabic_english`。

您可以在**本体管理器**中查看或更改属性的分析器，位置为该属性的搜索配置。属性必须启用 **Searchable** 渲染提示，才能被搜索。

### 词元中的特殊字符处理

标准分析器将下划线和句点视为词元的一部分，而不是分隔符。这意味着：

* `banana_pudding` 会存储为单个词元 `banana_pudding`，而不是 `banana` 和 `pudding`。
* `user.name` 会存储为单个词元 `user.name`，而不是 `user` 和 `name`。

使用基于词元的搜索方法时，搜索 `banana` **不会**匹配值 `banana_pudding`。如果需要匹配此类值，请使用类似 `banana*` 的通配符搜索，或考虑使用空白字符分析器。

## 对象浏览器中的搜索

对象浏览器仍然是发现本体中的对象、执行全局搜索和查看单个对象的主要界面。[Insight](/docs/foundry/insight/overview/) 基于对象浏览器构建，提供更丰富的分析功能，并可与对象浏览器一并使用。

对象浏览器提供两个搜索界面，二者的匹配行为各不相同。

### 全局搜索栏

对象浏览器主页和结果页上的全局搜索栏会执行基于词元的搜索，涵盖所有对象类型的所有可搜索属性。默认情况下，查询中的每个单词都会使用 OR 逻辑独立进行搜索。例如，搜索 `yellow cab` 会返回匹配 `yellow` 或 `cab` 的对象。

你可以使用[搜索语法](/docs/foundry/object-explorer/search-syntax/)中描述的搜索语法功能调整此行为：

* **短语搜索：** 用引号（`"yellow cab"`）包裹词项，以要求精确的短语匹配。
* **逻辑运算符：** 使用 **AND**、**OR** 和 **NOT** 组合搜索条件。
* **通配符：** 使用 `*` 匹配零个或多个字符，或使用 `?` 匹配单个字符。支持尾部通配符（`term*`），但不支持同时使用前导和尾部通配符（例如 `*row*`）。
* **模糊搜索：** 在词项末尾追加 `~`，以查找近似匹配。

在全局搜索栏中，**不支持**前导通配符搜索。仅当在探索中筛选单个字符串属性时才能使用此功能，而且仅适用于在**本体管理器**中启用了 **启用前导通配符** 渲染提示的字符串属性。此外，还必须选中 **可搜索** 渲染提示。有关配置渲染提示的更多信息，请参阅[渲染提示](/docs/foundry/object-link-types/metadata-render-hints/)。

### 探索中的属性筛选器

探索特定对象类型时，你可以为单个字符串属性添加关键字筛选器。这些筛选器提供以下匹配模式：

| 模式 | 行为 |
| ----- | ----- |
| 包含（默认） | 匹配属性包含所有搜索词元的对象 |
| 开头为 | 匹配属性包含以搜索词项开头的词元的对象（等同于 `term*`） |
| 精确 | 匹配属性值与搜索词项完全一致的对象 |
| 不是 | 排除属性包含搜索词元的对象 |

属性关键字筛选器会与属性分析器生成的各个词元进行匹配。如果属性使用 **不分析** 分析器，则整个值会被视为单个词元，并且必须按单个词元进行匹配。

## 前导通配符搜索

前导通配符搜索可用于查找属性值以特定词项结尾的对象。例如，搜索 `*smith` 会匹配 `Goldsmith`、`Blacksmith` 和 `smith` 等值。

### 启用前导通配符搜索

要使用前导通配符搜索，必须在相关字符串属性上启用 **启用前导通配符** 渲染提示：

1. 在**本体管理器**中，导航到目标对象类型并选择要配置的字符串属性。
2. 在属性编辑器中，选择 **启用前导通配符** 渲染提示。
3. 确保同时选中 **可搜索** 渲染提示，因为前导通配符功能需要此设置。
4. 保存更改，并将对象类型所依托的数据源重新索引到 Object Storage v1 (Phonograph) 中。你可以等待下一次触发的重新索引，也可以从**数据源**选项卡手动启动重新索引。

有关可用渲染提示的完整列表，请参阅[渲染提示](/docs/foundry/object-link-types/metadata-render-hints/)。

### 使用前导通配符搜索

启用渲染提示后，你可以在对象浏览器的属性筛选器中使用前导通配符，只需在搜索词项前加上 `*`。例如：

* `*smith` 匹配 `Goldsmith`、`Blacksmith` 和 `smith`。
* `*ing` 匹配 `running`、`swimming` 和 `ing`。

:::callout{theme="warning"}
同时使用前导和尾部通配符（`*term*`）**不受支持**。可以使用前导通配符（`*term`）或尾部通配符（`term*`），但不能同时使用两者。如果需要部分字符串匹配，请考虑使用[地理要素（Contour）](/docs/foundry/contour/overview/)或 Workshop（低代码应用构建器）筛选列表中的 Regex 模式。
:::

## 在 Workshop 中搜索

Workshop（低代码应用构建器）提供多种搜索和过滤对象的方式，每种方式的功能各不相同。

### 过滤列表关键词搜索

[过滤列表](/docs/foundry/workshop-widgets/filter-list/)关键词搜索组件]支持五种搜索模式，用户可在查询时选择：

| 模式 | 行为 |
| ----- | ----- |
| 全部 | 范围最广的搜索。 combines token matching, wildcard matching, and prefix matching to return any results that partially or fully match the query. Wildcard sub-matches compare the query directly against indexed tokens without applying the analyzer to the query, so wildcard queries work most predictably on properties using the **Not analyzed** or **Whitespace** analyzer. |
| 任意 | 匹配属性中包含任意搜索词元的对象 |
| 精确 | 匹配属性按顺序将所有搜索词元作为精确短语包含在内的对象 |
| 高级 | 支持使用 **AND**、**OR**、**NOT**、引号和括号的布尔语法进行复杂查询 |
| 正则 | 使用正则表达式模式匹配对象的属性词元 |

有关高级过滤的更多详细信息，请参阅[过滤列表高级过滤](/docs/foundry/workshop-widgets/filter-list/#advanced-filtering)文档]。

### 探索搜索栏组件

Workshop 中的**探索搜索栏**组件使用与对象浏览器全局搜索栏相同的搜索基础设施。它支持相同的语法，包括用于短语搜索的引号、逻辑运算符、通配符和模糊搜索。

### 对象集过滤变量

[对象集过滤变量](/docs/foundry/workshop/object-set-filter-variables/)支持一种仅执行前缀匹配的 `CONTAIN` 过滤器。例如，如果属性值为 `id000123`，过滤查询为 `id0001`，则视为匹配。但是，查询 `d0001` **不会**匹配，因为它不是从该值的开头开始。

## Functions API 中的搜索

[Functions API (TSv1)](/docs/foundry/functions/api-object-sets/#filtering)]可通过其字符串过滤方法对文本搜索行为进行最精细的控制：

| 方法 | 行为 |
| ----- | ----- |
| `.exactMatch()` | 匹配属性值与查询字符串完全匹配的对象 |
| `.phrase()` | 将查询拆分为词元，匹配按顺序包含所有词元且这些词元之间没有其他词元的属性值 |
| `.phrasePrefix()` | 与 `.phrase()` 相同，但最后一个词元也可匹配以它开头的词元 |
| `.prefixOnLastToken()` | 将查询拆分为词元，匹配以任意顺序包含所有词元的属性值，其中最后一个词元也可匹配以它开头的词元 |
| `.matchAnyToken()` | 将查询拆分为词元，匹配包含任意词元的属性值 |
| `.matchAllTokens()` | 将查询拆分为词元，匹配以任意顺序包含所有词元的属性值 |
| `.fuzzyMatchAnyToken()` | 与 `.matchAnyToken()` 相同，但允许在编辑距离范围内进行近似匹配 |
| `.fuzzyMatchAllTokens()` | 与 `.matchAllTokens()` 相同，但允许在编辑距离范围内进行近似匹配 |

:::callout{theme="warning"}
`.phrase()` 和 `.phrasePrefix()` 方法不会跨越下划线或句点所创建的词元边界进行匹配。例如，`.phrase("banana")` 不会匹配值 `banana_pudding`，因为 `banana_pudding` 是单个词元。
:::

## 搜索功能对比

下表汇总了每种上下文中可用的搜索功能：

| 功能 | 对象浏览器 (全局) | 对象浏览器 (属性过滤器) | Workshop 过滤器列表 | Functions API |
| ----- | ----- | ----- | ----- | ----- |
| 词元搜索 | 是 | 是 | 是 | 是 |
| 短语搜索 | 是 (引号) | 否 | 是 (Exact mode) | 是 (`.phrase()`) |
| 前缀搜索 | 是 (`term*`) | 是 (Starts with) | 是 (All mode) | 是 (`.phrasePrefix()`, `.prefixOnLastToken()`) |
| 前置通配符搜索 | 否 | 是 (需要渲染提示) | 否 | 否 |
| 通配符搜索 | 是 (`*`, `?`) | 否 | 是 (All mode) | 否 |
| 模糊搜索 | 是 (`~`) | 否 | 否 | 是 (`.fuzzyMatchAnyToken()`, `.fuzzyMatchAllTokens()`) |
| 布尔运算符 | 是 (AND, OR, NOT) | 否 | 是 (Advanced mode) | 是 (`Filters.and()`, `Filters.or()`, `Filters.not()`) |
| 正则表达式 | 否 | 否 | 是 (Regex mode) | 否 |

## 常见陷阱

* **部分单词搜索不会匹配词元：** 搜索 `app` 不会匹配 `application`，除非使用通配符 (`app*`) 或前缀搜索方法。这是因为标准分析器生成的词元为 `application`，而 `app` 并非精确的词元匹配。
* **下划线和句点会阻止词元拆分：** 标准分析器将 `first_name` 和 `user.name` 视为单个词元。如果需要在 `first_name` 中搜索 `first`，请使用通配符或考虑更改该属性的分析器。
* **未加引号的多词查询在对象浏览器中使用 OR 逻辑：** 在对象浏览器的全局搜索栏中搜索 `New York`，会返回与 `new` OR `york` 匹配的对象，其中可能包含您未预期的结果。请使用 `"New York"` 进行精确短语匹配。
* **通配符过滤器不会分析查询：** 使用通配符搜索（例如 `Quick*`）时，查询字符串不会经过分析器处理，而是按字符逐一与已索引的词元进行比较。这会产生以下两点影响：
  * **大小写必须与索引形式一致。** 对于使用标准分析器（该分析器会将所有词元转为小写）的属性，包含大写字母的通配符查询将无法匹配，即使原始文本在分析器将它们转为小写之前包含这些字母。
  * **多词通配符查询无法匹配。** 由于每个已索引词元都是单个单词，包含空白字符（例如 `a search term*`）的通配符查询会与单个词元分别比较，因此无法匹配。因此，通配符搜索实际上仅适用于单词查询。如需进行跨单词的部分匹配，请考虑使用[地理要素（Contour）](/docs/foundry/contour/overview/) 或 Workshop 过滤器列表中的 Regex 模式。
* **前置通配符需要渲染提示：** 前置通配符搜索 (`*term`) 仅适用于在 **本体管理器** 中启用了 **Enable leading wildcards** 渲染提示的字符串属性。如果没有此渲染提示，前置通配符查询将不会返回结果。
* **不支持同时使用前置和尾随通配符：** 您无法在对象浏览器或 Workshop 中搜索 `*term*`。如果需要进行字符串部分匹配，请考虑使用[地理要素（Contour）](/docs/foundry/contour/overview/) 或 Workshop 过滤器列表中的 Regex 模式。
