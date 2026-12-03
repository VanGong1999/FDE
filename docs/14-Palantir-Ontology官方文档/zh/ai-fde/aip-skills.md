<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ai-fde/aip-skills/
  原文标题: Documentation | AI FDE > AIP skills
  所属栏目: ai-fde
  抓取时间: 2026-12-02
-->
# AIP 技能

AIP 技能将您团队的知识和工作流程转化为 AI FDE（AI 前置部署工程师）可复用的上下文和指令。将项目特定的指导信息、团队约定和用例上下文记录在技能中，然后共享该技能，让其他人可以在自己的会话中应用相同的专业知识。

每个技能都有一个名称、一个关于何时使用该技能的说明，以及一个包含指令的 Markdown 正文。AI FDE 会使用说明来判断已启用的技能是否与当前任务相关，并根据需要加载其指令。

管理员可以为某个租户（Palantir 实例）中的所有 AI FDE 用户或选定组配置技能推广。有关控制面板工作流，请参阅[管理员配置](/docs/foundry/ai-fde/admin-configuration/)。

## 创建技能

从 AI FDE 创建技能：

1. 在输入字段上方的功能区中打开 **AIP 技能**，然后选择 **添加技能**。

2. 选择 **创建新技能**。

3. 配置以下字段：

   | 字段 | 用途 |
   | --- | --- |
   | **名称** | AI FDE 如何识别该技能。例如，`build-standard-pipeline`。 |
   | **说明** | 告知 AI FDE 何时加载该技能。例如，`Always use this skill before creating or modifying a pipeline to apply the team's naming and validation conventions.` |
   | **技能正文** | 要遵循的指令，使用 Markdown 编写。 |

4. 选择 **保存为**，为资源选择名称和文件夹，然后选择 **保存**。

要与团队共享技能，请将其保存在团队可以访问的项目或文件夹中。与其他 Foundry 资源一样，技能会继承其保存所在项目或文件夹的权限。

## 配置和使用技能

添加并启用技能，使其在当前会话中可供 AI FDE 使用：

1. 在输入字段上方打开 **AIP 技能**，选择 **添加技能**，然后选择要添加到会话中的技能。
2. 确保该技能在 **AIP 技能**菜单中已启用。
3. 启用 **加载技能**[能力](/docs/foundry/ai-fde/modes-and-capabilities/#capabilities)，以便 AI FDE 加载技能指令。


通过此菜单添加的技能会显示在 **本次会话**下，并且仅适用于当前会话。将它们添加到[您的技能集](#manage-your-skill-set)，以便在未来会话中使用。

AI FDE 只能自动加载当前会话中已启用的技能。禁用技能会阻止其自动加载，但已经加载的指令仍会保留在对话中。对于每个已启用的技能，AI FDE 会使用其说明来判断该技能何时适用于您的请求。

### 管理您的技能集

您的技能集是一个个人技能集合，其中保存了可在多个会话中重复使用的技能。您启动的每个新 AI FDE 会话都会包含这些技能，并根据您保存的设置决定是否启用。

要管理您的技能集，请打开 **AIP 技能**菜单，并选择 **技能集**旁边的设置图标（**管理技能集**）。添加您希望默认可用的技能，并为每个技能打开或关闭。

选择 **保存**前，请检查默认已选中的 **应用到当前会话**。保持选中此项，将使用更新后的技能集替换当前会话的技能配置，包括启用哪些技能。除非您已将仅限会话的技能添加到技能集中，否则这会从配置中移除这些技能。取消选中此复选框，则可以保存供未来会话使用的默认设置，而不会更改当前会话。


## 常见问题

如果技能未按预期运行，请使用以下检查方法。

### 为什么我的技能没有被加载？

确认 **Load skills** 能力已启用，并且该技能已在当前会话中启用。然后查看技能的 **Description** 字段，AI FDE（AI 前置部署工程师）会根据该字段判断技能是否适用于你的请求。请描述 AI FDE 应在哪些具体任务和场景中使用该技能。例如，使用 `Always use this skill before creating or modifying a pipeline to apply the team's naming and validation conventions.` 而不是 `Pipeline helper`。

### 为什么我的技能在新会话中消失了？

在 **This session** 下添加的技能仅适用于该会话。将技能添加到[你的技能集](#manage-your-skill-set)，以使其在所有后续会话中可用。
