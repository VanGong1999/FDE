<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/model-aliases/
  原文标题: Documentation | Aliases > Model aliases
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 模型别名

模型别名是语言模型的命名引用，为代码中引用语言模型提供了便捷方式。

有关在函数中使用语言模型的完整操作指南，请参阅 [TypeScript v2 和 Python 函数中的语言模型](/docs/foundry/functions/language-models-python-tsv2/)。

## 定义模型别名

要定义模型别名，请打开 TypeScript v2 或 Python 代码仓库，然后按照以下步骤操作：

1. 在 **Resource imports** 面板中打开 **Platform SDK** 选项卡。 <br><br>
    <br><br>
2. 要导入新的语言模型，请选择右上角的 **添加 > 模型**。此时会打开一个窗口，您可以在其中查看 Palantir 提供的可用模型和已注册模型。 <br><br>
    <br><br>
3. 选择要导入的模型，然后选择 **确认选择**。此时会打开一个配置对话框，您可以在其中为每个选定的模型配置别名。点击别名旁边的铅笔图标即可进行编辑，也可以保留默认值。别名键在仓库内必须唯一。 <br><br>
    <br><br>
4. 导入的模型将显示在 **Resource imports** 侧边面板的 **Platform SDK** 选项卡中。您可以点击别名旁边的铅笔图标，直接在页面中编辑任意别名。


## 在代码中使用模型别名

要在函数中使用模型别名，请导入别名工具，并通过名称引用该别名。别名会解析为模型 RID，您可以将该 RID 传递给模型客户端：

```typescript tab="TypeScript v2"
import { Aliases } from "@osdk/functions";

const modelRid = Aliases.model("gpt5Nano").rid;
```

```python tab="Python"
from functions.aliases import model

model_rid = model("gpt5Nano").rid
```

有关使用别名调用语言模型的完整示例，请参阅 [编写使用语言模型的函数](/docs/foundry/functions/language-models-python-tsv2/#write-a-function-that-uses-a-language-model)。

:::callout{theme="warning"}
模型别名可用于添加到 Marketplace 产品的函数中，但安装期间无法重新映射。如果别名引用的模型在目标环境中不可用，函数运行时会因无法解析该别名而失败。
:::

## 相关内容

您还可以为配置参数、功能开关或环境特定设置等字符串值定义[自定义别名](/docs/foundry/functions/custom-aliases/)。自定义别名会显示在 **Platform SDK** 选项卡中，并使函数具备跨环境可移植性。
