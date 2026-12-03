<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-link-types/use-value-type/
  原文标题: Documentation | Value types > Use value types
  所属栏目: object-link-types
  抓取时间: 2026-12-02
-->
# 使用值类型

创建[值类型](/docs/foundry/object-link-types/create-value-type/)后，你可以在整个 Foundry 中将其用作数据类型或可复用的约束。支持的用例包括：

* 为对象类型属性分配值类型。
* 为共享属性分配值类型。
* 使用 `logical type cast` 表达式将值类型作为逻辑类型分配给 Pipeline Builder 数据管道属性，并在写入对象目标时在属性上选择该值类型。
* 约束操作参数所接受的值。

## 为属性分配值类型

要为属性分配值类型，请在配置属性时从下拉菜单中选择该值类型。


:::callout{theme="warning"}
如果将值类型应用于包含无法通过验证的属性值的对象属性，该对象类型将无法建立索引。你可以在本体管理器的对象类型运行状况中查看此类索引失败情况，并更正数据或更新值类型以解决问题。
:::

## 使用值类型约束操作参数

使用值类型约束，可以将可复用的验证规则应用于操作参数：

1. 在本体管理器中，打开操作类型并选择 **Parameters** 选项卡。
2. 选择要约束的参数。
3. 在 **Constraints** 卡片中，将 **Value type** 选择为约束类型。
4. 选择一个值类型。
5. 保存更改。

值类型选择器仅显示其[基类型](/docs/foundry/object-link-types/base-types/)与参数类型兼容的值类型。值类型约束适用于 `String`、`Integer`、`Long`、`Double`、`Decimal`、`Date` 和 `Timestamp` 参数，包括这些类型的列表参数。对于列表参数，选择一个 `Array` 值类型以约束整个列表。若要对列表中的每个项应用相同约束，请选择兼容的非数组值类型。值类型约束无法应用于 struct 参数或其字段。你可以在单个 struct 参数字段上[配置其他受支持的约束](/docs/foundry/action-types/actions-on-structs/#constraints-on-struct-parameter-fields)。

在操作验证和提交期间，参数值必须满足所选的值类型约束。如果验证失败，则无法提交操作，并会显示该值类型的 **Failure validation message**。对值类型的非破坏性更新会自动传播到操作类型。详细了解[值类型版本](/docs/foundry/object-link-types/value-types-versions/)。
