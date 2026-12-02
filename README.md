# 园区配送机器人工单派发与回执跟踪系统

为园区物料配送工单生成 Open-RMF 调度请求，关联取送站点、货品、请求号与平台任务号。接单、拒单和未回执工单保留在同一结果中，便于调度人员复查派发进度。

## 系统源码

系统采用 [rmf_demos](https://github.com/open-rmf/rmf_demos/tree/879e614db6c1041ca12f502e81f03f73d744eeda) 的源码快照，点击下列目录或文件即可查看实现。

- [车队适配](rmf_demos_fleet_adapter)
- [任务调度](rmf_demos_tasks)
- [仿真启动](rmf_demos_gz)
- [场景地图](rmf_demos_maps)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `delivery.py`](project-extensions/fleet-delivery-dispatch/delivery.py)**

[扩展说明、输入样例及运行步骤](project-extensions/fleet-delivery-dispatch/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/fleet-delivery-dispatch`。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。

