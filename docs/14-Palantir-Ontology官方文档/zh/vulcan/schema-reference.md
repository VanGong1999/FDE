<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vulcan/schema-reference/
  原文标题: Documentation | Vulcan > Schema reference
  所属栏目: vulcan
  抓取时间: 2026-12-02
-->
# 模式参考

Vulcan 要求租户中必须存在一组特定的本体对象类型、操作、链接类型和属性类型类。本页列出了 Vulcan 读取或写入的每一种类型类。

请先在[本体管理器](/docs/foundry/ontology-manager/overview/)中创建对象类型、操作和链接类型，然后将本页列出的类型类附加到其属性、操作参数和链接类型上。

:::callout{theme="warning" title="模式稳定性"}
随着 Vulcan 的发展，模式详细信息可能会发生变化。每次发布 Vulcan 后，请根据本页核验您的模式。
:::

类型类是附加到属性上的标签，用于告诉 Vulcan 该属性的用途。Vulcan 根据类型类查找属性，而不会根据属性名称查找，因此您可以按照自身的本体命名约定来命名属性。单个属性也可以附加多个类型类，从而同时供 Vulcan 和其他应用使用。

下列所有类型类均位于 `vulcan` 命名空间中——也就是说，其 `kind` 字段始终为 `"vulcan"`，仅 `name` 字段有所不同。

在下表中，**必需**表示配置的模式中必须存在相应的类型类。每类表还规定了额外要求：

* **对象属性：** 必需属性还必须在已存储的对象上具有值。
* **操作参数：** 操作必须公开一个具有所列类型类和数据类型的参数，以便 Vulcan 提供该参数的值。
* **链接类型：** 链接类型必须附加所列类型类，以便 Vulcan 对其进行遍历。

## 对象类型

Vulcan 读取和写入以下对象类型。每张表均列出 Vulcan 在相应对象类型的属性中查找的类型类。

### CAD 对象

表示 Vulcan 可以渲染的 3D 模型。模型几何数据以媒体引用的形式存储。

媒体引用属性必须附加 `vulcan:cad_media_reference` 类型类：`vulcan` 是命名空间（`kind`），`cad_media_reference` 是名称（`name`）。有关配置步骤，请参阅[入门](/docs/foundry/vulcan/overview/#getting-started)。

| 类型类（`name`） | 必需 | 数据类型 | 描述 |
| --------------------- | -------- | --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cad_media_reference` | 是 | 媒体引用 | CAD 模型文件。此属性接受[支持的模型格式](/docs/foundry/vulcan/overview/#supported-model-formats)中列出的任何格式。Vulcan 根据文件扩展名检测格式。 |
| `up_axis` | 否 | 字符串 | 模型的向上轴约定。可接受的值为 `X`、`Y` 和 `Z`。如果省略，Vulcan 将应用特定格式的默认值：`GLB` 和 `GLTF` 使用 `Y`，`Z`、`STL`、`OBJ`、`PLY`、`3MF`、`DXF`、`LAS` 和 `LAZ` 使用 `Z`。 |
| `model_unit` | 否 | 字符串 | 当文件未声明自身单位时，Vulcan 如何解释模型坐标。请为 `OBJ`、`STL`、`PLY`、`DXF`、`LAS` 和 `LAZ` 设置此属性，因为这些格式从不会声明单位。此属性对 `GLB`、`GLTF` 或 `3MF` 无效，因为 Vulcan 始终会读取这些格式所声明的单位。可接受的值为 `m`（或 `meter` / `metre`）和 `mm`（或 `millimeter` / `millimetre`）。Vulcan 会忽略任何其他值。 |

### 标注

表示附加到 CAD 模型某个部分的标注。标注将文本标签、3D 附着点以及有关创建者和意图的元数据结合在一起。

| 类型类（`name`）       | 是否必填 | 数据类型 | 描述                                                                        |
| ------------------------- | -------- | --------- | ---------------------------------------------------------------------------------- |
| `annotation_id`           | 是      | String    | 标注的唯一标识符。                                              |
| `annotation_title`        | 是      | String    | 与标注一同显示的简短标签。                                         |
| `annotation_content`      | 是      | String    | 较长的正文文本。                                                                  |
| `part_instance_id`        | 是      | String    | 标注所附加的零件实例的标识符。                |
| `annotation_attachment_x` | 是      | Double    | 附加点的 X 坐标，单位为模型单位。                              |
| `annotation_attachment_y` | 是      | Double    | 附加点的 Y 坐标，单位为模型单位。                              |
| `annotation_attachment_z` | 是      | Double    | 附加点的 Z 坐标，单位为模型单位。                              |
| `annotation_sphere_size`  | 是      | Double    | 标记半径，单位为模型单位。使用 `0` 渲染点标记。                     |
| `annotation_created_by`   | 是      | String    | 创建标注的用户标识符。                                 |
| `annotation_intent`       | 是      | String    | 标注标记的视觉意图。请参阅下方的[意图值](#intent-values)](#intent-values)。 |
| `annotation_timestamp`    | 是      | Timestamp | 标注的创建时间。                                                   |

#### 意图值

`annotation_intent` 属性接受以下字符串值之一。Vulcan 会将每个值渲染为不同的标记颜色，因此你可以使用用户一眼便能识别的方式编码严重程度或类别。Vulcon 不会对这些值强制实施语义含义，因此你可以根据工作流对其进行设置。

| 值     | 标记颜色                                        |
| --------- | --------------------------------------------------- |
| `none`    | 灰色                                                |
| `primary` | 蓝色（创建新标注时的默认值） |
| `success` | 绿色                                               |
| `warning` | 黄色                                              |
| `danger`  | 红色                                                 |

### 测量

表示在模型上的两个或多个点之间捕获的距离测量。

| 类型类（`name`）      | 是否必填 | 数据类型        | 描述                                                                                                                             |
| ------------------------ | -------- | ---------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `measurement_id`         | 是      | String           | 测量的唯一标识符。                                                                                                  |
| `measurement_points`     | 是      | 双精度数数组 | 定义测量的有序 3D 点坐标，序列化为扁平数字数组。请参阅下方的[点格式](#points-format)](#points-format)。 |
| `measurement_created_by` | 是      | String           | 创建测量的用户标识符。                                                                                     |
| `measurement_timestamp`  | 是      | Timestamp        | 测量的创建时间。                                                                                                       |

#### 点格式

测量点按照 `[x1, y1, z1, x2, y2, z2, ...]` 中的顺序，以扁平数字数组的形式进行序列化，并使用模型坐标系表示。因此，包含两个点的测量包含六个数字；包含三个点的测量包含九个数字。点被解释为有序折线——Vulcan 为一次测量报告的总距离，是连续点之间距离的总和。

### 剖切平面

表示穿过模型的横截面平面。

| 类型类（`name`）        | 必填 | 数据类型        | 描述                                                          |
| -------------------------- | -------- | ---------------- | -------------------------------------------------------------------- |
| `section_plane_id`         | 是      | String           | 剖切平面的唯一标识符。                             |
| `section_plane_position`   | 是      | Array of doubles | 严格按照 `[x, y, z]` 顺序排列的三个位置值。                  |
| `section_plane_quaternion` | 是      | Array of doubles | 严格按照 `[x, y, z, w]` 顺序排列的四个四元数值。              |
| `section_plane_created_by` | 是      | String           | 创建该剖切平面的用户的标识符。                |
| `section_plane_timestamp`  | 是      | Timestamp        | 剖切平面的创建时间。                                  |

## 操作类型

Vulcan 通过操作将注释、测量和剖切平面回写到本体。每个操作类型均由其携带的参数类型类集合来标识。

下面的表格仅列出 Vulcan 提供的参数。操作定义必须为所创建对象上的所有其他必填属性赋值：

* 对象 ID 和创建者属性，适用于全部三种操作。将创建者属性——`annotation_created_by`、`measurement_created_by` 或 `section_plane_created_by`——设置为提交该操作用户。
* 时间戳属性，适用于 **Create measurement** 和 **Create section plane** 操作。Vulcan 仅为 **Create annotation** 提供 `annotation_timestamp`。

其他操作参数不需要 Vulcan 类型类。在 [Workshop widget](/docs/foundry/vulcan/widget/#actions) 中配置操作时，可以为这些参数提供默认值，或将其公开为用户输入字段。

### Create annotation

| 参数类型类（`name`） | 必填 | 数据类型        | 描述                                                 |
| ----------------------------- | -------- | ---------------- | ----------------------------------------------------------- |
| `annotation_title`            | 是      | String           | 简短标签。                                                |
| `annotation_content`          | 是      | String           | 正文文本。                                                  |
| `part_instance_id`            | 是      | String           | 注释所附加到的零件实例。              |
| `annotation_attachment_x`     | 是      | Double           | 附加点的 X 坐标。                       |
| `annotation_attachment_y`     | 是      | Double           | 附加点的 Y 坐标。                       |
| `annotation_attachment_z`     | 是      | Double           | 附加点的 Z 坐标。                       |
| `annotation_sphere_size`      | 是      | Double           | 以模型单位表示的标记半径。对于点标记，使用 `0`。    |
| `annotation_intent`           | 是      | String           | 类别或严重程度。                                       |
| `annotation_timestamp`        | 是      | Timestamp        | 创建时间戳。                                         |
| `cad_object`                  | 是      | Object reference | 对注释所属 CAD 对象的引用。 |

### Create measurement

| 参数类型类别 (`name`) | 是否必填 | 数据类型        | 描述                                                                                 |
| ----------------------------- | -------- | ---------------- | ------------------------------------------------------------------------------------------- |
| `measurement_points`          | 是      | double 数组 | 采用 `[x1, y1, z1, x2, y2, z2, ...]` 格式的有序点坐标。                        |

### 创建剖面平面

| 参数类型类别 (`name`) | 是否必填 | 数据类型        | 描述                                             |
| ----------------------------- | -------- | ---------------- | ------------------------------------------------------- |
| `section_plane_position`      | 是      | double 数组 | 严格按 `[x, y, z]` 顺序排列的三个位置值。     |
| `section_plane_quaternion`    | 是      | double 数组 | 严格按 `[x, y, z, w]` 顺序排列的四个四元数值。 |

## 链接类型

| 类型类别 (`name`) | 是否必填 | 描述                                                                                               |
| ------------------- | -------- | --------------------------------------------------------------------------------------------------------- |
| `cad_object`        | 是      | 将标注与其父级 CAD 对象关联。 |
