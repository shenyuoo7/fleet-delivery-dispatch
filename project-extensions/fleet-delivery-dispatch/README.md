# 园区配送机器人工单派发与回执跟踪系统

为园区物料配送工单生成 Open-RMF 调度请求，关联取送站点、货品、请求号与平台任务号。接单、拒单和未回执工单保留在同一结果中，便于调度人员复查派发进度。

**[查看核心源码 · `delivery.py`](delivery.py)**

[test_portfolio.py](test_portfolio.py) · [responses.json](responses.json) · [work_orders.json](work_orders.json)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python delivery.py work_orders.json --responses responses.json
python -B -m unittest discover -s . -v
```

## 验证范围

离线回放两张工单，第一张收到两次相同的接单回执，结果中只关联一个调度任务。第二张始终没有收到回执，仍留在待跟进的工单清单中。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 rmf_demos。[来源与对应版本](UPSTREAM.md)
