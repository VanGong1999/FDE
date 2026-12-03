<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-explorer/pivot-linked/
  原文标题: Documentation | Analyze and compare > Pivot to explore linked objects
  所属栏目: object-explorer
  抓取时间: 2026-12-02
-->
# 切换视角以浏览关联对象

在浏览过程中，可以将当前浏览的主对象类型切换为任意关联对象类型。下面的具体示例展示了这一功能的用法。

如何找到未来 30 天内从美国东部大型机场出发的所有航班？

值得注意的是，可以从对 **Flights** 的浏览开始，并根据其关联机场的属性进行筛选 [筛选关联属性](/docs/foundry/object-explorer/explore-charts/#charts-on-linked-objects)。不过，解答此问题还有另一种方法：先从对 **Airports** 的浏览开始，然后将这些机场筛选为仅保留位于美国东部且拥有较多不同承运商的机场：


接下来，我们希望**切换视角**，转而查看关联的 **Departing Flights**。只需点击右下角“关联对象”部分中的此选项即可。操作后，当前浏览的主对象类型将变为 **Flights**，并且仅显示从先前筛选出的美国东部大型机场出发的航班：


如右侧预览面板所示，上述浏览的**结果**现在不再是 Airports，而是 Flights。可以沿多个链接连续切换视角，从而在本体中灵活地进行浏览。
