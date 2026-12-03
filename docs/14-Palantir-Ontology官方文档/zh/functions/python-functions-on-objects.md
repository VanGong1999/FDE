<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/python-functions-on-objects/
  原文标题: Documentation | Python > Functions on objects
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 对象上的函数

您可以使用 Python 本体 SDK 编写与 Palantir 本体（Ontology）交互的函数。

## 生成 Python 本体 SDK

若要生成 Python 本体 SDK 客户端，请前往 [**资源导入**侧边栏](/docs/foundry/functions/resource-imports-sidebar/)]，然后选择
**添加 > 本体**。随后，选择所需的本体，并导入您希望在函数中与之交互的对象和链接。
保存并确认所选项后，会出现一条横幅，提示尚未创建对应的 OSDK。

前往 **SDK 生成**选项卡，以生成并安装 OSDK。

:::callout{theme="warning"}
如果 SDK 生成返回导入错误（例如 `cannot import name 'Equipment2' from 'ontology_sdk.ontology.objects'`），请确认您已在界面底部的蓝色栏中选择了一个本体。导入对象类型并不会选择生成 SDK 所需的本体。
:::


如果尚未生成 OSDK，系统会提示您输入所生成包的名称。
首个版本生成后，包名称无法更改。

选择 **创建新版本**后，您可以在此视图中监控生成进度。




这将在任务运行器面板中触发交互式安装。
该任务成功完成后（任务运行器将显示 `BUILD SUCCESSFUL`），即可在代码辅助会话中使用 OSDK 的代码补全功能。

`meta.yml` 文件也会更新，以包含对所生成包的引用。
您也可以不使用安装辅助工具，而手动更新 `meta.yml`；但如果手动更新 `meta.yml`，则需要重新构建代码辅助会话，才能检测到这些更改。


每当您在侧边栏中导入其他资源时，系统都会提示您生成并安装包含这些资源的新版 OSDK。
此外，如果修改了已导入的资源（例如，为已导入的对象类型添加新属性），则需要生成新的 OSDK 版本，才能纳入这些更改。

生成的 OSDK 还为结构体属性提供类。请从对象专属模块中导入每个结构体属性类：

```python
from ontology_sdk.ontology.objects import MyObjectType
from ontology_sdk.ontology.objects.my_object_type import MyStructPropertyClass
```

有关使用已生成的结构体属性类的示例，请参阅[编辑结构体属性](/docs/foundry/functions/python-ontology-edits/#edit-struct-properties)。

## 示例

对于一个名为 `Aircraft`、包含 `brand` 和 `capacity` 属性的示例对象类型，可以编写一个接受 `Aircraft` 对象并生成其摘要的函数，如下所示：

```python
from functions.api import function
from ontology_sdk.ontology.objects import Aircraft

@function
def aircraft_input_example(aircraft: Aircraft) -> str:
    return f"{aircraft.brand} aircraft, holds {aircraft.capacity} passengers"
```

此外，如果要搜索满足特定容量阈值的 `Aircraft` 对象，可以编写以下代码：

```python
from functions.api import function
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Aircraft
from ontology_sdk.ontology.object_sets import AircraftObjectSet

@function
def aircraft_search_example() -> AircraftObjectSet:
    client = FoundryClient()
    return client.ontology.objects.Aircraft.where(Aircraft.object_type.capacity > 100)
```

Python OSDK 还提供与 pandas DataFrame 互操作等测试版功能：

```python
from functions.api import function
from ontology_sdk.ontology.object_sets import AircraftObjectSet

@function
def aircraft_dataframe_example(aircrafts: AircraftObjectSet) -> int:
    df = aircrafts.to_dataframe()
    return df['capacity'].sum()
```

有关更多信息，请参阅 [Python 本体 SDK 文档](/docs/foundry/ontology-sdk/python-osdk/)]。
