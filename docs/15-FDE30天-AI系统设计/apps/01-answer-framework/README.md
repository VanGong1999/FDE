# 应用 01 · 为 8,000 名现场技师设计 HVAC 维修助手

技术人员询问故障代码并获得编号的步骤，每个步骤都引用其来源的手册页。

[阅读案例](../../02-engineering/recipes/1-knowledge-systems/01-answer-framework/README.md)

## 运行与测试

在本章根目录下进入 `apps/01-answer-framework`，再执行以下命令。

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
| 1. 需求澄清 | [step1_clarify.py](step1_clarify.py) | 要求和超出范围的内容 |
| 2. 量级估算 | [step2_numbers.py](step2_numbers.py) | 请求、每次请求的成本、收支平衡 |
| 3. 数据与权限 | [step3_data.py](step3_data.py) | 按品牌访问、替换页面的公告、删除个人详细信息 |
| 4. 请求路径 | [step4_request_path.py](step4_request_path.py) | 过滤搜索、生成、引文和警告检查 |
| 5. 效果评测 | [step5_evals.py](step5_evals.py) | 基准评测集，零失误安全门 |
| 6. 故障模式 | [step6_failures.py](step6_failures.py) | 不匹配、无信号、模型不可用 |
| 7. 上线计划 | [step7_rollout.py](step7_rollout.py) | 影子、试点、逐步放量和回滚 |

示例数据均为虚构，代码仅供教学使用。
