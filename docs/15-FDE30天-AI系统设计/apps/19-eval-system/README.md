# 应用 19 · 为每天更新提示词的团队设计评测系统

在相同的 600 个用例上比较新旧提示词。只要触碰红线，或通过数净减少至少 12 个，就阻止发布。另用 10 条故意写错的提示词检验拦截机制。

[阅读案例](../../02-engineering/recipes/4-evals-and-safety/19-eval-system/README.md)

## 运行与测试

在本章根目录下进入 `apps/19-eval-system`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

如需改用 Claude，请参阅 [接入真实模型](../README.md)。实时运行仅使用 20 个案例。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 从不列出正在测试的提示 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 为什么 200 个案例还不够、配对样本量、每次运行成本 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 基准评测集，擦洗个人细节 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 配对运行、代码检查、判断、门控 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 种子回归、判断校准、不稳定用例 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 覆盖范围差距、调整测试、判断交换、覆盖 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 报告、警告、阻止以及谁可以推翻 |

所有用例均为合成数据。这是一个教学应用，而不是生产代码。
