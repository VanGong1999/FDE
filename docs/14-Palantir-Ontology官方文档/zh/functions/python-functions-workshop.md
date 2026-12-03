<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/python-functions-workshop/
  原文标题: Documentation | Python > Use Python functions in Workshop
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 在 Workshop 中使用 Python 函数

## 前提条件

本指南假设您已经编写并发布了一个 Python 函数。有关教程，请参阅 [Python 函数入门](/docs/foundry/functions/python-getting-started/)] 文档。有关如何使用 Python SDK 查询本体的示例，请参阅 [Python 本体 SDK 文档](/docs/foundry/ontology-sdk/python-osdk/)]。

## 在 Workshop 中使用 Python 函数

在 Workshop 中，从模块左侧的 **变量** 选项卡搜索该 Python 函数。[无服务器函数和已部署函数](/docs/foundry/functions/functions-deployed/#choose-between-deployed-and-serverless-execution-modes)] 都会显示在这里。无服务器函数始终可以按任意版本运行，无需手动部署。对于已部署函数，函数及其函数版本旁会显示一个图标，图标有三种状态之一：

* **运行中：** 此函数和版本可以处理请求。
* **已停止：** 此函数和版本不可用。在函数选择器中，将鼠标悬停在信息图标上，选择 **配置**，然后选择 **创建并启动部署**，以使该函数可用。
* **升级中：** 此函数和版本尚不可用。


### 发布新版本

函数仓库在同一时间仅托管一个版本。为了在对函数进行更改时尽量缩短停机时间，我们建议按照[此处](/docs/foundry/functions/python-getting-started/#commit-and-publish-a-function)]所述，添加一个包含这些更改的新函数（例如 `function_v1`）并为其添加标签。在“标签和发布”下的已发布函数中，选择 **在本体管理器中打开**。

在本体管理器中，选择要在应用程序中使用的函数仓库版本，然后选择 **升级**。


将所有使用此仓库中函数的下游应用程序更新为您已部署的新版本。之前的部署版本将不再运行，因此在进行此更改时，您的应用程序会短暂停机。您将同时拥有 `function_v0` 和 `function_v1`，因此在需要切换到新部署版本时，无需更改正在使用的函数。当 `function_v0` 不再使用时，可以删除该函数。

### 调试错误

如果您的函数在 Workshop 中未按预期运行，请先检查问题是否与函数的逻辑或响应能力有关。如果逻辑存在问题，请检查后端代码仓库中的源代码。如果函数无响应或抛出错误，请按照以下步骤操作：

1. 检查您在函数选择器下拉菜单中选择的版本当前是否正在运行。


2. 如果函数尚未部署或出现 `Upgrading`，将鼠标悬停在函数的信息图标上，然后选择 **配置**。这将进入本体管理器，您可以在其中选择 **启动部署**，让函数重新运行。


3. 如果您的函数出现 `Running`，或者您需要了解有关部署行为的更多信息，请从本体管理器左侧面板中选择 **部署**，以查看详细日志。选择 **查看实时日志** 后，也可以查看 SLS 日志。


## 创建由函数支持的列

要创建由函数支持的列，您必须发布符合以下要求的函数：

* 函数的输入参数必须包含一个对象集参数（从 `ontology_sdk.ontology.object_sets` 导入），也可以包含其他输入参数。该对象集参数可让表中显示的对象传入函数，以生成所需的派生列。这里也可以使用 `list[ObjectType]` 参数，但此选项性能较低，不建议使用。

* 函数的返回类型必须为 `dict[ObjectType, ColumnType]`，其中 `ColumnType` 是该列所需的[类型](/docs/foundry/functions/types-reference/#types-reference)，或为 `dict[ObjectType, CustomType]`，用于让函数返回多列。详细了解[自定义类型](/docs/foundry/functions/types-reference/#structcustom-type)。

配置并发布符合上述条件的函数后，您可以在[对象表](/docs/foundry/workshop-widgets/object-table/#features-of-function-backed-properties) 小组件配置中配置由函数支持的属性列。

返回一个列的函数示例：

```python
from functions.api import Date, Integer, String, function
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.object_sets import MyObjectTypeObjectSet
from ontology_sdk.ontology.objects import MyObjectType

@function
def function_backed_column_single_col(
    selected_objects: MyObjectTypeObjectSet
) -> dict[MyObjectType, Integer]:
    final_dict = {}

    for curr_obj in selected_objects:
        final_dict[curr_obj] = 10 # The value can be defined for any arbitrary logic

    return final_dict
```


返回多个列的函数示例：

```python
from dataclasses import dataclass

@dataclass
class CustomType:
    column_name_a: int
    column_name_b: int

@function
def function_backed_column_multiple_cols(
    selected_objects: MyObjectTypeObjectSet, some_other_parameter: String
) -> dict[MyObjectType, CustomType]:
    final_dict = {}

    for curr_obj in selected_objects:
        final_dict[curr_obj] = CustomType(column_name_a=10, column_name_b=20)

    return final_dict

```
