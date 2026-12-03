<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/custom-aliases/
  原文标题: Documentation | Aliases > Custom aliases
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 自定义别名

自定义别名是用于存储配置参数、功能开关或环境特定设置等字符串值的命名引用。通过使用自定义别名而非将值硬编码，您可以将函数逻辑与特定配置解耦，并使函数能够在不同环境间移植。要在函数中按名称引用语言模型，请参阅[模型别名](/docs/foundry/functions/model-aliases/).

## 定义自定义别名

若要定义自定义别名，请打开 TypeScript v2 或 Python 代码仓库，然后执行以下步骤：

1. 打开**资源导入**侧边面板，并选择 **Platform SDK** 标签页。您将看到一个自定义别名部分。 <br><br>
    <br><br>
2. 选择**新建别名**以打开别名创建对话框。为别名名称填写**键**，并填写与其关联的**值**，然后选择**创建**。别名键在仓库内必须唯一。 <br><br>
    <br><br>
3. 自定义别名将显示在**自定义别名**部分中。

## 编辑自定义别名

若要编辑现有的自定义别名，请导航至 **Platform SDK** 标签页中的**自定义别名**部分。选择别名旁边的铅笔图标即可直接编辑其值。您也可以点击三点图标来编辑别名键或直接删除该别名。


## 在代码中使用自定义别名

若要在函数中使用自定义别名，请导入别名工具，并通过其键引用该别名：

```typescript tab="TypeScript v2"
import { Aliases } from "@osdk/functions";

export default function getCustomValue(): string {
    return Aliases.custom("myAlias");
}
```

```python tab="Python"
from functions.aliases import custom
from functions.api import function

@function
def get_custom_value() -> str:
    return custom("myAlias")
```

## 将自定义别名与 Marketplace 配合使用

当您将使用自定义别名的函数添加到 [Marketplace 产品](/docs/foundry/functions/marketplace-functions/)时，这些别名会自动显示为**输入**下的可配置参数。安装人员无需修改函数源代码，即可设置适合其环境的别名值。


### 设置说明

为帮助安装人员了解如何配置别名，您可以为别名参数添加说明。在**输入**下选择该别名以打开**详细信息**面板，然后在**常规**标签页中输入说明。


### 添加预设

您可以为别名定义预设值，供安装人员在安装过程中选择。在**详细信息**面板中，选择**预设**标签页并选择**手动覆盖**，以定义一组允许值。


### 安装体验

安装期间，安装人员将看到别名说明，并可以从预设值中选择，也可以手动配置别名。安装完成后，函数会将别名解析为安装人员配置的值。
