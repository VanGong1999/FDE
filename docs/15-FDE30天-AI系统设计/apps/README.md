# 配套应用与运行指南

每篇[案例](../02-engineering/recipes/README.md)都有一个配套应用，原计划截至 12 月 30 日每天同步更新。各应用使用相同结构，读懂一个就能举一反三。

```
step1_clarify.py        将需求写成代码
step2_numbers.py        负载、成本与关键数字
step3_data.py           数据与访问权限
step4_request_path.py   设计的核心流程
step5_evals.py          验证效果
step6_failures.py       处理故障
step7_rollout.py        发布门槛、阶段与回滚
app.py                  运行全部七步
test_app.py             自动化测试
```

## 运行示例

Python 3.9 或更高版本。无需安装其他依赖。

```bash
cd apps/01-answer-framework
```

```bash
python3 app.py
```

```bash
python3 -m unittest -v
```

## 接入真实模型

默认情况下，每个应用都使用模型的小型离线替代品，因此每次结果都是相同的，并且不需要任何成本。调用 Claude（需要 Python 3.10 或更高版本，并从你的帐户中计费）：

```bash
pip install anthropic
```

```bash
export ANTHROPIC_API_KEY=your-key
```

```bash
FDE_LIVE=1 python3 app.py
```

设置 `FDE_MODEL` 可切换模型。调用代码见 [common/llm.py](common/llm.py)。

应用仅供教学，数据均为虚构，外部系统在内存中模拟。
