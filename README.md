# 园区配送机器人工单派发与回执跟踪系统

调度员需要知道哪张取送工单已被平台受理，哪张还在等回执。Open-RMF Demos 的配送请求描述取货地点、交接设备和货品，请求节点通过 ROS 2 的 `task_api_requests` 发送请求、从 `task_api_responses` 接收回执，车队适配器负责下发导航指令和读取机器人状态。这里的工单工具先把一张单取单送工单转换成调度请求，再用保存的 API 回执对账。离线样例的观测终点是平台接单，实际取货和签收还需要机器人与交接设备的反馈。

## 跟一张工单走一遍

`work_orders.json` 中，`W-01` 第一次派发要从 `kitchen` 的 `coke_dispenser` 取一件 `box`，交给 `bedroom_1` 的 `coke_ingestor_bedroom_1`。程序生成请求号 `delivery_W-01_1`，把取送双方各自的地点、设备和相同的货品数量写入 `json_msg`，任务类别为 `delivery`。工单的毫秒时间戳 1234 同时作为请求时间和最早开始时间。

请求号同时包含工单号和尝试次数，同一张工单再次派发时可以区分两次尝试。对账先为每个请求建立待回执记录，再按请求号处理输入。重复且内容相同的回执只产生一条结果，内容冲突会报错。拒单时保留回执中的 `errors`，接单时要求有平台任务号，方便调度员继续追踪。

## 从仓库根目录回放

使用 Python 3.11 或以上版本，以下命令分别打印派发请求、对账结果，再运行三个回归用例。

```sh
cd project-extensions/fleet-delivery-dispatch
python delivery.py work_orders.json
python delivery.py work_orders.json --responses responses.json
python -B -m unittest discover -s . -v
```

样例只有 `W-01` 的两条相同接单回执。结果中它的状态是 `accepted`，关联 `delivery.dispatch-1`。`W-02` 仍是 `no_response`，其 `booking_id` 为 `null`。
