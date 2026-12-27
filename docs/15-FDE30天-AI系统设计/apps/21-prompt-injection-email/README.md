# 应用 21 · 为可能收到攻击者来信的邮箱设计 AI 助手

这个应用中的模型是故意受骗的：它遵循隐藏在邮件中的说明。用代码编写的策略层仍然会阻止消息离开，因为它会检查允许谁接收文本。

[阅读案例](../../02-engineering/recipes/4-evals-and-safety/21-prompt-injection-email/README.md)

## 运行与测试

在本章根目录下进入 `apps/21-prompt-injection-email`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

如需改用 Claude，请参阅 [接入真实模型](../README.md)。真实的模型通常会抵制这些例子；政策层适用于不适用的时代。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 现有的工具和从未列出的工具 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 成本，以及一年预计会发生多少次劫持运行 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 主题、其允许的受众、收件人白名单 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 消毒剂、无工具读卡器、策略层、确认卡 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 攻击案例和金丝雀，门为零 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 安全呈现链接，不会从电子邮件写入内存 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 只读、草稿、单击发送、终止开关 |

示例数据均为虚构，代码仅供教学使用。
