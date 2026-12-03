<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/author-and-run-a-rule/
  原文标题: Documentation | Deploy > Author and run a rule
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 编写并运行规则

以下步骤将引导你完成在 Workshop（低代码应用构建器）应用中编写并运行规则的流程。

1. **查找 Workshop 规则应用：**在工作流配置界面中，选择相应文件夹，然后选择 Workshop 应用。 <br><br>
    <br><br>
    <br><br>

2. **编写规则：**在上一步创建的 Workshop 应用中，点击 **创建新项** 按钮，开始创建规则。
   * (a) 在规则顶部的表单中填写名称、描述和其他信息。
   * (b) 编写希望规则执行的逻辑。例如，这可以是一个简单的过滤。
   * (c) 点击 **提交更改**，为这条新规则创建提案。 <br><br>
      <br><br>

3. **批准提案：**在 Workshop 应用的 **提案** 选项卡中，选择左侧新建的提案。
   * 选择 **批准**，将其激活为规则。 <br><br>
      <br><br>

4. **构建规则回写数据集和规则输出数据集：**前往在[配置工作流](/docs/foundry/foundry-rules/configure-workflow/)时创建的输出数据集。规则回写数据集是规则对象类型的[回写数据集或物化](/docs/foundry/object-edits/materializations/#comparison-of-writeback-datasets-and-materialized-datasets)，其中包含[转换数据管道](/docs/foundry/foundry-rules/foundry-rules-workflow-configuration/#rule-execution)应用于工作流输入的规则。
   * 选择 **操作**，然后选择 **浏览数据血缘**，以查看输入数据集。 <br><br>
      <br><br>

   * 同时选中规则回写数据集 (d) 和输出数据集 (e)。

   * 选中两个数据集后，右键单击并选择 **构建**。 <br><br>
      <br><br>

   * 构建完成后，输出数据集将包含新规则的结果。日后，可以将这两个数据集置于[调度计划](/docs/foundry/data-lineage/manage-schedules/)中，以保持输出为最新状态。
