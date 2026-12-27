# 应用 17 · 一周内完成 5 亿条商品信息的分类与改写

可重新启动的批处理管道：在清单中跟踪分片，检查每个输出是否存在虚构的事实，以及停止运行的预算上限。

[阅读案例](../../02-engineering/recipes/3-serving-and-cost/17-batch-pipeline/README.md)

## 运行与测试

在本章根目录下进入 `apps/17-batch-pipeline`，再执行以下命令。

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
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 已完成列表和未完成列表的定义 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 费率、为什么实时 API 太慢、账单 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 快照、分片、SQLite 清单、键控暂存写入 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | Orchestrator、批量 API、验证器、升级、预算上限 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 基准评测集、零发明事实、停止规则 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 仅重新运行缺少的内容或仅重新运行一个类别 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 金丝雀门，在旧文本旁边加载，跳过卖家编辑 |

批处理 API 在内存中通过八个组成的列表进行模拟。这是一个教学应用，而不是生产代码。
