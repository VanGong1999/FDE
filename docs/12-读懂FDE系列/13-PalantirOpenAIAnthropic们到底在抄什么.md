# 读懂 FDE（十三）：Palantir、OpenAI、Anthropic 们到底在“抄”什么

> 作者：AI打工人小伊 · 2026-09-04 发布 · [微信公众号原文](https://mp.weixin.qq.com/s/xudWenFLwc43NAEsWOYG4Q)  
> 原文为微信公众号「AI打工人小伊」作品，此处为离线存档版（正文与原文逐字校验一致）。

大家好，我是 **AI 打工人小伊**，长期关注并参与企业 AI 转型与落地。

今天做个假设，你是一家大企业的 CIO，一周听了六场 AI 方案会。

Palantir 说，先用 Ontology 把数据、逻辑、动作和权限连起来；OpenAI 说，Agent 需要业务上下文、评估和清晰边界；Anthropic 反复提安全、可靠与可审计。

Sierra 派 Agent Engineer 与客户一起做生产 Agent，并尝试按结果收费；Decagon 说要让每一次 zero-to-one 为下一次积累；Harvey 则从律所的真实工作流出发，把产品、治理和采用绑在一起。

六家公司用了六套语言，却都把工程师向客户现场推近了一步。

他们是在复制 Palantir 吗？

我的答案是：只复制了一个骨架，但长出了完全不同的器官。

[上一篇，我们讲了 FDE 如何把现场解法变成手册、组件和平台。](https://mp.weixin.qq.com/s?__biz=MjM5MDExNTY2Nw==&mid=2447771761&idx=1&sn=04a064aa1983bc131c7be2be0837037b&scene=21#wechat_redirect)这一篇，我们把六家公司放到同一张图上，看看他们究竟在复用什么、对什么负责。

![](./images/art13-01.webp)

FDE（Forward Deployed Engineer，前线部署工程师）并没有全球统一的岗位说明。

有的团队写生产代码，有的更像产品经理；有的长期运营客户结果，有的从第一天就准备交接。名称相同，不等于责任相同。

我会用四个问题拆解一家公司的 FDE 模式。

**底座：** 下一个客户可以直接复用什么？是数据平台、模型、Agent 运行时，还是某个行业工作流？

**现场：** 谁有权同时改代码、流程和验收标准？如果现场人只能提工单，反馈会慢到失真。

**责任：** 团队对什么结果负责？是上线、活跃使用、完成任务，还是最终业务收益？

**回流：** 现场的什么证据，会真正改变产品、模型、测试集或交付手册？

少任何一格，FDE 都可能变成一个昂贵的“现场补丁队”。

## Palantir：先有平台，再让现场改造平台

Palantir 是这条路的原型。

它的底座不是一个模型，而是 AIP、Foundry、Apollo 与 Ontology 组成的企业级平台。数据连接、业务逻辑、工作流、权限和发布被放到共通架构里，上层应用再按客户任务组合。

Palantir 把 FDE 称为“人类版反向传播”：现场工程师尽可能靠近问题，与核心工程团队一起合成反馈，再把新能力发布回平台。

这条路适合跨系统、强权限、流程不标准的运营问题。它很强，也很重。如果没有能吸收现场知识的通用底座，照抄 Palantir 的驻场形式，往往只会复制成本。

## OpenAI：现场问题要一直回到模型

OpenAI 的起点不同。它最重要的资产是前沿模型，所以 FDE 的学习回路不能只停在客户应用层。

OpenAI 当前的 FDE 职位说明把责任写得很完整：从问题发现、技术定界、系统设计、构建，一直到生产发布。成功不是 Demo 好看，而是生产采用、对工作流的可测影响，以及能否产生改变产品和模型路线的 eval 反馈。

Frontier 又补上了另一块底座：给 Agent 接入业务上下文、工具、评估、身份和权限。官方把 FDE 描述为客户与 OpenAI Research 之间的直接连线：一个 Agent 为什么在采购流程失败，不只会产生一个应用补丁，还可能变成模型评估和研究问题。

2026 年 5 月，OpenAI 还宣布建立独立的 Deployment Company。这不能证明所有企业都该组建庞大部署队伍，却说明了一件事：对模型公司而言，部署已不是售后，而是研究与产品战略的一部分。

## Anthropic：把安全和可复用部署一起放大

Anthropic 也已经建立自有 FDE 团队。它对现场产物写得很具体：生产应用、MCP server、sub-agent 和 agent skill。但同一份职位说明也强调，这些交付必须符合安全与可靠性要求，重复出现的部署方法要被编码后带回产品和工程团队。

更值得看的是，Anthropic 并不只想用自己的人做现场交付。

在与 DXC 的官方合作中，DXC 计划通过 Anthropic Academy 培训和认证数以万计的 FDE，把 Claude 带进银行、航空、保险、制造和政府等受监管系统。这是计划目标，不是已经完成的人数。

它代表了一条“认证生态”路线：模型公司守住模型、安全标准和技术赋能，系统集成商带来遗留系统、行业流程和长期运维能力。前者单独做不了后者，后者也不能只拿一张模型证书就宣称自己会落地。

![](./images/art13-02.webp)

## Sierra 和 Decagon：同样做 Agent，复利点不同

Sierra 和 Decagon 都是 AI-native 客户服务公司，现场单元都要把 Agent 接入客户的政策、API 和日常运营。但他们对交付的设计不同。

Sierra 把这类人称为 Agent Engineer。官方文章描述的标准配置，是每次部署配一名 Agent Engineer （Delta） 和一名 Product Manager（Echo），他们负责把 journey design 变成 Agent 代码，接入客户系统，再与运营团队回看真实会话、持续迭代。

Sierra 的责任还被结果定价进一步拉长。如果一次客户问题没有被解决，在许多情况下就不收费。这使厂商有动力在上线后继续优化。官方也承认，无法清晰定义结果时，需要混合计价。

Decagon 的关键词是 Agent Development。它把目标拆成两件事：先把一个 Agent 从零做到上线，真正解决业务问题；再把这个过程里的人工作业，变成下一个客户不用重做的能力。

简单说，Sierra 用“按结果收费”逼着自己长期运营结果；Decagon 把“定制工程不断减少”当成产品路线。两家都在做 FDE 式交付，一家更强调运营闭环，另一家更强调把前线工作自助化。

## Harvey：垂直领域的底座，是专业判断

Harvey 的路线又不一样。

在法律场景里，问题不只是模型会不会生成文字。同一份合同审查，不同法域、客户类型、执业规范和风险偏好都会改变“好答案”。这些差异不是一个通用数据平台自然就会有的。

Harvey 目前的公开职位说明里，战略客户产品经理要与 FDE 和客户团队一起做工作流发现、实施、测试和优化，同时把定制部署变成整个垂直行业可复用的产品、定价和商业框架。

它的产品也在增加使用分析、工作流管理和治理控制。原因很现实：律师偶尔打开一次 AI，不等于专业工作已经改变。谁在什么工作流里使用，组织如何审批和复用 playbook，这些都是交付的一部分。

垂直领域最重要的复用资产，可能不是一个通用组件，而是被编码、测试、管理起来的专业判断。

![](./images/art13-03.webp)

## 企业该选哪条路？先找“未知”

读完六家公司，很容易得出一个错误结论：我也应该招几个全栈工程师，改名叫 FDE。

岗位名是最不重要的部分。真正需要选的，是未知主要出现在哪里。

如果未知在跨系统数据、权限与操作流程，先补能被复用的平台底座，再让现场团队拼装业务。

如果未知在模型的能力边界，必须让真实失败样本回到 eval 和模型选型，不要把所有问题都包装成提示词调整。

如果未知藏在高频任务的长尾例外里，要用真实运营数据和会话回放迭代 Agent，同时把可控结果与收费单元对齐。

如果未知是专业判断、责任和行业规范，先把一个垂直领域做深。这时候追求跨行业的通用平台，很可能会失去最值钱的细节。

这四条路可以组合，却不能混成一团。企业要清楚自己现在的第一断点，否则会用最贵的人，去填一个本该由产品解决的坑。

## 不采购这六家公司，也可以建立内部 FDE 回路

对很多国内企业来说，现实问题不是“选哪家”，而是现有供应商、信创环境、数据边界和预算决定了，自己必须拼出一条路。

假设一家制造企业要做设备异常 Agent，它不需要先成立一个“FDE 中心”。

更小的起点是一个三人小队：一名懂生产系统的工程师，一名能说清设备、工单和维修流程的业务骨干，再加一名能管评估、权限和发布的产品责任人。

他们只承诺一个结果：在八周内，让夜班工程师对一类高频异常的判断与处置时间下降。

现场中新发现的异常案例进入评估集；重复的数据映射进入连接模板；业务规则由设备团队与 AI 团队共同管理。八周后，小队交接日常运行，只保留产品回流和高风险升级。

这就是一个内部 FDE 回路。它没有高调的岗位名，但四格都存在：可复用底座、跨职能现场小队、可量化责任，以及回到评估和产品的学习。

![](./images/art13-04.webp)

## 六家公司，最不该抄的是组织图

那些公开材料能证明的，是六家公司如何描述自己的产品与交付方法。它们不能独立证明某一家的效果一定比另一家好。

更重要的是，这六家公司都有很强的底座：平台、模型、Agent 系统或垂直产品。如果一家公司没有任何可复用的东西，只是把原来的实施团队改名 FDE，结果不会自动改变。

还有一类问题本来就不需要 FDE：流程稳定、需求明确、系统边界已经标准化。这时候，一个好用的标准产品、一份清楚文档，或一支客户成功团队，都可能比高成本工程师驻场更有效。

FDE 最适合的，是问题重要、现场信息缺失，而且每次解决后真能让下一次更容易的地方。

所以，别问“我们要不要学 Palantir”。

先问四件事：我们复用什么，谁真正进现场，对什么结果负责，现场学习最终改变了什么。

答不出这四题，岗位叫什么都没用。

下一篇，我们回到国内企业现场：在买断、项目制、强定制和弱数据基础里，FDE 究竟是交付革命，还是驻场外包的新马甲？

## 参考来源

[1] FDE Guidance Book：https://github.com/xdash/FDE-the-Guidance-Book-of-Forward-Deployed-Engineer/blob/main/

[2] Palantir：Architecture Center Overview  
https://www.palantir.com/docs/foundry/architecture-center/overview

[3] OpenAI：Forward Deployed Engineer  
https://openai.com/careers/forward-deployed-engineer-(fde)-sf-san-francisco/

[4] OpenAI：Introducing Frontier  
https://openai.com/index/introducing-openai-frontier/

[5] OpenAI：OpenAI Deployment Company  
https://openai.com/index/openai-launches-the-deployment-company/

[6] Anthropic：Forward Deployed Engineer  
https://job-boards.greenhouse.io/anthropic/jobs/5302966008

[7] Anthropic × DXC  
https://www.anthropic.com/news/dxc-anthropic-alliance

[8] Sierra：Meet the AI agent engineer  
https://sierra.ai/uk/blog/meet-the-ai-agent-engineer

[9] Sierra：Shipping and scaling AI agents  
https://sierra.ai/uk/blog/shipping-and-scaling-ai-agents

[10] Sierra：Outcome-based pricing for AI Agents  
https://sierra.ai/blog/outcome-based-pricing-for-ai-agents

[11] Decagon：Introducing Agent Development  
https://decagon.ai/blog/how-decagon-is-redefining-forward-deployment

[12] Harvey：Staff Product Manager, New Verticals  
https://www.harvey.ai/company/careers/2cbe13b9-a44b-47d3-abb8-45d9a98b05f6

[13] Harvey：Governance Controls  
https://www.harvey.ai/blog/harveys-governance-controls

## 摘要

- 本文以 CIO 视角对比 Palantir、OpenAI、Anthropic、Sierra、Decagon 和 Harvey 六家 AI 公司的现场交付与 FDE 模式。
- 作者提出用底座、现场、责任、回流四个问题拆解 FDE 模式，强调岗位名称不等于责任结构。
- Palantir 依赖平台底座和现场反向传播，OpenAI 强调现场问题回流到模型与 eval，Anthropic 兼顾安全可复用与认证生态。
- Sierra 通过按结果收费拉长运营责任，Decagon 把定制工程产品化，Harvey 则深耕法律领域的专业判断。
- 企业应定位主要未知，选择平台、模型、运营或垂直路线，并可用三人小队建立最小内部 FDE 回路。

## 要点

- FDE 没有全球统一岗位说明，有的写生产代码，有的做产品管理、长期运营或准备交接。
- 拆解 FDE 模式需回答四件事：可复用底座、现场权限、责任结果、反馈回流。
- Palantir 将 FDE 称为“人类版反向传播”，其底座包括 AIP、Foundry、Apollo 与 Ontology。
- OpenAI 将 FDE 定位为客户与 OpenAI Research 的直接连线，成功包括生产采用和能改变产品/模型路线的 eval 反馈。
- Anthropic 的现场产物包括生产应用、MCP server、sub-agent 和 agent skill，强调安全可靠与可复用部署。
- Anthropic 与 DXC 计划通过 Anthropic Academy 培训认证数以万计的 FDE，但这是计划目标，不是已完成人数。
- Sierra 按结果定价，客户问题未解决在许多情况下不收费；标准配置为 Agent Engineer（Delta）和 Product Manager（Echo）。
- Decagon 的目标是把每次 zero-to-one 变成下一个客户可复用的能力，使定制工程不断减少。
