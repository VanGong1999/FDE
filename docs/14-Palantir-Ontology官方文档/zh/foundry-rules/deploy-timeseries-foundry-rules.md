<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/foundry-rules/deploy-timeseries-foundry-rules/
  原文标题: Documentation | Time series > Deploy time series Foundry Rules
  所属栏目: foundry-rules
  抓取时间: 2026-12-02
-->
# 部署时间序列 Foundry 规则

这些说明假定您的平台中已设置时间序列。详细了解[在 Foundry 中使用时间序列](/docs/foundry/time-series/time-series-usage/)。

要在 Foundry 规则中启用时间序列功能，请先按照[部署 Foundry 规则](/docs/foundry/foundry-rules/deploy-foundry-rules/)中的步骤操作。部署 Foundry 规则后，必须完成以下步骤才能启用时间序列支持：

1. 要创建时间序列规则，工作流输入之一必须是时间序列根对象类型。对于所有要为其编写时间序列规则的输入对象类型，请开启 **启用时间序列** 开关。 <br><br>
    <br><br>

2. 如果您的时间序列数据是使用[时间序列属性](/docs/foundry/time-series/time-series-setup/)设置的，则无需额外的配置步骤，您可以直接开始创作基于时间序列的规则。但是，如果您的时间序列数据是使用度量配置的，则必须完成以下步骤：

* 开启 **启用时间序列** 开关后，将打开一个对话框，提示您选择从 **序列对象类型** 到 **根对象类型** 的链接。
* 然后，在转换配置部分，您必须添加为这些度量提供支持的*所有*[时间序列同步](/docs/foundry/time-series/time-series-syncs/)。 <br><br>
   <br><br>
