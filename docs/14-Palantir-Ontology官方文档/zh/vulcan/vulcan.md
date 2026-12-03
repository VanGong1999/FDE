<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/vulcan/
  原文标题: Documentation | Vulcan > Overview
  所属栏目: vulcan
  抓取时间: 2026-12-02
-->
# Vulcan

**Vulcan** 是一款 3D 渲染应用程序，可在 Palantir 平台中显示计算机辅助设计（CAD）模型、工程图纸和点云。

使用 Vulcan，您可以：

* 在 [Palantir 本体（Ontology）](/docs/foundry/ontology/overview/) 中查看以 CAD 对象形式存储的 CAD 模型。有关 Vulcan 所需的对象类型和属性，请参阅[架构参考](/docs/foundry/vulcan/schema-reference/)]。
* 对模型的各个部分添加标注、进行测量、剖切和重新着色。请参阅[工具](/docs/foundry/vulcan/tool-overview/)]。
* 将 3D 视口嵌入 Workshop 模块。请参阅[在 Workshop 模块中嵌入 Vulcan](/docs/foundry/vulcan/widget/)]。

从 Vulcan 保存的标注、测量结果和剖切平面都是本体对象，因此它们可以驱动 Palantir 平台中的其他工作流，例如告警和仪表板。


*此截图使用示意性数据。*

## 入门指南

Vulcan 可渲染以 [本体](/docs/foundry/ontology/overview/) 中 CAD 对象形式存储的 3D 模型。[CAD 对象](/docs/foundry/vulcan/schema-reference/#cad-object)是一种本体对象，其媒体引用属性携带 `vulcan:cad_media_reference` 类型类。该属性保存指向模型文件的媒体引用。

若要在[本体管理器](/docs/foundry/ontology-manager/overview/)]中配置类型类，请执行以下操作：

1. 选择您的 CAD 对象类型，然后选择保存模型媒体引用的属性。
2. 在该属性的 **Interaction** 选项卡下，在 **Type classes** 下选择 **Add new type class**。
3. 将命名空间（`kind`）设置为 `vulcan`，将名称（`name`）设置为 `cad_media_reference`，如下所示。


在独立应用程序中，选择 **Add to scene**，然后选择一个 CAD 对象。重复此过程即可向场景中添加更多模型。

在 Vulcan 组件中，由组件配置决定加载哪些模型。请参阅[选择 CAD 对象](/docs/foundry/vulcan/widget/#choose-a-cad-object)]。

### 支持的模型格式

Vulcan 可渲染三类几何数据：以三角形近似呈现各部件表面的网格模型；2D 工程图纸；以及点云。您可以将 CAD 对象的媒体引用属性（携带 `vulcan:cad_media_reference` 类型类的属性）指向以下任一格式的文件，无需进行转换：

* 网格格式：`GLB`、`GLTF`、`STL`、`OBJ`、`PLY`、`3MF`
* 工程图纸：`DXF`
* 点云：`LAS`、`LAZ`
