<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-explorer/configure/
  原文标题: Documentation | Object Explorer > Configure Object Explorer
  所属栏目: object-explorer
  抓取时间: 2026-12-02
-->
# 配置对象浏览器

### 主页上可自定义的对象类型分组

若要创建组并将对象类型添加到该组，请前往本体管理器中该对象类型的[元数据组件](/docs/foundry/object-link-types/create-object-type/#add-metadata-for-a-new-object-type)。您必须拥有本体的编辑权限才能执行此操作。

如果配置了自定义分组，任何未归入任何分组的非隐藏对象类型都将被放置在页面底部名为“其他”的分组中。

### 从操作成功提示链接到对象视图

成功应用某项操作后，可以将成功提示（弹出确认消息）配置为显示一个超链接，指向已创建或已修改对象实例的对象视图。这样可以快速访问新建对象或已修改对象的对象视图。

若要以这种方式配置成功提示，您需要使用本体编辑器应用，在相关*创建对象*操作的 Primary Key 参数或相关*修改对象*操作的 Object Reference List 参数中添加新的类型类（见下方代码）。添加类型类需要具备本体编辑权限。

```yaml
kind: "actions"
name: "view_object_with_type:<OBJECT_TYPE_ID>"
```

以下示例展示了如何添加一个指向新建对象实例的对象视图的成功提示。

1. 本体操作“Create New Aircraft”使我们能够创建新的 Aircraft 对象实例。


2. 在弹出菜单中输入相关信息，然后选择“提交”。在本例中，将创建一个 Aircraft 对象实例，其 Id 为 `187`，Aircraft Registration 为 `Q-AHE`。


3. 由于我们已经在 Primary Key 参数上添加了上述类型类，成功提示将显示一个指向新建对象实例 `Q-AHE` 的超链接。点击该超链接将进入此对象实例的对象视图。


### 在对象浏览器中隐藏操作

根据[操作类型文档](/docs/foundry/action-types/use-actions/)，操作会自动显示在对象浏览器的三个位置。若要隐藏某个对象类型的操作，请使用本体编辑器应用，在 Object Reference List 参数中添加 `hubble-oe:hide-action` 类型类。您需要拥有编辑本体的权限才能执行此操作。


## 动态对象集合上的操作

:::callout{theme="warning"}
此功能仍处于开发阶段，未来可能会被弃用，且*不会*自动迁移。因此，使用此功能意味着您需要承担未来手动迁移操作的风险。如果您计划使用此特定功能，请先联系您的 Palantir 代表。
:::

在某些情况下，您可能希望将探索结果用作动态对象集合，而非静态对象集合。动态对象集合以所应用过滤条件的表示形式保存。因此，当新数据匹配（或不匹配）这些过滤条件时，对象集合将随之更新。

此功能最典型的用例是将动态对象集合的引用添加为对象实例的属性值。

以下示例展示了如何创建一项操作，使您能够根据飞机制造商序列号（MSNs），将一组动态的 `Aircraft` 对象分配给 `Airline` 对象。

1. 确保 `Airline` 对象类型具有 `String` 属性（在本例中为 `Aircraft Set`），您可以在该属性中将一组“Aircraft”对象的引用添加为值。为此属性启用值格式化，然后从下拉菜单中选择 **Resource RID**。这样，分配给该属性的对象集 RID 将显示为指向该对象集的链接，并可在对象浏览器中访问。


2. 现在，您可以创建该操作。在该操作上，为 `Airline` 对象类型的 `Aircraft Set` 属性添加 **Modify Object** 规则。


3. 在 `Aircraft Set` 参数上，添加以下类型类，其中 `<OBJECT_TYPE_ID>` 是对象类型的 ID。您希望该操作在探索视图中作为此对象类型的可选项显示（在本例中为 `Aircraft` 对象类型）。

```yaml
kind: "hubble-oe-object-set-rid"
name: <OBJECT_TYPE_ID>
```

4. 同样在 `Aircraft Set` 参数上，添加以下类型类，其中 `<RESOURCE_RID>` 是一个文件夹的 RID，该文件夹包含您希望授予动态对象集的相应权限。这些对象集未在 Project 中公开，且不可搜索——此 RID 仅用于指定已保存对象集应获得的权限。

```yaml
kind: "hubble-oe-security-rid"
name: <RESOURCE_RID>
```

5. 操作创建完成后，进入针对 `Aircraft` 对象的探索视图。例如，我们可能希望将所有 MSN 介于 5,025 到 5,050 之间的 `Aircraft` 分配给 Frontier Airlines。为此，将筛选结果缩小至这些对象，然后从操作下拉菜单中选择新创建的操作。


这会自动为当前探索视图创建一个动态对象集，并将其分配给从下拉菜单中选择的 `Airline` 对象上的 `Aircraft Set` 属性。


6. 现在，一组 MSN 介于 5,025 到 5,050 之间的 `Aircraft` 对象的链接将出现在“Frontier Airlines Inc.”对象的 `Aircraft Set` 属性中。如果向本体中添加了任何 MSN 位于此范围内的新 `Aircraft`，或者从本体中删除了当前集合中的任何 `Aircraft`，该集合都会自动更新。


7. 通过访问“Frontier Airlines Inc.”的对象视图，可以使用 Linked Objects Exploration 小组件查看此动态对象集的内容：


配置此小组件时，将 `Initial Exploration` 设置为 **From Object Set RID Property**，并将 `Object Set RID Property` 设置为 **Aircraft Set**。


### 默认布局管理用户

属于 `hubble-exploration-admins` multipass 组，或在 Control Panel 中拥有 `Object Exploration Admin` 应用权限的用户，可以重命名、删除或保存对象类型的默认布局。该布局包括对结果表配置所做的任何更改。如果你是管理员用户，并希望将某个布局设为所有用户的默认布局，请在保存布局时，在 **Set as default layout** 下勾选 **For all users** 复选框，如下图所示。
