# 应用 05 · 在 Slack 中用 Text-to-SQL 查询零售销售数据

经理用简单的语言询问销售情况。模型选择一个定义的指标，代码编写 SQL、强制访问并放置数字。

[阅读案例](../../02-engineering/recipes/1-knowledge-systems/05-text-to-sql/README.md)

## 运行与测试

在本章根目录下进入 `apps/05-text-to-sql`，再执行以下命令。

Python 3.9 或更高版本。无需安装任何内容，也无需 API 密钥。

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

如需改用 Claude，请参阅 [接入真实模型](../README.md)。

## 七个步骤对应的代码

| 步骤 | 文件 | 它的作用 |
|---|---|---|
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 谁提出要求，什么超出范围 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 十六个可能的答案，模型成本，扫描成本 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 语义层、数据库中的行访问、零售日历 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 计划、解决、编译、验证、运行、回复 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 已知答案、要拒绝的问题、访问测试 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 缓存范围按访问、重播日志、通道回复确定 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 财务之门，每个指标一个开关 |

示例数据均为虚构，代码仅供教学使用。
