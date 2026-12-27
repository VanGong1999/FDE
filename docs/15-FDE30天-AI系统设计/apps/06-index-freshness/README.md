# 应用 06 · 让 RAG 不再引用已删除文档

策略在源处被删除，并且助手会停止引用它，即使它的块仍在索引中。

[阅读案例](../../02-engineering/recipes/1-knowledge-systems/06-index-freshness/README.md)

## 运行与测试

在本章根目录下进入 `apps/06-index-freshness`，再执行以下命令。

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
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 什么算作删除以及时间预算 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 爬行时间、重建陈旧性、嵌入成本 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 来源、稳定 ID、文档注册表 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 更改捕获、双通道队列、逻辑删除、搜索时的注册表检查 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 栽一个事实，改文件，再问 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 与断路器协调、应答缓存、恢复备份 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 门、一次一个源、回滚 |

示例数据均为虚构，代码仅供教学使用。
