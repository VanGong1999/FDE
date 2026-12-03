<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/ai-fde/admin-configuration/
  原文标题: Documentation | AI FDE > Admin configuration
  所属栏目: ai-fde
  抓取时间: 2026-12-02
-->
# 管理配置

使用 [Control Panel](/docs/foundry/administration/control-panel/) 中的 AI FDE 扩展，为您的租户（Palantir 实例）配置设置。选择要配置的租户（Palantir 实例），然后打开 **AI FDE**。

## 提升的技能

将 [AIP 技能](/docs/foundry/ai-fde/aip-skills/) 提升后，即可默认在新的会话中为租户（Palantir 实例）内的所有 AI FDE 用户或选定用户组的成员启用该技能。技能提升有助于用户应用共享指导，例如团队规范或常见工作流的说明。

用户可以在 [其技能集](/docs/foundry/ai-fde/aip-skills/#manage-your-skill-set) 或当前会话中禁用已提升的技能。用户的选择优先于租户（Palantir 实例）的默认设置。

要配置技能提升：

1. 在 **提升的技能** 选项卡中，选择 **添加提升的技能**，然后选择一个现有技能。
2. 在技能详情面板中，打开 **组** 选项卡，然后选择 **所有 AI FDE 用户** 或 **选定组**。如果选择 **选定组**，请至少选择一个组。
3. 保存更改。


当用户属于任一选定组时，即可使用面向该组的技能提升。技能提升不会改变该技能的访问权限。用户必须单独拥有查看该技能资源的权限。

技能提供的是说明，而不是额外权限。遵循已提升的技能时，AI FDE 仍须遵守[用户现有的数据与操作权限](/docs/foundry/ai-fde/security-and-governance/#scoped-to-your-permissions)。
