# 应用 02 · 为银行的 1,000 万份文档设计权限感知搜索与问答

员工提出问题并得到仅根据他们可以打开的文档构建的引用答案。

[阅读案例](../../02-engineering/recipes/1-knowledge-systems/02-enterprise-search-permissions/README.md)

## 运行与测试

在本章根目录下进入 `apps/02-enterprise-search-permissions`，再执行以下命令。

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
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 失败关闭，丢失和锁定的一个回复 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 负载、成本、索引大小、一个人能看到多少 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 嵌套组、继承和拒绝访问、同步副本 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 检索内的权限过滤、复查、引文检查 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 泄漏测试、黄金组、指标与源对比 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 身份中断、共享缓存、过度共享文档 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 零泄漏门、分级逐步放量、每个源一个开关 |

示例数据均为虚构，代码仅供教学使用。
