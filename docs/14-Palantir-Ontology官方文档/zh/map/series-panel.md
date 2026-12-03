<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/map/series-panel/
  原文标题: Documentation | Time > Series panel [Planned deprecation]
  所属栏目: map
  抓取时间: 2026-12-02
-->
# 系列面板 \[计划弃用\]

:::callout{theme="warning" title="计划弃用"}
地图中的系列面板正处于[计划弃用](/docs/foundry/platform-overview/development-life-cycle/)开发阶段，并将在 January 31, 2026 之后不可用。请使用[时间线](/docs/foundry/map/timeline/#time-series-beta)查看基于时间的数据，并在地图中进一步检查基于时间的对象属性。 <br><br>
如对地图的时间线功能有疑问，或在迁移工作流时需要额外帮助，请联系 Palantir Support。
:::

您可以使用地图的 **系列** 面板，进一步检查与时间线所选时间点及时间窗口同步的[时间序列](/docs/foundry/map/time-series/)和[关联事件](/docs/foundry/map/events/#linked-events)。


## 时间序列

[时间序列](/docs/foundry/time-series/time-series-overview/)是随时间变化的测量值。

您可以使用以下方法将时间序列添加到系列面板：

* 右键单击对象并选择 **将系列添加到系列视图**，然后在 **将系列添加到系列面板** 菜单中选择一个系列。
* 选择一个对象，[打开 **选择** 面板](/docs/foundry/map/selection/#selection-panel)，然后进入 **系列** 选项卡。将鼠标悬停在某个系列行上方，点击出现的 **…** 图标，打开包含与所选时间序列相关的其他操作的菜单。然后选择 **添加到系列视图**。

<table>
  <tr>
    <th>右键单击以添加时间序列</th>
    <th>使用 <b>选择</b>面板添加时间序列</th>
  </tr>
  <tr>
  </tr>
</table>

将时间序列添加到 **系列** 面板后，地图底部会显示该系列随时间变化的可视化。您可以使用 **系列** 面板选择希望查看的时间点，以在时间维度上移动。此外，您可以滚动浏览已呈现的时间范围。
