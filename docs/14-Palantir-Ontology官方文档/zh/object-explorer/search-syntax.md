<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-explorer/search-syntax/
  原文标题: Documentation | Search and explore objects > Search syntax
  所属栏目: object-explorer
  抓取时间: 2026-12-02
-->
# 搜索语法

对象浏览器支持搜索所有对象及其属性。为帮助你找到所需内容，本页介绍了[全局搜索栏](/docs/foundry/object-explorer/getting-started/#global-search-bar-a)的搜索语法。

### 引号

默认情况下，输入搜索栏的各个单词将彼此独立地进行搜索。例如，搜索 `yellow cab` 将返回属性值匹配 `yellow` 或 `cab` 的所有对象。

可以使用引号改变这一行为。在对象浏览器中搜索 `"yellow cab"` 将返回一个或多个属性值中包含精确短语 `yellow cab` 的所有对象。搜索此类短语通常比逐个搜索单词产生的结果更少。

### 逻辑运算符（not/and/or）

可以使用 **NOT**、**AND** 和 **OR** 运算符增强对象浏览器中的文本搜索。

#### 连接运算符

使用 **AND** 和 **OR** 作为连接运算符，以组合两个不同的搜索条件。具体而言，可以使用 **AND** 搜索同时满足两个条件的项目，而 **OR** 则搜索至少满足其中一个条件的项目。例如，要搜索同时涉及曼哈顿和布鲁克林的出租车行程，可以搜索 `Manhattan AND Brooklyn`。同样，要搜索涉及曼哈顿或布鲁克林的出租车行程，请搜索 `Manhattan OR Brooklyn`。

#### 否定运算符

与一次应用于多个条件的连接运算符（例如 `dogs AND cats` 或 `vanilla OR chocolate`）不同，**NOT** 运算符应用于单个条件，用于搜索*不*满足该条件的元素。

例如，如果搜索 `NOT Brooklyn`，对象浏览器将返回除提及布鲁克林的搜索结果*之外*的所有结果。**NOT** 运算符也可以应用于组合条件。或者，搜索 `NOT (Manhattan OR Brooklyn)` 将返回所有搜索结果，*但不包括*提及布鲁克林或曼哈顿的结果。

#### 组合运算符

使用引号创建的短语也可以纳入搜索。例如，`"yellow cab" AND Manhattan` 是有效的表达式。

也可以使用括号将逻辑运算符组合成更复杂的表达式。例如，以下搜索将返回未引用曼哈顿但引用了黄色或绿色出租车的对象：`("yellow cab" OR "green cab") AND (NOT Manhattan)`。

### 通配符

* `?`：问号可用于替换单个字符
  * 搜索 `qu?ck` 将返回 `quick`、`quack`、`qu4ck` 等的结果
* `*`：星号可用于替换零个或多个字符
  * 搜索 `bro*` 将返回 `bro`、`brother`、`broadcasting` 等的结果
  * 也支持前导通配符：搜索 `*smith` 将返回 `smith`、`Goldsmith`、`Blacksmith` 等的结果。前导通配符要求在**本体管理器**中的字符串属性上启用 **Enable leading wildcards** 渲染提示。有关更多信息，请参阅[渲染提示](/docs/foundry/object-link-types/metadata-render-hints/)。

:::callout{theme="warning"}
不支持同时使用前导和尾随通配符（`*term*`）。可以使用前导通配符（`*term`）或尾随通配符（`term*`），但不能同时使用两者。如果需要执行此类查询，请考虑使用替代工具，例如[地理要素（Contour）](/docs/foundry/contour/overview/)。
:::

有关文本搜索在整个平台中如何工作（包括分析器行为，以及 Workshop（低代码应用构建器）和 Functions API 中的搜索能力）的详细说明，请参阅[了解文本搜索](/docs/foundry/object-explorer/understanding-text-search/)。

### 模糊搜索

在搜索词项末尾使用 `~` 运算符，可以对相似词项和精确匹配项执行“模糊”匹配。例如，`quikc~` 将返回 `quick` 和 `quack` 的结果。
