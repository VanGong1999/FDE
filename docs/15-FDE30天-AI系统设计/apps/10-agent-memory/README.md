# 应用 10 · 为 3,000 名销售人员的助手设计记忆系统

副驾驶会记住每个客户的事实和每个代表的习惯，用新值替换旧值，并且从不将一个客户的笔记加载到另一个客户的电子邮件中。

[阅读案例](../../02-engineering/recipes/2-agents/10-agent-memory/README.md)

## 运行与测试

在本章根目录下进入 `apps/10-agent-memory`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

要使用 Claude 而不是离线替身来起草和提取，请参阅 [接入真实模型](../README.md)。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 每段记忆谁拥有，什么不能交叉 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 每个帐户的注释、保留真实数量的注释、成本 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 具有过期和删除功能的范围内、键控的记录 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 帐户在代码中解析、访问检查、加载、写入范围检查 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 跨账户金丝雀、删除探针、中毒 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 储存下来，接触叶子 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 先在shadow中写入，然后读取 |

示例数据均为虚构，代码仅供教学使用。
