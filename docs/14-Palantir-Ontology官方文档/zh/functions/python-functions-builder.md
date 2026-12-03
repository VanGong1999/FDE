<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/python-functions-builder/
  原文标题: Documentation | Python > Use Python functions in Pipeline Builder
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 在 Pipeline Builder 中使用 Python 函数

Pipeline Builder 支持 Java 和 Python 用户定义函数（UDF）。本页介绍 Python UDF；若要改用 Java，请[详细了解 Java UDF](/docs/foundry/transforms-java/user-defined-functions/)。

## 前提条件

本指南假设您已经编写并发布了 Python 函数。请参阅我们的[Python 函数入门](/docs/foundry/functions/python-getting-started/)文档，了解相关教程。

## 架构

Python 函数在 Pipeline Builder 数据管道中作为边车容器运行。这意味着函数无需单独部署，并且可随数据管道的大小动态扩缩。嵌入式函数可以像 Pipeline Builder 中的其他转换一样[预览](/docs/foundry/pipeline-builder/outputs-preview-pipeline/)。

## Python 函数如何处理数据

在 Pipeline Builder 中将 Python 函数用作用户定义函数（UDF）时，该函数会针对**每一行运行一次**。Pipeline Builder 不会将整张表、`pandas` DataFrame 或 Spark DataFrame 传递给函数。您需要将一个或多个输入列映射到函数的参数；Pipeline Builder 随后会为每一行调用该函数，并将该行各单元格的值作为参数实参传入。

函数返回的值将构成输出表中的一个新列，每行生成一个值。因此，Python UDF 返回的是标量（单值）类型，例如 `str`、`int`、`float`、`bool` 或 `datetime`，而不是 DataFrame。没有可返回的 DataFrame 类型：Pipeline Builder 根据每一行的返回值组装出的列，*就是*最终的表格输出。

以下示例以两列作为输入，并为每行返回一个 `str` 值；Pipeline Builder 会将该值写入新列：

```python tab="Python"
from functions.api import function

@function
def full_name(first_name: str, last_name: str) -> str:
    return f"{first_name} {last_name}"
```

配置该转换时，将 `first_name` 和 `last_name` 参数映射到相应的输入列。转换运行时，Pipeline Builder 会为每一行计算 `full_name`，并将返回的字符串写入新的输出列。

有关所有受支持的输入和输出类型及其在 Python 中的对应类型的完整列表，请参阅[类型参考](/docs/foundry/functions/types-reference/)。该参考中的[本体类型](/docs/foundry/functions/types-reference/#ontology-types)不受 Pipeline Builder 支持：接受或返回其中某种类型的函数无法导入，也不会出现在可用函数列表中。

### 返回结构体

若要从单个函数返回多个相关值，请返回[自定义类型（struct）](/docs/foundry/functions/types-reference/#structcustom-type)，而不是标量。Pipeline Builder 会将返回值添加为一个 struct 列，其中自定义类型的每个属性对应一个字段。随后，您可以使用 [Get struct field](/docs/foundry/pipeline-builder/functions-index/#get-struct-field) 转换提取各个字段。

```python tab="Python"
from dataclasses import dataclass
from functions.api import function, Double

@dataclass
class Stats:
    total: Double
    average: Double

@function
def compute_stats(a: Double, b: Double) -> Stats:
    total = a + b
    return Stats(total=total, average=total / 2)
```

## 在 Pipeline Builder 数据管道中使用函数

:::callout{theme="warning"}
Pipeline Builder 不支持调用大语言模型（LLM）的 UDF。若要在数据管道中使用 LLM，请改为设置 [Use LLM node](/docs/foundry/pipeline-builder/pipeline-builder-llm/)。
:::

请按照以下步骤，在数据管道中准备并配置 Python 函数：

1. 打开要在其中使用 Python 函数的 Pipeline Builder 数据管道。


2. 使用以下两种方法之一，将您的 UDF 导入 Pipeline Builder：
   * **从图形视图：**
     1. 在数据管道图的上方选择 **可重用项**，然后选择 **用户定义函数**。 <br><br>
     <br><br>
     2\. 选择 **导入 UDF**，在可用函数中搜索所需函数
     4\. 关闭导入对话框，在希望使用该函数的 Pipeline Builder 图中选择 **转换**。
     5\. 在转换列表中，找到左侧的 **UDF** 选项卡，即可查看已导入的函数。
   * **使用转换选择器：**
     1. 在 Pipeline Builder 图中选择 **转换**。
     2. 输入要导入的 UDF 名称。 <br><br>
     <br><br>
     3\. 选择 **搜索未导入的 UDF**。
3. 填写转换定义，指定输入列和参数，然后选择 **应用**。


现在，您应该可以在 Pipeline Builder 图中看到 Python 函数，并预览该函数的输出。


## Pipeline Builder 中的外部 API 调用

要通过 Pipeline Builder 调用外部系统的 API，您可以发布[可访问外部系统的 Python 函数](/docs/foundry/functions/api-calls/)。这样，您就可以编写与外部系统通信的逻辑，并将其作为数据管道的一部分使用。

若要在 Pipeline Builder 中将函数用作用户定义函数 (UDF)，函数中使用的所有源都必须配置为可导入到数据管道中。要配置此设置，请导航至数据连接中的相应源，然后进入 **连接设置 > 代码导入配置** 选项卡：


为源启用此选项并发布 Python 函数后，该函数即可像其他任何 Python 函数一样，在您的数据管道中使用。

## Pipeline Builder 中的 Palantir 本体（Ontology）访问

:::callout{theme="warning"}
Pipeline Builder UDF 不支持通过 `FoundryClient()` 或本体 SDK (OSDK) 直接访问本体。在 UDF 中实例化 `FoundryClient()` 并访问本体时，会返回 `EnvironmentNotConfigured` 错误。此限制有助于防止数据在不同构建之间被取消标记或泄露。
:::

如需从 Pipeline Builder UDF 访问本体数据，请考虑以下方法：

* **使用外部源：** 为执行本体查询的 Python 函数创建外部源，然后将该源导入 Pipeline Builder UDF。这样可以避免在 UDF 上下文中直接查询本体时出现身份验证和权限问题。要配置该源，请在数据连接中导航至该源，并按照[上文](#external-api-calls-in-pipeline-builder)所述启用 **连接设置 > 代码导入配置**。
* **连接基于本体构建的数据集：** 如果您的使用场景允许，请维护一个包含相关本体支持数据的独立数据集，并将其连接到数据管道中。这样无需调用本体 API，同时支持去重或存在性检查。
