<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vertex/media-layers/
  原文标题: Documentation | Graphs > Media layers and image annotations
  所属栏目: vertex
  抓取时间: 2026-12-02
-->
# 媒体图层与图像注释

Vertex 中的媒体图层允许您在地图或图像上可视化和注释对象，从而实现空间分析并加深对数据的上下文理解。您可以将对象添加为叠加层，根据属性对其进行过滤，并创建交互式注释。

本节文档使用[来自 Wikimedia Commons 的公共领域图像 ↗](https://commons.wikimedia.org/wiki/File:%22B%22_Deck_and_%22C%22_Deck_Plans_-_General_Edwin_D._Patrick,_Suisun_Bay_Reserve_Fleet,_Benicia,_Solano_County,_CA_HAER_CA-344_\(sheet_6_of_8\).webp)作为示例，通过将示意图与 Vertex 中的对象叠加，在概念层面构建一艘二战时期的海军舰船。

完成此示例后，我们将获得一张 Vertex 中的交互式舰船示意图，其中包含显示在图像上的若干舱室注释。


## 配置

### Pipeline Builder 配置

要开始在 Vertex 中使用媒体，请确保至少有一个对象类型包含[媒体引用](/docs/foundry/media-sets-advanced-formats/media-overview/#media-references)。在本示例中，我们使用由图像媒体集创建的一个对象类型。此外，还有两个对象类型将用于在 Vertex 图中创建注释。

在下方的 Pipeline Builder 图中，`Wikipedia commons...`媒体集输出`[Ships] Ship diagram`对象类型。`Text - Ship annotations`数据集输出`[Ship] Text Annotations`对象类型。最后，`Ship annotations`数据集输出`[Ships] Annotation`对象类型。


选中后，您可以在预览面板中查看构成`Wikipedia commons...`媒体集的各个 PNG 图像。


选择`[Ships] Ship diagram`对象类型后，可以预览图像媒体引用和 RID。


双击同一节点后，可以查看从源数据集列派生而来的`[Ships] Ship diagram`对象类型属性。


我们可以选择`[Ships] Annotation`对象类型来预览源数据集，其中包含`annotation`、`coordinates`和`hexcolor`列。


双击同一节点将显示从源数据集列派生而来的`[Ships] Annotation`对象类型属性。


我们使用`File Name`[外键属性](/docs/foundry/object-link-types/create-link-type/#foreign-key-relationship-type)，将`Annotation`和`Text annotation`对象类型链接到其关联的`Ship diagram`对象类型。


现在我们已经了解了基于媒体的对象类型与注释对象类型之间的关系，可以继续在本体管理器中进行配置，为这些对象类型在 Vertex 图中使用时设置默认行为。

### 本体管理器配置

在 Ontology Manager 中，导航至你的基于媒体的对象类型。在 **Capabilities** 选项卡中，选择要用作媒体图层默认图像的图像引用。从 **Image reference property** 下拉菜单中选择一个选项。


现在，我们可以配置 `Annotation` 对象类型，以定义其在 Vertex 中使用时的行为。


在概览页面中，可以查看我们为 `Annotation` 对象类型创建的两个[操作类型](/docs/foundry/action-types/overview/)]：`Create [Ships] Annotation` 和 `Edit annotation coordinates`。我们可以在 Vertex 图中使用这些操作类型来创建或编辑图像注释。


选择操作类型以查看其概览页面。例如，可以看到 `Create [Ships] Annotation` 操作类型设置为运行时使用 `Annotation name`、`Coordinates`、`Hexcolor` 和 `File Name` 属性。


你可以配置默认使用对象类型的哪个属性作为图像注释的像素空间边界框坐标。在同一个 **Capabilities** 选项卡中，从 **Image annotation coordinate property** 下拉菜单提供的属性中进行选择。在本例中，我们选择 `Coordinates` 属性。


## 将对象添加为媒体图层

在 Ontology Manager 中确认配置后，可以将对象添加到 Vertex 图。选择 **+ Add object** 以打开对象搜索界面。


你可以按名称、类型或其他标识属性进行搜索。也可以使用下拉菜单筛选出仅包含媒体引用的对象类型。


在对话框右下角，使用下拉菜单指定将对象添加到 Vertex 的方式。**Object** 是默认选项，它会将对象添加到图中，并显示其已配置的 Ontology Manager 对象类型图标和颜色。选择 **Object with media** 选项可添加对象并查看对象上的注释。


选择所有希望添加到 Vertex 的对象后，选择 **Add all** 或 **+ Add selected**，将其添加到图中；这些对象将显示为媒体图层。


## 设置媒体图层样式并浏览

除非[已在 Ontology Manager 中进行其他配置](#ontology-manager-configuration)，媒体图层默认将使用第一个媒体引用来显示对象。不过，你也可以通过左侧 **Layers** 面板中的图标样式选项，自定义媒体图层对象的外观。如果要显示的对象包含多个媒体引用，可以选择要使用的媒体引用。


右键单击图，使用 Search Around 功能浏览相关对象，并通过关联数据扩展媒体图层可视化。


如果您尚未在 Ontology Manager 中为对象[配置图像注释坐标属性](#ontology-manager-configuration)]，也可以使用样式选项选择用于图像注释像素空间边界框坐标的属性。


选择媒体图层中的对象以查看并交互其属性。选择操作会突出显示所选对象，并显示相关信息。


使用注释图层样式菜单设置注释样式，包括填充颜色和轮廓颜色。



## 创建图像注释

注释允许您标记媒体图层中的特定区域或要素。要创建新注释，请右键单击媒体图层对象以打开上下文菜单，然后选择**创建注释**。


直接在图像上绘制注释，通过拖动来定义形状。绘制完成后，您可以调整注释的大小并移动注释。


如果您配置了用于为媒体所关联对象类型的对象创建注释的操作类型，您将在下拉菜单中看到运行这些操作的选项。在我们的示例中，可以看到 `Create [Ships] Annotation` 和 `Create [Ships] Text annotation`。


选择要运行的操作类型，然后填写表单，为新的注释对象命名。请注意，注释的坐标将用作新对象的边界框坐标；具体取决于您如何为对象类型配置操作。


现在，您可以在图形的媒体图层中查看带有相关注释的对象。


## 修改现有注释

要修改现有注释，请找到并选择要编辑的对象。在本示例中，我们处理的是之前已注释的 `Linen locker` 对象。


当您移动或调整注释大小时，能够修改该对象类型的操作类型会显示在注释下方。在我们的示例中，可以运行 `Edit annotation coordinates` 操作类型来更新注释的新位置。


使用编辑表单更新对象的像素空间边界框坐标，这些坐标会根据我们刚刚绘制的形状自动填充。


完成更改后，请检查更新后的对象，确保修改已正确应用。编辑后的注释将在媒体图层中反映这些更改。
