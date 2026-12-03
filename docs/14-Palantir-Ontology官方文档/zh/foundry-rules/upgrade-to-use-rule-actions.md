<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/upgrade-to-use-rule-actions/
  原文标题: Documentation | Legacy Foundry Rules setup (Taurus) > Upgrade to use rule Actions
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 升级以使用规则操作

:::callout{theme="warning"}
以下步骤适用于旧版本的 Foundry 规则（此前称为 Taurus）。如果你刚开始部署 Foundry 规则，那么以下步骤并无必要，这些内容已包含在[默认设置](/docs/foundry/foundry-rules/deploy-foundry-rules/)之中。除非有人明确要求你参照本章节，否则你很可能不需要执行这些步骤。
:::

此前，Foundry 规则只支持将数据集[输入](/docs/foundry/foundry-rules/rule-logic/#inputs)到规则中，并没有[规则操作](/docs/foundry/foundry-rules/configure-rule-actions/)的概念。在对象上编写规则是一项可选功能，但我们强烈建议升级以使用**规则操作**，尤其是在你升级为使用对象时。

若要在 Foundry 规则中启用对象和规则操作，请按照以下步骤操作：

*所有截图均使用示意数据。*

1. **升级 Foundry 规则的转换库版本：** 确保 `tau-execution:tau-execution-core` 至少为 *`0.60.4` 版本，位置在项目级 `build.gradle` 文件中：
   * `compile "com.palantir.tau-execution:tau-execution-core:0.60.4"`
   * 如果找不到 `build.gradle` 文件，请在齿轮图标下的 **Files** 边栏中勾选 **Show hidden files and folders** 选项。

2. **更新逻辑版本：** 在 Foundry 规则的 Workshop 应用中使用编辑模式，导航至 **Rule Editor widget**，将 **Logic Version** 更改为 "V1"。更改此选择器不会产生破坏性影响，但改为 V1 后无法再改回 V0。不过，回到 V0 也不会带来任何好处。


3. **向 Workshop 应用中添加对象：** 在同一个 Workshop 应用中，将你希望在 Foundry 规则中可用的任意对象类型添加到 **Permitted object types** 对象集变量中。如上图所示，该变量应为由所有希望暴露的对象类型组成的并集对象集。

   * 如果你要从某个数据集切换到对应的对象，那么在所有现有规则都迁移为使用该对象之前，应让该数据集在 Foundry 规则中继续保持可用。不过，不必急于立即切换为使用对象，因为只要两者都已声明，该转换仍可继续正常运行。


4. **添加规则操作：** 在[本体管理器](/docs/foundry/ontology-manager/overview/)中创建合适的 Foundry 操作后，点击 **Add Rule actions**，将该操作添加到 Workshop 应用中。

   详细了解如何[配置](/docs/foundry/foundry-rules/configure-rule-actions/)规则操作。


   :::callout{theme="success"}
   将规则操作添加到 Workshop 配置后，现有规则在下一次被编辑时都需要你为其配置规则操作。不过，即使没有为每条规则都配置规则操作，旧的转换管道仍会继续运行。因此，迁移不会造成停机，你可以按照符合用户需求的节奏完成迁移。
   :::

5. **更新转换管道代码：** 更新转换管道最简单的方式，是在本体管理器中更新你现有的规则工作流模板实例，添加缺失的对象和操作。然后，部署更新后的转换以作为参考。部署该参考版本后，你可以[配置转换管道](/docs/foundry/foundry-rules/configure-transforms-pipeline/)，将这份新代码映射到你现有的工作流中。

:::callout{theme="warning"}
如上文所述，要使新的转换代码正常运行，所有规则都必须配置规则操作。因此，我们建议在分支上修改转换，并在合并这些转换更改之前进行测试。
:::
