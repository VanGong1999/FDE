# 应用 25 · 从“我们想用 AI”到一小时内界定银行反欺诈项目范围

填写你在需求访谈中学到的内容并获得一页范围：客户数量中的问题、第一个用例、成功数量和 90 天计划。如果缺少号码、所有者、成本或后果，它会拒绝并列出要返回的问题。

[阅读案例](../../02-engineering/recipes/5-in-the-field/25-vague-ask-scope/README.md)

## 运行与测试

在本章根目录下进入 `apps/25-vague-ask-scope`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

要确定你自己的会议范围，请复制 [answers.example.json](answers.example.json)，编辑并运行：

```bash
python3 app.py my_answers.json
```

该示例是关于一个欺诈团队的，并且时间算术采用相同的形状：一个项目队列，其中大多数结果都很好。

如需改用 Claude，请参阅 [接入真实模型](../README.md)。只有示例警报摘要使用模型；范围本身就是简单的算术。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 发现的问题以及尚未解答的问题 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 时间去哪儿，对用例进行排名 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 每个所有者一个访问请求，结果标签 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 答案输入、一页范围或拒绝输出 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 没有捏造事实或判决，对照组 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 迟到，新问 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 90 天计划、不会做的事情清单、90 天的决定 |

示例数据均为虚构，代码仅供教学使用。
