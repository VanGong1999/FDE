<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/object-monitors/input/
  原文标题: Documentation | Core concepts > Inputs
  所属栏目: object-monitors
  抓取时间: 2026-12-02
-->
# 输入

:::callout{theme="warning" title="停用"}
对象监控已被 [Automate](/docs/foundry/automate/overview/). Automate 是一款完全向后兼容的产品，为平台中的所有业务自动化提供统一入口。
:::

使用[对象集合](/docs/foundry/analytics/datasets-object-sets/#object-sets)]定义监控输入。监控[条件](/docs/foundry/object-monitors/condition/)]随后可以引用输入项的属性。输入项可用于计算聚合值等指标，也可用于监控对象何时添加到该输入项或从该输入项中移除。

输入对象集合是通过在[对象浏览器](/docs/foundry/object-explorer/save-explorations/)]中构建**已保存的探索**创建的。你可以直接在对象浏览器中添加已保存的探索作为监控输入，也可以在[对象监控应用程序](/docs/foundry/object-monitors/create_new_object_monitor/#create-from-object-monitors-application)]中配置新监控时添加。

在对象监控应用程序中查看对象监控时，概览部分会显示监控输入。点击某个监控即可打开概览面板。


在对象浏览器中查看特定已保存的探索时，使用该探索作为输入的对象监控会显示在屏幕右上角的**监控**弹出窗口中。
