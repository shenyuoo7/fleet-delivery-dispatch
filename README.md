# 园区配送机器人工单派发与回执跟踪系统

为园区物料配送工单生成 Open-RMF 调度请求，关联取送站点、货品、请求号与平台任务号。接单、拒单和未回执工单保留在同一结果中，便于调度人员复查派发进度。

## 核对派工请求与接单回执

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/fleet-delivery-dispatch
python delivery.py work_orders.json --responses responses.json
python -B -m unittest discover -s . -v
```

离线回放两张工单，第一张收到两次相同的接单回执，结果中只关联一个调度任务。第二张始终没有收到回执，仍留在待跟进的工单清单中。

## 实现与文档

- [查看核心源码 · delivery.py](project-extensions/fleet-delivery-dispatch/delivery.py)
- [车队适配](rmf_demos_fleet_adapter) · [任务调度](rmf_demos_tasks) · [仿真启动](rmf_demos_gz) · [场景地图](rmf_demos_maps)
- [接口、输入格式与示例](project-extensions/fleet-delivery-dispatch/IMPLEMENTATION.md)

## 开源组件与许可

Open-RMF Demos 提供配送场景、任务接口和车队适配。 [Open-RMF Demos 固定版本](https://github.com/open-rmf/rmf_demos/tree/879e614db6c1041ca12f502e81f03f73d744eeda) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
