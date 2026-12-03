<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/deploy-workflow/
  原文标题: Documentation | Deploy > Deploy workflow
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 部署工作流

您可以在规则应用程序中部署新的 Foundry 规则工作流。通过该应用程序，生成工作流所需的[对象](/docs/foundry/foundry-rules/object-model/)和操作。

1. **部署新的规则工作流：** 在侧边栏中找到并选择 Foundry 规则应用程序，然后选择**基于规则的数据管道**。 <br><br>
    <br><br>

2. **提供配置：** 应用程序将为您创建一个新项目，其中包含相关的底层数据集、Foundry 规则工作流和 Workshop 应用程序资源。 <br><br>
    <br><br>

   * 选择相关的[空间](/docs/foundry/security/orgs-and-spaces/)。
   * 选择相关的[本体](/docs/foundry/ontology/overview/)。如果有多个本体，请选择包含您希望为其定义规则的所有对象类型的本体。
   * 规则编辑器组用于设置操作的提交条件。该组中的用户可以创建添加、编辑和删除规则的提案，也可以审批提案。此配置用作初始设置，因为您稍后可以在规则操作上配置提交条件。如需更改操作类型的提交条件，请参阅[常见问题](#faq)。

3. **部署：** 填写完所有字段后，选择**部署**。部署过程将在后台进行，大约需要两到三分钟，在此期间您可以安全地离开该页面。待处理和已完成的安装可以在主页的**待处理安装**或**现有规则工作流**下找到。所有工作流的默认名称均为 "Foundry 规则工作流"，现有工作流列表中还会显示时间戳。您可以通过重命名项目文件夹中的相应资源来重命名工作流。 <br><br>
    <br><br>

完成上述步骤后，进一步了解如何[配置工作流](/docs/foundry/foundry-rules/configure-workflow/)。

## 常见问题

### 如何更改操作类型的提交条件？

要更新操作类型的提交条件，请导航到 Workshop 应用程序，选择**编辑**。然后，查看右侧的规则编辑器配置面板，如下所示。


然后，将鼠标悬停在 **Create add proposal action** 的 "创建添加规则的提案" 下拉选项所在行的 "i" 图标上。

在弹出的窗口中，选择**查看操作配置**。


在此处，您可以更改[提交条件](/docs/foundry/action-types/submission-criteria/)。
