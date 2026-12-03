<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/python-getting-started/
  原文标题: Documentation | Python > Getting started
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# Python 函数入门

以下文档将引导您完成准备 Python 函数以供 Palantir 平台使用的初始步骤。您将了解如何创建 Python 函数仓库、提交和发布函数、在实时预览中进行测试等操作。

## 创建 Python 函数仓库

导航至您选择的项目，然后选择 **+ 新建 > 仓库**，以创建新的代码仓库。选择 **Python 函数**模板来初始化仓库。我们建议将所有用于 Workshop 或基于本体的应用的函数放在同一个仓库中，以尽量降低成本。


仓库创建完成后，导航至 `python-functions/python/python-functions/my_function.py` 文件。

## 探索仓库

仓库初始化时将包含一个 `my_function.py` 文件，其中提供了一些示例函数，包括以下内容：

```python tab="Python"
from functions.api import function, String

@function
def my_function() -> String:
    return "Hello World!"
```

请注意，该函数必须满足以下约束：

* 函数必须使用 `functions.api` 包中的 `@function` 进行装饰，才能被识别为 Python 函数。您可以拥有多个 Python 文件，每个文件中包含多个函数，但*只有带有此装饰器的函数*才会注册为 Python 函数。
* 函数必须声明其所有输入的类型以及输出的类型，可以使用 functions API 包中的类型，也可以使用对应的 Python 类型。例如，上述示例的输出类型声明为 functions API 中的 `String`，但也可以声明为对应的 Python 类型 `str`。

即使您使用 API 类型声明参数类型（例如 `String`），运行时传给函数的仍是相应的 Python 类型（在此示例中为 `str`）。

有关 Python 函数中类型的完整概览，请参阅我们的[类型参考文档](/docs/foundry/functions/types-reference/)。

如需向仓库中添加 Python 包，请使用 **Libraries** 侧边面板，具体操作请参阅[发现和使用 Python 库](/docs/foundry/transforms-python/use-python-libraries/)。

## 在实时预览中测试

添加新函数后，您可以立即在 **函数**辅助面板中运行它。从屏幕左下角打开 **函数**辅助面板，然后选择 **实时预览**。选择 `add_seconds_to_datetime` 函数，输入参数值，再选择 **运行**以执行代码。


选择右上角的 **提交**，将更改提交到仓库的 `master` 分支。

### 提交并发布函数

编写完函数后（或取消注释一个提供的示例函数后），请按照以下步骤提交并发布该函数。

1. 在 **源代码管理**选项卡中选择 **提交**，然后添加提交消息，以提交更改。
2. 从屏幕顶部中央选择 **分支**选项卡，然后选择 **标签和发布**。
3. 选择 **新建标签**，并为该发布提供版本号。


4. 选择 **标记并发布**，然后等待发布步骤完成。

5. 检查成功后，选择 **代码**选项卡，然后打开页面底部的 **函数**选项卡。您将在结果中看到 `my_function`。<br><br>
    <br><br>

6. 选择该函数，然后选择 **运行**以执行刚刚发布的函数。


## 添加另一个函数

现在，我们将向此代码仓库添加一个更复杂的函数，以进行测试和发布。将以下代码复制并粘贴到 `my_function` 文件的末尾。

```python tab="Python"
from functions.api import function, String
from datetime import datetime, timedelta

@function
def add_seconds_to_datetime(start_time: datetime, elapsed_millis: int) -> str:
    dt = start_time + timedelta(milliseconds=elapsed_millis)
    return dt.isoformat()
```

如需了解如何在平台中使用 Python 函数的更多示例，请参阅我们关于[在 Pipeline Builder 中使用 Python 函数](/docs/foundry/functions/python-functions-builder/)和[在 Workshop 中使用 Python 函数](/docs/foundry/functions/python-functions-workshop/)的文档。
