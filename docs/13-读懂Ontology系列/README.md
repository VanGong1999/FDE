# 13 读懂 Ontology 系列

微信公众号「AI打工人小伊」系列，共 18 篇。正文与配图已离线保存，逐篇对照原文做过字符级校验。

> 每篇文末附「摘要」与「要点」两节，方便快速回顾；正文保留原文措辞。

| # | 文章 | 发布日期 | 字数 | 图片 | 原文 |
|---|------|----------|------|------|------|
| 01 | [读懂 Palantir Ontology（一）：从数据中心走向决策中心](./01-从数据中心走向决策中心.md) | 2026-07-23 | 6792 | 5 | [链接](https://mp.weixin.qq.com/s/wOnh7epal9_qZSxSolG03Q) |
| 02 | [读懂 Palantir Ontology（二）：本体究竟是什么](./02-本体究竟是什么.md) | 2026-07-24 | 6486 | 4 | [链接](https://mp.weixin.qq.com/s/cWiY_K9fcaRkU2EqwrjhNw) |
| 03 | [读懂 Palantir Ontology（三）：订单、客户和商品应该怎样拆](./03-订单客户和商品应该怎样拆.md) | 2026-07-26 | 7816 | 4 | [链接](https://mp.weixin.qq.com/s/-EFt7xu_ud4lH6g3CSEG2w) |
| 04 | [读懂 Palantir Ontology（四）：建模的四条底层原则](./04-建模的四条底层原则.md) | 2026-07-27 | 6985 | 4 | [链接](https://mp.weixin.qq.com/s/Ss3HKiKQh3IRcXtPso3J3w) |
| 05 | [读懂 Palantir Ontology（五）：三种复用的设计模式](./05-三种复用的设计模式.md) | 2026-07-30 | 7665 | 4 | [链接](https://mp.weixin.qq.com/s/VY0zwtvNlXydfhmFcOjvew) |
| 06 | [读懂 Palantir Ontology（六）：本体最常见的 8 种翻车方式](./06-本体最常见的8种翻车方式.md) | 2026-07-31 | 7525 | 5 | [链接](https://mp.weixin.qq.com/s/HYQWVdsa77CVYDAsHisEQg) |
| 07 | [读懂 Palantir Ontology（七）：模型接进 Ontology，API 上线了，业务为什么还是不用](./07-模型接进OntologyAPI上线了业务为什么还是不用.md) | 2026-08-03 | 5186 | 5 | [链接](https://mp.weixin.qq.com/s/OOc_HHzxDXqBExyjpLJ3qw) |
| 08 | [读懂 Palantir Ontology（八）：业务逻辑怎么变成可调用资产](./08-业务逻辑怎么变成可调用资产.md) | 2026-08-04 | 5028 | 4 | [链接](https://mp.weixin.qq.com/s/lsrKqN-60xT8fZ9UPOydmQ) |
| 09 | [读懂 Palantir Ontology（九）：数据为什么必须有“动词”](./09-数据为什么必须有动词.md) | 2026-08-06 | 4808 | 4 | [链接](https://mp.weixin.qq.com/s/PBmeUXVfMEio2HtKzuxmCg) |
| 10 | [读懂 Palantir Ontology（十）：别给 Agent 一个“超级管理员”](./10-别给Agent一个超级管理员.md) | 2026-08-08 | 5661 | 5 | [链接](https://mp.weixin.qq.com/s/VSJYhTmg_4O5NpqzazFHFw) |
| 11 | [读懂 Palantir Ontology（十一）：从 RAG 走向 OAG](./11-从RAG走向OAG.md) | 2026-08-09 | 4783 | 4 | [链接](https://mp.weixin.qq.com/s/r-UsMCFNfbnuKXe9ZMASEA) |
| 12 | [读懂 Palantir Ontology（十二）：让 Agent 先在沙盘里犯错](./12-让Agent先在沙盘里犯错.md) | 2026-08-10 | 5256 | 5 | [链接](https://mp.weixin.qq.com/s/ehNzwKOqQc5oHTfF3pBHmA) |
| 13 | [读懂 Palantir Ontology（十三）：同一套本体，如何能长出多种应用](./13-同一套本体如何能长出多种应用.md) | 2026-08-11 | 6525 | 4 | [链接](https://mp.weixin.qq.com/s/h-hbU6wtTO00EMRBjSU80w) |
| 14 | [读懂 Palantir Ontology（十四）：别把 Agent 当成一把万能钥匙](./14-别把Agent当成一把万能钥匙.md) | 2026-08-12 | 6254 | 4 | [链接](https://mp.weixin.qq.com/s/_7_yXhEPaQPNxiaBTTq2LQ) |
| 15 | [读懂 Palantir Ontology（十六）：别先画企业全景图，从一个决策闭环开始](./15-别先画企业全景图从一个决策闭环开始.md) | 2026-08-13 | 6372 | 4 | [链接](https://mp.weixin.qq.com/s/wEf76HcP70PAaRzbeSWrzg) |
| 16 | [读懂 Palantir Ontology（十五）：改个字段，为什么可能让整条业务链停摆](./16-改个字段为什么可能让整条业务链停摆.md) | 2026-08-14 | 6893 | 5 | [链接](https://mp.weixin.qq.com/s/-WbyE0Mm3ssnHDQoZmFSpg) |
| 17 | [读懂 Palantir Ontology（番外篇）：上了本体，CRM 和 ERP 要不要重做？](./17-上了本体CRM和ERP要不要重做.md) | 2026-08-15 | 5849 | 5 | [链接](https://mp.weixin.qq.com/s/_yuGIG6qR22TxdjKBvb7Sg) |
| 18 | [读懂 Palantir Ontology（完结篇）：企业真正缺的，可能不是本体](./18-企业真正缺的可能不是本体.md) | 2026-08-16 | 5725 | 6 | [链接](https://mp.weixin.qq.com/s/NAYYxXHZJm0efbpp-6rViA) |

## 版权与来源

原文作者：AI打工人小伊（微信公众号「AI打工人小伊」）。本目录为原文离线存档，版权归原作者所有；引用请注明出处并链接原文。
