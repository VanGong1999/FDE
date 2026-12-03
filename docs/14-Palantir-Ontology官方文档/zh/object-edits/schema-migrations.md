<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-edits/schema-migrations/
  原文标题: Documentation | Object edits and materializations > Manage schema changes
  所属栏目: object-edits
  抓取时间: 2026-12-02
-->
# 管理架构更改

## 更改对象类型架构

基于 Foundry 本体构建的工作流和应用程序应随组织需求的变化而演进；在某些情况下，这种演进可能需要以必须在其他位置进行额外更改的方式更新对象类型的架构（“破坏性更改”）。架构破坏性更改的示例包括更改现有属性的数据类型、更改对象类型的后端数据源，或更改对象类型的主键。有关破坏性架构更改的[完整列表](#list-of-breaking-schema-changes)]，请参阅下文。

在 Object Storage v1 (Phonograph) 中，用户界面会尽量避免此类架构更改，尤其是在对象类型已接收用户编辑时。这是因为无法在 OSv1 中迁移此类用户编辑；因此，除非能够执行耗时且复杂的手动干预，否则破坏性更改将导致现有用户编辑丢失。

Object Storage v2 取消了对架构更改的这一限制，以便灵活、迭代地构建工作流。为此，OSv2 提供了架构迁移框架及一份预定义迁移列表，可在发生破坏性架构更改后将其应用于现有用户编辑。本体管理器会自动检测破坏性架构更改，并引导用户从预定义列表中选择迁移选项。有关[支持的迁移完整列表](#list-of-supported-schema-migrations-in-osv2)]，请参阅下文。

### 工作流示例

在此示例工作流中，用户从已有用户编辑的对象类型中删除 `Description` 属性。本体管理器会自动将其识别为破坏性架构更改，并显示必须进行迁移的警告，如下方截图所示。


除了显示警告外，当用户希望将更改保存到本体时，本体管理器还会在**检查更改**界面中显示**迁移**选项卡。在用户为破坏性更改定义迁移之前，本体管理器会阻止用户保存更改，从而防止该更改破坏其他工作流。

当用户导航至**迁移**选项卡时，本体管理器会根据破坏性更改的类型显示可用的迁移选项，如下所示。


一旦用户在本体管理器中指定并保存架构更改，后端就会为该对象类型创建一个新的架构版本，并编排相应的[替代 Funnel 批处理数据管道](/docs/foundry/object-indexing/funnel-batch-pipelines/#funnel-batch-pipelines)]来更新对象类型的索引。替代数据管道完成且新版本被声明为已[由对象数据库完全加载](/docs/foundry/object-indexing/funnel-batch-pipelines/#hydration)]后，新的对象类型版本即可通过 Object Set Service (OSS) 和其他本体 API 使用方进行查询。

## 破坏性架构更改列表

本体中的以下更改被视为破坏性架构更改：

* 更改对象类型的输入数据源
* 更改对象类型的主键
* 更改属性的数据类型
* 更改已接收用户编辑的属性 ID
* 删除已接收用户编辑的属性
* 删除已接收用户编辑的结构体字段
* 更改结构体字段的数据类型

## 非破坏性架构更改列表

本体中的以下更改**不**被视为破坏性架构更改：

* 更改已接受用户编辑的属性的显示名称、标题键、渲染提示、类型类或可见性
* 删除属性，或对从未接受用户编辑的属性进行架构更改
* 删除结构体字段，或对从未接受用户编辑的结构体字段进行架构更改

## OSv2 中支持的架构迁移列表

以下是 Object Storage v2 目前支持的所有架构迁移。

* **删除所有属性编辑：** 此迁移指令会删除对象类型中特定属性的所有现有用户编辑。对象类型中其他属性的用户编辑不受影响。删除对象类型中的某个属性且没有新属性作为替代项时，通常使用此指令。

* **删除所有结构体字段编辑：** 此迁移指令会删除对象类型的结构体属性内特定结构体字段的所有现有用户编辑。同一结构体属性中其他结构体字段的用户编辑不受影响。删除结构体属性中的某个结构体字段且没有新的替代结构体字段时，通常使用此指令。

* **删除所有编辑：** 此迁移指令会删除对象类型中所有属性的所有现有用户编辑。运行此迁移后，对象类型中所有对象的状态都会重置为输入数据源中的数据。要执行此迁移，请转到对象类型的 **数据源** 选项卡，然后选择 **编辑** 部分中的 **删除编辑**。

* **移动编辑：** 此迁移指令会移动特定属性或整个对象类型上的所有现有用户编辑。通常在以下两种情况下使用此指令：
  * 重命名或删除现有属性，并以新属性替代时，或
  * 使用另一个数据源替换对象类型的输入数据源时。

* **移动结构体字段编辑：** 此迁移指令会将特定结构体字段上的所有现有用户编辑移动到另一个结构体字段。删除现有结构体字段并以新结构体字段替代时，通常使用此指令。

* **将属性转换为新类型：** 此迁移指令会将特定属性的现有用户编辑的数据类型转换为该属性的新数据类型。支持的数据类型转换如下：
  * Attachment → String
  * Boolean → String
  * Date → String
  * Double → Integer
  * Double → Long
  * Double → String
  * Geopoint → String
  * Geoshape → String
  * Integer → Long
  * Integer → Double
  * Integer → String
  * Long → Integer
  * Long → Double
  * Long → String
  * Mandatory marking → String
  * String → Integer
  * String → Long
  * String → Double
  * String → Boolean
  * String → Date
  * String → Timestamp
  * String → Geopoint
  * String → Geoshape
  * Timestamp → String

* **将结构体字段转换为新类型：** 此迁移指令会将特定结构体字段的现有用户编辑的数据类型转换为该结构体字段的新数据类型。支持的数据类型转换如下：
  * Boolean → String
  * Date → String
  * Double → Integer
  * Double → Long
  * Double → String
  * Geopoint → String
  * Integer → Long
  * Integer → Double
  * Integer → String
  * Long → Integer
  * Long → Double
  * Long → String
  * String → Integer
  * String → Long
  * String → Double
  * String → Boolean
  * String → Date
  * String → Timestamp
  * String → Geopoint
  * Timestamp → String

* **回填值：** 此迁移指令会为通过用户编辑创建的对象设置属性值，但仅在该属性未设置时才会执行。现有值不会被覆盖，包括显式设置为 `null` 的值。向对象类型添加属性后，需要为通过用户编辑创建的现有对象分配默认值时，通常使用此指令。

<source>
* **回退迁移：** 此迁移指令用于回退之前已应用的架构迁移。通常，当通过本体管理器中的 **历史记录** 部分回退已保存的本体更改时，会使用此指令。
  * 要回退迁移，请进入目标本体在本体管理器中的 **历史记录** 部分，展开历史事件中的 **迁移** 部分，打开迁移事件的 **...** 菜单，然后选择 **回退**。回退迁移后，在本体管理器中保存所做的修改。


:::callout{theme="warning"}
一次最多只能应用 500 个架构迁移。如果架构更改数量超过此限制，则必须分批执行迁移。 <br><br>
当前的架构迁移框架不支持对对象类型的主键属性应用迁移指令。
:::

* **从失败的架构迁移中恢复：** 当架构迁移未能完成时，**数据源** 选项卡中替换数据管道上方的错误消息会提供相关信息，帮助您从索引失败中恢复对象类型。如果从失败中恢复需要暂存额外的架构迁移，错误消息将显示 **修复架构迁移** 选项，用于暂存必要的迁移。

</source>
