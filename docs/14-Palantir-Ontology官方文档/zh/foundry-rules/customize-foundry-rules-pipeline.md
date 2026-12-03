<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/customize-foundry-rules-pipeline/
  原文标题: Documentation | Settings & customization > Customize Foundry Rules pipeline
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 自定义 Foundry 规则数据管道

:::callout{theme="warning"}
自定义 Foundry 规则数据管道是一项高级功能，仅面向经验丰富的 Foundry 数据管道开发人员。此项自定义可能会增加工作流管理员的实施和维护负担。
:::

Foundry 规则开箱即用，不要求用户编写任何数据管道逻辑。然而，某些使用场景需要自定义 Foundry 规则数据管道，才能实现原本无法实现的结果。

## 使用场景

自定义 Foundry 规则数据管道可以带来多项潜在优势，包括：

* 对不同规则子集的运行方式和运行时机进行精细控制。
* 在运行规则逻辑之前对 Foundry 规则输入进行预处理。
* 在[增量转换](/docs/foundry/transforms-python/incremental-overview/)]中运行 Foundry 规则。这要求规则逻辑与增量数据兼容。

Foundry 规则输出的后处理（例如添加列）可以通过专用的下游转换来完成。我们不建议仅为了对 Foundry 规则输出进行后处理而自定义 Foundry 规则数据管道。

## 说明

:::callout{theme="neutral"}
流式工作流目前不支持自定义数据管道。
:::

您可以按照以下说明部署自己的自定义 Foundry 规则数据管道：启用自管理转换、选择自定义转换存储库、保存 Foundry 规则工作流，然后生成 Foundry 规则数据管道代码并将其保存到所选存储库。

1. 点击齿轮图标以打开高级设置菜单。


2. 启用 **启用自管理转换** 选项。


3. 在 **转换配置** 部分，点击 **使用自定义转换存储库**。您可以 **部署新存储库**（推荐），也可以选择 **选择现有存储库** 来查找并选择所需的存储库。


4. 保存 Foundry 规则工作流。

5. 点击 **生成**，然后点击 **复制**，以生成并复制 Foundry 规则数据管道代码。


6. 如果您此前选择了现有存储库，请创建一个名为 `FoundryRulesTransform` 的文件，将其放在 `rules.transforms` 目录中，然后粘贴复制的代码。如果您在步骤 3 中选择了新部署的存储库，请找到“FoundryRulesTransform”并粘贴代码。
