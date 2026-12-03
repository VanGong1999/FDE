<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/configure-rule-actions/
  原文标题: Documentation | Legacy Foundry Rules setup (Taurus) > Configure rule Actions
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 配置规则操作

:::callout{theme="warning"}
在 2022 年 7 月之前，Foundry 规则（以前称为 Taurus）使用 Foundry 操作作为规则输出。只有在您于 2022 年 7 月之前部署过 Foundry 规则时，本节才适用。
:::

规则操作是 Foundry 规则中用于在规则输出上强制执行输出模式的一种方式。通过将 Foundry 操作作为指定列名和类型的机制，即可实现这一点。规则操作是将在 Foundry 规则中使用的 Foundry 操作。


上方截图中的操作仅[在转换中使用](/docs/foundry/foundry-rules/configure-transforms-pipeline/#rule-action-datasets)，不会单独运行。将该操作（上方截图中的 **1**）配置为不包含任何操作规则非常方便，这样即使运行该操作，也不会产生任何效果。

操作的参数会向 Foundry 规则 Workshop（低代码应用构建器）应用中的最终用户呈现，并可用于与规则逻辑输出的列建立映射（上方截图中的 **2**）。

* 参数类型将用于强制执行正确的列类型。例如，如果使用日期类型参数，则只有日期类型和时间戳类型的列可与此参数建立映射。此外，如果参数 ID 与规则中的列名或对象属性 ID 匹配，则将使用该列/属性预填参数。
* 任何标记为必填的参数，在 Foundry 规则 Workshop 应用中也将设为必填。同样，可选参数可以留空且不映射任何列，这等同于向该参数提供 `null` 值。
* 参数名称将用作 Foundry 规则 Workshop 应用中的标签，参数 ID 将用作[转换生成的相应数据集中的列名](/docs/foundry/foundry-rules/configure-transforms-pipeline/#rule-action-datasets)。
* 除参数 ID 外，输出数据集还将包含一个 `taurus_rule_id` 列，用于指示该行来源规则的规则 ID。

定义**提交条件**（**3**）是保存操作的必要条件。规则操作最常见的提交条件是检查**当前用户**是否属于具有编辑 Foundry 规则工作流权限的用户组。在 Foundry 规则应用中编辑规则时，将应用此验证。
