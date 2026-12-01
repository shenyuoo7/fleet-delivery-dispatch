# delivery

Run the synthetic home-scene dispatch example from the repo root.

```bash
python portfolio/delivery.py portfolio/work_orders.json
python portfolio/delivery.py portfolio/work_orders.json --responses portfolio/responses.json
python -B -m unittest discover -s portfolio -v
```

The request shape follows `rmf_demos_tasks/rmf_demos_tasks/dispatch_delivery.py`. Feed the emitted `request_id` and serialized `json_msg` into an `rmf_task_msgs/msg/ApiRequest` via a ROS adapter and export matching responses with those two fields for replay. The generated id identifies a work order attempt in this tool. RMF dispatcher acceptance and booking ID do not establish physical pickup or dropoff. Offline fixtures simulate responses and contain no ROS runtime evidence.

Upstream contract reference: [rmf_demos_tasks/rmf_demos_tasks/dispatch_delivery.py 与 rmf_api_msgs dispatch_task_response.json](https://github.com/open-rmf/rmf_demos/tree/879e614db6c1041ca12f502e81f03f73d744eeda).
