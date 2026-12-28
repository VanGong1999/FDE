# 读懂 Palantir Ontology（十）：别给 Agent 一个“超级管理员”

> 作者：AI打工人小伊 · 2026-08-08 发布 · [微信公众号原文](https://mp.weixin.qq.com/s/VSJYhTmg_4O5NpqzazFHFw)  
> 原文为微信公众号「AI打工人小伊」作品，此处为离线存档版（正文与原文逐字校验一致）。

Palantir 给出了一个例子：假设一家航空公司给客服接入了 Agent。

旅客的航班延误了。客服说：“帮他改签到今晚最早的一班。”

模型很快找到了替代航班，也知道该调用哪个 Action。看起来只差最后一步。

可真正麻烦的问题才刚出现：

- 这个 Agent 能看到旅客姓名和电话吗？
- 如果旅客是 VIP，它还能找到这条记录吗？
- 它能改签，是否也能顺手更换航班对应的飞机？
- 这次操作代表当前客服，还是代表一个权限更大的系统账号？
- 改签可以自动执行，还是必须等人点一下确认？

后台那个“允许使用 AI”的开关，一个问题也回答不了。

企业 AI 的权限从来不是 can_use_ai=true。它更像一连串在运行时重新计算的判断：以谁的身份，对哪个对象，看哪些属性，调用什么工具，在什么条件下执行哪一个动作。

![](./images/art10-01.webp)

[上一篇，我们把 Action 叫作 Ontology 里的“动词”。](https://mp.weixin.qq.com/s?__biz=MjM5MDExNTY2Nw==&mid=2447770988&idx=1&sn=f08b94dfbba2c08bec3b2359f7934258&scene=21#wechat_redirect)

对象和关系描述业务世界，Action 把一次决定变成真实写回。但只要系统开始改变现实，权限就不能只停留在“这个用户是不是管理员”。

一次受控动作至少牵涉两类东西（定义与实例）。

第一类是定义：谁能看见、修改或管理 Object type、Link type、Action type 这些本体资源。

第二类是实例：谁能看到某个具体对象，以及对象里的某个具体属性值。

Palantir 的文档刻意把两者分开。能看到 Passenger 这个对象类型的结构，不代表能看到每一位旅客；能看到某位旅客，也不代表能看到他的姓名、地址和电话。

这层区分很重要。很多“权限已经配好”的系统，实际上只管了菜单和页面，没有管数据到达用户眼前时究竟还剩什么。

## 同一个 Passenger，不同人看到的是不同世界

Palantir 在对象安全文档里就用了 Passenger 作为例子。

一个旅客对象可以包含航班号、座位、姓名、地址和电话。部分旅客还是 VIP。

这里至少有三层可见性：

1. Object type：用户能不能发现 Passenger 这种业务概念。
2. Object：用户能不能看到某一个具体旅客。
3. Property：在这个旅客对象里，哪些属性值对他可见。

对象安全策略可以控制行级可见性。例如，没有 VIP 标记的人看不到某些 VIP 旅客对象。

属性安全策略可以控制列级可见性。例如，普通运营人员能看到航班号和座位，但姓名、地址、电话只对具备 PII 权限的人开放。

两种策略叠加以后，判断甚至可以落到单元格：用户通过了对象策略，却没通过属性策略时，对象仍然存在，但受限属性会显示为空值。

所以权限不是给整张表刷一种颜色。它是在“这个人、这条对象、这个属性”相遇时，才得到结果。

![](./images/art10-02.webp)

还有一个边界容易漏掉：对象和属性策略只约束 Ontology 里的可见性。一个 Media Reference 属性如果指向外部媒体资源，媒体资源本身还要单独配置权限。把入口藏起来，不等于资源已经安全。

## 会看，不等于会做

到了 Action，权限又多了一层。

官方文档把 Action 的权限拆成几个不同问题：谁能看到这个 Action type，谁能修改它，谁能带着这一组参数真正提交它。

真正提交时，用户需要能够看到被编辑的对象类型、链接类型及相关数据，还要通过该 Action 自己的 submission criteria。

Submission criteria 不是一个静态角色表。它可以同时读取：

- 当前用户或所属用户组；
- 用户的组织等属性；
- 本次提交的参数；
- 对象及关联对象的当前状态。

例如，更换某次航班的飞机，可以要求提交人属于飞行控制组，同时要求候选 Aircraft 仍处于可运营状态。换一个人，或换一架已经停飞的飞机，同一个 Action 都应该得到不同结果。

这里有个很实用的设计点：Palantir 建议新的对象类型默认只允许通过 Actions 编辑。

原因不难理解。把通用数据集的 Edit 权限直接给用户，往往意味着他能看到整份 writeback dataset，比完成这次业务动作所需要的权限更大。把写入收口到 Action，才能把输入、校验、业务语义和留痕放在同一个边界里。

“能改数据”和“能执行某个业务动作”不是同一种授权。

## Agent 比普通应用多了两道题

普通应用通常有固定页面和固定按钮。但 Agent 会自己选择工具、拼参数，有时还能连续调用多个工具。

因此，除了数据和 Action 权限，还要回答两个问题：

- 它有哪些工具？
- 它以谁的身份运行？

Palantir 的 AIP Chatbot Studio 文档里，Object query 工具可以限定模型能查询哪些对象类型和属性；Action 工具可以配置为自动执行，也可以在用户确认后再执行。Function、Command 等工具也要显式配置。

这说明 Prompt 不是权限系统。

“请不要访问敏感信息”可以引导模型行为，却不能替代对象策略、属性策略和工具范围。真正的边界应该在模型之外：不给它那项工具，查询结果中不返回受限属性，Action 提交时再做一次确定性检查。

身份问题则更容易被忽略。

交互式 Agent 可以代表当前登录用户行动，令牌受这个用户原有权限约束。后台 Agent、定时自动化或系统集成，则可能以服务用户或自动化所有者的身份运行。

两者没有天然的好坏，但责任完全不同。

如果一个客服 Agent 突然拥有“中央系统管理员”的服务账号，前面的行级、属性级和 Action 设计很可能被一把抹平。服务身份应该是明确的工程选择，不是为了少报几个权限错误而开的后门。

Palantir 当前的 pro-code Agents 文档把 scoped permissions 标为 Beta。官方说明，Agent 的访问范围由发布时选择的 Ontology binding 和应用限制共同约束。Ontology MCP 也区分代表终端用户的授权码模式和代表服务用户的客户端凭证模式。

产品状态可能继续变化，但判断标准不会变：先说明 Agent 代表谁，再讨论它能做什么。

## 一次改签，应该经过哪些闸门

回到开头的航班延误。

一个更稳妥的流程可以这样设计：

客服在已登录的应用里提出改签请求，Agent 继承当前用户身份。

Object query 只开放 Flight、Passenger、Booking 等必要对象，并只返回当前任务所需属性。客服没有 PII 权限时，Agent 也拿不到姓名和电话。

Function 计算可选航班和改签影响。它负责算，不负责绕过权限。

Agent 选择 Rebook Passenger 这个业务 Action，填入旅客、目标航班和原因。更换飞机的 Reassign Aircraft Action 根本不在客服 Agent 的工具范围里。

提交前，Action 再检查当前用户、旅客状态、航班容量和业务规则。涉及高额补偿或特殊旅客时，界面要求人工确认。

写回以后，操作身份、时间、参数和结果进入记录。后续如果出现投诉，团队能追到“谁通过哪个 Agent，在什么上下文里执行了什么动作”。

![](./images/art10-03.webp)

这个例子是根据 Palantir 对对象安全、Action 权限、工具配置和 scoped permissions 的文档做的组合推演，不是官方客户案例。

## 最容易出问题的，不是没做权限，而是只做了一半

我在企业系统里更担心下面几种情况。

只管项目角色，不管对象和属性。用户能打开应用后，敏感行和敏感字段一起出来了。

只在界面隐藏按钮，不在 Action 提交时检查。换一个客户端或 API，动作照样能调用。

把 Prompt 当成安全边界。模型“原则上不会做”，和系统“确定做不了”是两回事。

所有后台流程共用一个超级服务账号。自动化方便了，责任边界也消失了。

通知、附件和外部资源沿用另一套权限。正文看不到，邮件或文件链接却把内容带了出去。

还有一个很具体的坑。Palantir 文档提醒，使用用户组、标记或组织成员关系做 submission criteria 时，应避免用 NOT 条件。Scoped token 可能只携带用户权限的一部分；某个属性缺失时，NOT 条件反而可能意外通过。

安全设计里，“没有看到允许”通常比“没有看到禁止”更可靠。

## 把 Agent 接上生产系统前，过一遍这 6 个问题

![](./images/art10-04.webp)

1. 这次执行代表当前用户、自动化所有者，还是一个服务用户？
2. 它能发现哪些 Object type、Action type 和 Function？
3. 对每个对象，它能看哪些实例和属性？
4. 哪些工具会交给模型选择，哪些根本不进入工具列表？
5. 哪些 Action 可以自动执行，哪些必须人工确认或升级审批？
6. 最终记录里，能否还原身份、输入、决定、写回和外部副作用？

如果这 6 个问题只能回答“我们有统一登录”，那权限设计还没有开始。

## 权限不是围栏，而是决策模型的一部分

很多团队把安全看成系统建完后的验收项：功能先跑通，再让安全团队补角色和名单。

到了 Ontology 和 Agent 场景，这个顺序很危险。

对象怎样划分，哪些属性敏感，Action 表达什么意图，Agent 以谁的身份运行，哪些动作需要确认，这些都会反过来影响业务模型本身。

权限并不是套在决策系统外面的一层壳。它参与每一次读取、工具选择和写回。

上一章里，Action 让数据有了“动词”。这一篇要补上的判断是：动词必须带着主语、宾语、条件和记录，才有资格进入真实业务。

下一篇，我们进入第四章：RAG 找材料，本体找对象。看看 Ontology-Augmented Generation 究竟比传统检索多了什么。

![](./images/art10-05.webp)

---

## 参考来源

`[1]` Palantir 文档：Object permissioning overview: *https://www.palantir.com/docs/foundry/object-permissioning/overview/*  
`[2]` Palantir 文档：Ontology permissions: *https://www.palantir.com/docs/foundry/object-permissioning/ontology-permissions/*  
`[3]` Palantir 文档：Manage object security: *https://www.palantir.com/docs/foundry/object-permissioning/managing-object-security/*  
`[4]` Palantir 文档：Object and property security policies: *https://www.palantir.com/docs/foundry/object-permissioning/object-security-policies/*  
`[5]` Palantir 文档：Action permissions: *https://www.palantir.com/docs/foundry/action-types/permissions/*  
`[6]` Palantir 文档：Submission criteria: *https://www.palantir.com/docs/foundry/action-types/submission-criteria/*  
`[7]` Palantir 文档：AIP Chatbot Studio tools: *https://www.palantir.com/docs/foundry/chatbot-studio/tools/*  
`[8]` Palantir 文档：Agents scoped permissions（Beta）: *https://www.palantir.com/docs/foundry/agents/scoped-permissions/*  
`[9]` Palantir 文档：Ontology MCP authentication and authorization: *https://www.palantir.com/docs/foundry/ontology-mcp/authentication-and-authorization/*  
`[10]` Palantir 文档：Automate permissions: *https://www.palantir.com/docs/foundry/automate/permissions/*

## 摘要

- 文章以航空公司客服 Agent 改签为例，说明企业 AI 权限不能靠“允许使用 AI”开关或 Prompt 解决，而要围绕身份、对象、属性、工具与动作条件在运行时判断。
- Palantir 的 Ontology 权限区分为定义与实例：Object type、Link type、Action type 的管理权限，以及具体对象和属性值的可见性。
- 对象安全策略与属性安全策略可叠加到行级、列级甚至单元格；能看到对象不等于能看到其敏感属性。
- Action 权限不仅要求能看到并提交 Action，还要通过 submission criteria，并在提交时进行确定性检查；Agent 还需额外明确工具范围与运行身份。
- 服务账号、Prompt 边界、NOT 条件等常见缺口可能绕过既有权限设计，因此应把权限纳入业务决策模型，并在接入生产前逐项核验。

## 要点

- 企业 AI 的权限不是 can_use_ai=true，而是“以谁的身份，对哪个对象，看哪些属性，调用什么工具，在什么条件下执行哪一个动作”。
- 一次受控动作牵涉定义与实例两类权限：本体资源的管理权限，以及具体对象和具体属性值的可见性。
- 同一个 Passenger 可因对象安全策略和属性安全策略不同而呈现不同世界；受限属性在单元格层面可能显示为空值。
- 会看不等与会做：提交 Action 需要看到被编辑的对象类型、链接类型及相关数据，并通过该 Action 的 submission criteria。
- Palantir 建议新的对象类型默认只允许通过 Actions 编辑，把输入、校验、业务语义和留痕收口到同一授权边界。
- Agent 比普通应用多出工具范围和运行身份两道题；交互式 Agent、后台 Agent 与服务用户的责任不同，不能用超级服务账号抹平权限设计。
- 常见风险包括只管项目角色、只在界面隐藏按钮、把 Prompt 当安全边界、共用超级服务账号，以及通知/附件绕过权限；使用 NOT 条件做 submission criteria 也需谨慎。
- 接入生产前应核验 6 个问题：执行身份、可发现资源、对象与属性可见性、工具列表、自动执行与人工确认规则，以及最终记录能否还原身份、输入、决定、写回和外部副作用。
