# 读懂 Palantir Ontology（十二）：让 Agent 先在沙盘里犯错

> 作者：AI打工人小伊 · 2026-08-10 发布 · [微信公众号原文](https://mp.weixin.qq.com/s/ehNzwKOqQc5oHTfF3pBHmA)  
> 原文为微信公众号「AI打工人小伊」作品，此处为离线存档版（正文与原文逐字校验一致）。

假设一家制造企业受到港口拥堵影响，Agent 已经找出了高风险订单，并给出一个建议：

把这批货改走空运。

如果只看这批订单，建议很合理。到货时间会缩短，大客户也不必等。

但运营负责人还要继续问：

- 空运成本会增加多少？
- 同一批物料被抽走后，另一座工厂会不会停线？
- 为了保住一家客户，是不是把另三家客户的缺货风险推高了？
- 如果明天库存又发生变化，今天的方案还成立吗？

一个建议看上去对，不等于它放进整个业务系统后仍然对。

企业决策最难的地方，常常不是“有没有方案”，而是“这个方案会在哪里制造新问题”。

Palantir Ontology scenarios 要解决的，就是行动之前的这一步。

[上一篇讲 OAG：RAG](https://mp.weixin.qq.com/s?__biz=MjM5MDExNTY2Nw==&mid=2447771032&idx=1&sn=d12f1f62c4a8ed1031ebf84ce142afb7&scene=21#wechat_redirect) 找到证据，Ontology 再把证据连回订单、运输、客户和库存等业务对象。

这让 Agent 不再只会解释“发生了什么”，还能提出“可以怎么做”。

但从建议到写回之间，还缺一层。

如果 Agent 一找到方案就直接调用 Action，它等于在用生产系统做试验。即使 Action 有权限、参数校验和日志，也只能证明这个动作“允许被执行”，不能证明它“是当前最好的选择”。

![](./images/art12-01.webp)

Scenario 就是把“可以做”和“值得做”分开。

## Scenario 到底是什么

Palantir 官方把 Scenario 描述为一个叠加在当前 Ontology 数据之上的沙箱。

人或 Agent 通过一个或多个 Action 对其中的对象和关系施加编辑，而这些编辑暂时不影响主 Ontology。

可以把它理解成：

> 当前真实状态 + 一组备选编辑 = 一个可比较的未来。

它不必复制一份完整企业数据。沙箱里保留的是相对于基线的改动：哪个对象属性被修改，哪个对象被创建或删除，哪条关系被增加或移除。

当 Function 在 Scenario 中读取 Ontology 时，它读到的是叠加了这些改动之后的状态。如果 Function 产生 Ontology 编辑，编辑也继续留在这个 Scenario 里。

这一点很关键。

Scenario（情景） 不是一张单独的结果表，而是一个暂时的业务状态。对象、关系、规则和应用仍然按同一套语义工作。

![](./images/art12-02.webp)

## 它不是历史快照，也不是开发分支

“沙箱”、“分叉”和“分支”这些词，很容易让人把 Scenario 和另外两种能力混在一起。

第一，Scenario 不是数据版本工具。

官方文档明确提醒，Scenario 不能提供“某个历史时刻的 Ontology 快照”。它回答的是“如果现在这样做，可能会发生什么”，不是“三个月前的数据到底是什么”。

第二，Scenario 不是 Global Branching。

Global Branching 主要服务于建设者，用来开发和测试可能影响生产环境的端到端工作流。Scenario 服务于工作流的使用者，包括人和 Agent，让他们在不扰动主 Ontology 数据的情况下比较业务选择。

一个管“工作流怎么建”，一个管“建好之后怎么试方案”。

## 一次港口拥堵，先跑三个未来

回到开头的供应链问题。

当前 Ontology 里已经有 Port、Route、Shipment、Customer Order、Warehouse、Inventory 和 Production Plan 等对象，也有延误风险、缺货风险和运输成本等可复用 Function。

运营团队可以创建三个 Scenario。

Scenario A：优先空运。

它修改运输方式和计划到货时间，再重新计算订单延误风险、运费和毛利影响。

Scenario B：跨仓调拨。

它从另一座仓库调出库存，当前订单的风险下降了，但需要继续检查被抽走库存的区域是否出现新缺口。

Scenario C：拆单加客户协商。

它优先保障必需数量，将余下数量延后，同时修改订单承诺和生产安排。

三个方案不应只比一个总分。团队至少要把准时交付、运输成本、库存缺口、生产扰动和客户优先级放在一起看。

方案 A 可能交付最稳，但成本最高。方案 B 的当前成本较低，却可能把风险转移到另一区域。方案 C 看上去折中，但需要客户接受新的承诺。

![](./images/art12-03.webp)

这个例子是基于 Palantir Scenario、Action、Function 和 Ontology 关系所做的组合推演，不是官方客户案例。

## Scenario 不会自动告诉你哪个方案最好

这里有一个容易被忽略的边界：Scenario 是承载推演状态的容器，不是凭空生成业务因果的模拟引擎。

调拨库存为什么会影响另一地区的缺货率，更换路线为什么会改变运费和到货时间，仍然需要明确的关系、规则、Function、预测模型或优化器。

如果这些逻辑不完整，Scenario 只会把不完整的假设包装得更有秩序。

所以一个可信的 What-if 工作流，至少需要四层：

1. 可改动的业务对象与关系；
2. 表达备选决策的 Action；
3. 计算结果和连锁影响的 Function 或模型；
4. 可以在多个 Scenario 之间统一比较的指标。

缺一层，“模拟”就可能变成一个只改了表面数字的演示。

## 对 Agent 来说，Scenario 是一个廉价的错误边界

人工分析师会挑选方案，Agent 则可以更快地枚举方案。

它可以根据当前对象状态生成几组参数，把对应 Action 施加到不同 Scenario，调用 Function 重算指标，最后把权衡和证据交给人。

这比让 Agent 直接改生产对象要稳健得多。

但“沙箱里不影响生产”，不等于“沙箱里随便来”。

Agent 仍然只能看它有权看的对象，调用已开放的 Function 和 Action。推演使用的目标函数、约束和对比指标也必须由业务团队定义。

而且，Agent 不应轻易拥有“把 Scenario 合并回主 Ontology”的权限。

提方案、跑推演、解释权衡和批准写回，是四个可以分开授权的环节。

## 临时 Scenario 和持久 Scenario，解决的不是同一个问题

如果只是一次会议中的快速测算，临时 Scenario 就足够。

Palantir 当前文档说明，临时 Scenario 只在当前会话中使用；在 Workshop 等应用里结束会话后，它的元数据不会被保留。

如果方案需要跨班次评审、让多个团队共同比较，或者要记录谁创建了方案、为什么保留，就需要持久 Scenario。

持久 Scenario 把元数据存成 Ontology 对象。它可以有名称、作者、说明，也可以连接到相关订单、事件或计划。这样，方案不再只是某位分析师屏幕上的一组临时数字，而是可分享、可协作、可纳入治理的决策资产。

## 合并不是“复制到生产”，而是另一个受控 Action

推演完成后，团队可以什么都不做，也可以选择一个 Scenario 合并回主 Ontology。

在 Palantir 的设计里，合并本身也通过 Action type 完成。团队可以限定允许合并的对象和关系范围，再用权限与 Submission Criteria 决定谁能执行。

被选中的 Scenario 所包含的分阶段编辑，会通过这个 merge Action 作为一次事务提交。

这给了决策流程一个清楚边界：

在 Scenario 里，团队讨论可能性；在 merge Action 上，组织承担真实责任。

## 做 Scenario 时，最容易掉进这 5 个坑

第一，把 Scenario 当成历史查询。它会根据基线的最新数据进行自动 rebase，本来就不是为固定过去某一刻而设计的。

第二，只改结果，不改原因。直接把“预计延误天数”改小，不算推演。应该改变路线、运输方式、库存分配等决策变量，再让 Function 重算结果。

第三，只看一个总分。总分会隐藏权衡。延误下降是以成本、库存或其他客户风险为代价，必须展开看。

第四，拿着旧基线当现实。Palantir 当前文档说明，Scenario 默认每 10 分钟在主分支或全局分支上自动 rebase。这能帮助它跟上现实，也意味着评审时要记录比较时点和关键输入。

第五，让 Agent 同时创建、评分和合并自己的方案。这等于让提案者自己定义评分标准，再自己批准。高风险工作流里，这三步应该拆开。

## 什么时候值得建一个 Scenario

![](./images/art12-04.webp)

不是每个 Action 前面都要加一个沙箱。

如果只是修改一条低风险备注，可以明确校验对错，也容易撤销，普通 Action 已经足够。

当下面几个条件同时出现，Scenario 才开始有价值：

1. 一个决策会改动多个对象或关系；
2. 影响会沿着库存、订单、生产或人员安排继续传导；
3. 团队真的存在多个可选方案，而不是只想确认一个结论；
4. 不同方案可以用同一组指标比较；
5. 真实写回一旦发生，撤销成本高或会触发外部副作用；
6. 人或 Agent 需要保留“为什么选这个方案”的证据链。

如果这些问题都不存在，不要为了技术完整性加入 Scenario。

## 推演的价值，不是预知未来

Scenario 不会让企业突然拥有一个完美的数字孪生。

它也不会消灭模型偏差、数据延迟和业务中不可计算的人类判断。

它更现实的价值，是让一组备选行动在同一套业务语义、当前状态和评价指标下被比较。

人和 Agent 可以在沙盘里暴露错误，而不是把错误直接写进订单、仓库和生产计划。

这也是我对 Scenario 最简单的理解：

它不负责替你预知未来，它负责让不同未来在行动前被看见。

Palantir 当前仍将 Ontology scenarios 标记为 Beta，功能可能变化，也可能尚未对所有环境开放。官方文档还提到，Scenario 默认生存期为 30 天，并受 Action 和 Function 的相关限制。真正落地前，必须根据当前租户和文档重新确认。

下一篇，我们继续往应用层走：同一套 Ontology，为什么可以同时被 Object Views、Object Explorer、Workshop 和 OSDK 消费？

![](./images/art12-05.webp)

## 参考来源

`[1]` Palantir 文档：Ontology scenarios overview: *https://www.palantir.com/docs/foundry/ontology/overview-ontology-scenario/*  
`[2]` Palantir 文档：Temporary scenarios: *https://www.palantir.com/docs/foundry/ontology/temporary-scenario/*  
`[3]` Palantir 文档：Store scenario metadata as objects: *https://www.palantir.com/docs/foundry/ontology/persisted-scenario/*  
`[4]` Palantir 文档：Merge scenarios: *https://www.palantir.com/docs/foundry/ontology/merge-scenario/*  
`[5]` Palantir 文档：Workshop scenarios overview: *https://www.palantir.com/docs/foundry/workshop/scenarios-overview/*  
`[6]` Palantir 文档：Why create an Ontology?: *https://www.palantir.com/docs/foundry/ontology/why-ontology/l 0 k*

## 摘要

- 文章围绕 Palantir Ontology Scenario，说明其是叠加在真实 Ontology 上的沙箱，用于在写回生产前比较备选行动。
- Scenario 不是历史快照或开发分支，而是承载对象与关系编辑、由 Action 和 Function 驱动的业务状态推演。
- 通过港口拥堵案例展示多方案比较需要同时看交付、成本、库存、生产扰动和客户优先级。
- Scenario 本身不生成业务因果，可信 What-if 需要对象关系、Action、Function 或模型和统一指标四层支撑。
- 对 Agent 而言 Scenario 是低成本错误边界，但创建、评分、合并应分权；临时与持久 Scenario 服务于不同协作需求。

## 要点

- Scenario 是叠加在当前 Ontology 数据之上的沙箱，编辑暂不影响主 Ontology。
- Scenario 不提供历史时刻快照，也不同于 Global Branching：前者服务方案比较，后者服务工作流建设与测试。
- 案例中三个方案 A/B/C 分别代表空运、跨仓调拨、拆单加协商，需要多维指标比较而非只看总分。
- 可信 What-if 至少需要可改动对象与关系、表达决策的 Action、计算连锁影响的 Function 或模型、可统一比较的指标。
- Agent 可在不同 Scenario 中枚举方案并重算指标，但不应轻易拥有合并回主 Ontology 的权限。
- 临时 Scenario 仅当前会话使用，持久 Scenario 将元数据存为 Ontology 对象，便于分享、协作和治理。
- 合并通过 Action type 完成，受对象关系范围、权限与 Submission Criteria 约束，作为一次事务提交。
- 原文列出五个常见坑：当历史查询、只改结果不改原因、只看总分、旧基线当现实、让 Agent 同时创建评分合并；Scenario 默认每 10 分钟自动 rebase，默认生存期 30 天且仍为 Beta。
