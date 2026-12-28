# 读懂 Palantir Ontology（十四）：别把 Agent 当成一把万能钥匙

> 作者：AI打工人小伊 · 2026-08-12 发布 · [微信公众号原文](https://mp.weixin.qq.com/s/_7_yXhEPaQPNxiaBTTq2LQ)  
> 原文为微信公众号「AI打工人小伊」作品，此处为离线存档版（正文与原文逐字校验一致）。

“我们已经把 CRM、ERP、邮件、工单和数据库都接给 Agent 了。现在，它什么都能做。”

这句话听上去很有成就感。

但如果这个 Agent 正在查询重点客户、修改订单承诺、调整库存和发出客户通知，它又会显得有点可怕。

因为“能连上”和“可以上生产”，从来不是一件事。

前面几篇，我们已经讲过 Agent 为什么需要 Ontology，也在上一篇把 Agent 放进了 Ontology-aware applications 的位置：它可以像 Workshop 和 OSDK 应用一样，理解同一批对象、关系、逻辑、动作和权限。

今天把问题再向前推一步：

> 当 Ontology 真的变成 Agent 的工具面，我们该怎么开放 Query、Function 和 Action，又不给模型一把万能钥匙？

很多 Agent 项目的第一反应，是接口数量不够。

于是团队开始不断增加工具：查 SQL、改任意对象、点击后台界面、发邮件、创建工单、调整配置。到后来，模型面前摆了几十个名字相似的工具，每个工具都有一长串参数。

这看起来很强，实际上只是把原有系统的复杂度直接倾倒在模型面前。

模型不仅要理解用户意图，还要猜表结构、选工具、补参数、辨认哪个调用会产生副作用。一旦提示词含糊或上下文不全，它就可能用一个“语法正确”的调用，完成一件“业务上不应该做”的事。

所以 Tool calling 的关键，不是给模型更多接口。

真正要做的，是把一项任务所需的业务能力，切成少量、语义明确、权限可控的工具。

![](./images/art14-01.webp)

不是“这个 Agent 能访问多少系统”，而是“为了完成这项任务，它到底需要哪几种能力”。

## 把一次处置拆成四层能力

假设区域运营主管向 Agent 提出一个任务：

“找出未来七天可能延误的重点客户订单，评估影响，给出处置方案。”

这句话在人看来是一个任务，在系统里却至少包含四种完全不同的能力。

### 第一层：读取业务事实

Agent 先要查询 Customer Order，按承诺日期、客户等级和当前风险缩小范围，再沿 Link 找到 Shipment、Customer、Inventory 和相关工单。

这一层的目标是获得事实，不改变事实。

如果任务只是每日生成风险简报，工具面甚至可以停在这里。没有必要因为 Agent “以后可能会用到”，便预先开放写入权限。

### 第二层：调用稳定的 Function

查到订单后，还需要判断哪些真的值得优先处理。

延误天数、客户重要度、合同违约成本、缺货影响和替代路线成本，这些不该由 LLM 每次读完文本后临时发明一套口径。

已经被业务确认的计算，更适合做成 Function。Agent 负责判断何时调用，Function 负责稳定执行规则。

这样，人、Workshop、定制应用和 Agent 调用的，仍是同一个“客户影响分数”，而不是四种看起来都很合理的答案。

### 第三层：生成建议，但先不动生产数据

拿到对象和计算结果后，Agent 可以组织出一份处置建议：

- 哪些订单应该先处理；
- 延误风险由哪些证据支持；
- 可选方案是跨仓调拨、改走空运，还是重新协商承诺；
- 每个方案的成本、风险和影响是什么。

到这一步，Agent 已经能产生明显的业务价值，但生产状态还没有变。

这个分界非常重要。团队可以先评估 Agent 的选择准确率、证据完整度和建议可采纳率，而不必一开始就承受写错对象的代价。

### 第四层：只通过明确的 Action 动手

当团队决定开放执行能力时，Agent 不应获得一个“修改任意对象”的通用工具。

它应该只能看到已被定义清楚的业务动词：“提交跨仓调拨”“申请改走空运”“建议新的客户承诺”。

每个 Action 都有明确参数，能够绑定 Rules、Submission criteria 和权限，必要时再由 Function-backed Action 完成复杂的多对象编辑。

这时，Agent 得到的不是一支可以随意修改数据的笔，而是几个已经由组织定义好含义的按钮。

## 一次完整调用，应该长什么样

把四层能力串起来，一次高风险订单处置大致会经过下面这条链路。

![](./images/art14-02.webp)

用户问题或 Automate 触发任务。

Agent 查询对象集合，沿 Link 补全客户、运输和库存上下文，再调用 Function 计算影响。

然后，它返回建议和证据。高风险处置先交给人审批，或进入 Scenario 比较多个未来；低风险、可逆、已经经过稳定验证的处理，才可以在授权后直接调用 Action。

Action 完成写回后，还要保留调用的身份、参数、结果和后续业务结果，作为审计与评估的依据。

这里最容易犯的错，是让 Agent 同时做选择、评估和审批。一个模型如果既提方案，又用自己的解释判定方案没有风险，那么所谓“安全检查”只是多了一次自我确认。

## OSDK、OMCP 和 Palantir MCP，不是三个同义词

前面讲的是工具设计，真正落地时，还会碰到三个很容易混在一起的名字：OSDK、Ontology MCP（OMCP）和 Palantir MCP。

![](./images/art14-03.webp)

**OSDK 是类型化的代码通道。**

当你用 TypeScript、Python 或 Java 构建一个专业应用或 pro-code Agent 时，OSDK 可以为选定的 Ontology 子集生成类型和函数。开发者不必把对象、查询和 Action 都降级成字符串 API。

**OMCP 是面向 Ontology 消费者的 Agent 工具通道。**

它可以把应用范围内的 Object type、Action type 和 Query function 暴露为 MCP 工具。Agent 可以用它找对象、查数据、执行受控的业务动作。

**Palantir MCP 是面向建设者的平台工具通道。**

它帮助建设者查看、创建和修改 Ontology 结构或其他平台资源，但不用来写入实际的 Ontology 业务数据。

一句话记住：OSDK 让代码消费 Ontology，OMCP 让 Agent 消费受控的业务能力，Palantir MCP 帮建设者改造平台与 Ontology 结构。

Palantir 目前的 Agents 模板可以组合 OSDK、Ontology MCP 和 Palantir MCP。但“可以组合”不代表“应该全部开放”。一个只负责高风险订单处置的 Agent，没有理由获得创建 Object type 或修改平台资源的建设能力。

## 权限不是一个开关，而是多重边界的交集

很多人会问：“这个 Agent 有没有 Ontology 权限？”

这个问法过于粗糙。

一次工具调用最终能不能发生，至少取决于几层边界的交集。

**第一层是身份。** 这次操作代表当前用户，还是代表一个无人值守的服务用户？

**第二层是应用范围。** 这个 Agent 绑定了哪些 Ontology 实体，又被允许发现哪些工具？

**第三层是底层权限。** 当前身份是否真的能读这些对象，调用这个 Query，或提交这个 Action？

**第四层是动作闸门。** 参数是否合法，Rules 和 Submission criteria 是否满足，这类处置是否还需要人工审批？

这几层不是替代关系。应用里能看见一个 Action，不代表当前用户一定能执行；用户平时有权限，也不代表这次参数就一定通过动作校验。

安全边界应该由系统执行，不是写在提示词里。

“不要修改付款数据”可以是给 Agent 的行为指导，但它不是权限策略。真正的策略是：付款对象不在应用范围里，当前身份没有写权限，并且工具列表中根本不存在可以修改付款的 Action。

## 让 Agent 代表谁，会改变整个设计

OMCP 建立在 Developer Console 的 OAuth 2.0 机制上。在实际应用中，有两种身份模式需要分开。

一种是交互式用户。用户在前台和 Agent 对话，通过 Authorization Code Grant 授权，Agent 代表这个用户行事。它能看的数据和能执行的动作，不会凭空超过当前用户。

另一种是无人值守服务。每天凌晨扫描高风险订单、由事件自动触发处置，这类任务可以通过 Client Credentials Grant 由服务用户执行。

服务用户不应成为“因为没人登录，所以给它全部权限”的借口。

它需要更窄的对象范围、更少的 Action，以及更明确的运行窗口、频率和异常处置。否则，一个原本只是帮人节省几分钟的 Agent，会变成一个全天候、高权限的自动化账户。

## 人应该在哪里，Scenario 又应该在哪里

人工确认不是万能的安全按钮。

如果每个小动作都强制人点一次，人很快会形成审批疲劳，并不读证据就直接通过。

更合理的做法，是根据风险、可逆性和影响范围设计不同闸门。

对低风险、可逆、影响单个对象的动作，可以在规则校验后直接执行。

对中等风险的动作，Agent 先提建议，由有责任的人批准后提交 Action。

对高风险、会同时改变多个对象或影响外部承诺的方案，先进 Scenario 比较不同选择，再决定是否写回生产。

所以，人并不是被粗暴地放在每一次工具调用前面，而是放在判断责任最重的那个地方。

## 最容易出问题的 6 种工具设计

**第一，提供一个巨大的通用工具。**

比如 `run_sql`、`update_any_object`、`call_any_api`。它们把自由度全部交给模型，同时也把语义、校验和审计意义全部拿走了。

**第二，把写入副作用藏在“查询”里。**

一个名字叫“检查并修复订单”的工具，会让 Agent 和评估系统都难以分清什么时候已经跨过写入边界。查询和动作应该有清楚的语义分隔。

**第三，把提示词当成权限系统。**

“请勿删除重要客户”不是强制约束。工具白名单、应用范围、底层权限和 Action 校验才是。

**第四，让所有人共用一个高权限服务用户。**

这会抹掉用户之间本来存在的访问差异，也让后续很难回答“这次操作究竟代表谁”。

**第五，用含糊、重叠的工具名称。**

“处理订单”“修复订单”“更新订单”三个工具如果没有清晰边界，模型只能靠语感选择。好工具的名字应该像业务动词，参数也应该对应组织已经使用的名词。

**第六，有 Action 可用，却让 Agent 去点界面。**

界面自动化很适合连接没有稳定接口的老系统，但如果一个受权限、规则和审计约束的 Action 已经存在，再让 Agent 模仿人点击页面，只是绕开更稳定的业务边界。

## Agent 上生产前，至少过这 6 道闸

![](./images/art14-04.webp)

**任务边界：** 能不能用一句话说清 Agent 负责什么，又明确不负责什么？

**工具白名单：** 每个工具是否对应一个明确的业务能力，还是藏着不可见的副作用？

**身份与权限：** 互动式调用是否代表当前用户，无人值守任务的服务用户是否遵循最小权限？

**写操作校验：** 能否通过有参数、规则和提交条件的 Action 执行，而不是直接修改任意数据？

**人工或 Scenario：** 哪些决策需要人承担责任，哪些应该先在沙盘里比较未来？

**结果评估：** 团队是否能追踪工具选择、参数、结果和真实业务后果，再决定是否扩大自主性？

这六道闸不是为了把 Agent 永远锁在门外。

恰恰相反，它们是为了让自主性有可信的升级路径：先读取，再生成建议，稳定后开放有边界的写入，最后才把已经可量化、可逆、可追踪的任务交给自动化。

Palantir 目前的 Agents 产品仍标记为 Beta。Agent 发布后可以作为异步 Function 被 Workshop、OSDK 或 Ontology Action 调用，也可以配合 Automate 响应定时或事件触发。这些接入方式可能还会变，但工具设计的判断不会过时：

> 先证明 Agent 会判断，再一级一级开放行动。

一个能上生产的 Agent，不需要做系统管理员。

它只需要一只为当前任务准备的工具箱，并且知道每一件工具可以伸到哪里。

下一篇，我们会继续讨论 Ontology 进入应用和 Agent 之后必然碰到的难题：当对象、属性、Function 和 Action 都被下游依赖，Ontology 要怎么改，才不会“牵一发而动全身”。

---

## 参考来源

`[1]` Palantir 文档：Agents overview: *https://www.palantir.com/docs/foundry/agents/overview*  
`[2]` Palantir 文档：Ontology MCP overview: *https://www.palantir.com/docs/foundry/ontology-mcp*  
`[3]` Palantir 文档：Ontology MCP authentication and authorization: *https://www.palantir.com/docs/foundry/ontology-mcp/authentication-and-authorization*  
`[4]` Palantir 文档：Example MCP workflows: *https://www.palantir.com/docs/foundry/ontology-mcp/example-mcp-workflows*  
`[5]` Palantir 文档：Ontology SDK overview: *https://www.palantir.com/docs/foundry/ontology-sdk/overview*  
`[6]` Palantir 文档：Functions overview: *https://www.palantir.com/docs/foundry/functions/overview*  
`[7]` Palantir 文档：Functions on objects: *https://www.palantir.com/docs/foundry/functions/functions-on-objects*  
`[8]` Palantir 文档：Function-backed Actions: *https://www.palantir.com/docs/foundry/action-types/function-actions-overview*

## 摘要

- 文章指出“能连上”不等于“可以上生产”，Agent 的工具面应受任务边界、语义和权限约束，而不是开放万能接口。
- 将高风险订单处置拆成四层能力：读取业务事实、调用稳定 Function、生成建议但不改生产数据、仅通过明确 Action 执行写入。
- 区分 OSDK、OMCP 和 Palantir MCP 的定位：代码通道、Agent 的受控业务工具通道、建设者的平台工具通道。
- 权限是身份、应用范围、底层权限和动作闸门等多重边界的交集，并需区分交互式用户与无人值守服务用户。
- 通过人工确认/Scenario 闸门、六种工具设计反模式和六道上生产闸门，让 Agent 的自主性逐级开放。

## 要点

- 不要把大量系统接口直接倒给模型；应把任务所需业务能力切成少量、语义明确、权限可控的工具。
- 读取层只获得事实，不改变事实；没有必要为“以后可能会用到”预先开放写入权限。
- 已由业务确认的计算应做成 Function，让人、Workshop、定制应用和 Agent 调用同一个口径。
- Agent 可先生成建议和证据，团队先评估选择准确率、证据完整度和建议可采纳率，再考虑写入。
- 执行写入时只暴露明确业务动词的 Action，并绑定参数、Rules、Submission criteria 和权限；复杂编辑可用 Function-backed Action。
- 权限不是提示词里的“不要修改付款数据”，而是由应用范围、身份、底层权限和 Action 校验共同执行；服务用户应遵循最小权限。
- 人工确认应按风险、可逆性和影响范围分级；高风险多对象或外部承诺方案先进入 Scenario 比较。
- 上生产前至少检查任务边界、工具白名单、身份与权限、写操作校验、人工或 Scenario、结果评估六道闸。
