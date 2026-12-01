"""Build RMF demo delivery requests and correlate recorded API responses."""
import argparse
import json
import re
from pathlib import Path


def prepare_delivery(work_order, attempt, timestamp_ms, pickup, dropoff, sku, quantity):
    if not isinstance(work_order, str) or not re.fullmatch(r"[A-Za-z0-9-]+", work_order):
        raise ValueError("work_order must contain only ASCII letters, digits or hyphens")
    for label, value, minimum in (("attempt", attempt, 1), ("timestamp_ms", timestamp_ms, 0),
                                  ("quantity", quantity, 1)):
        if type(value) is not int or value < minimum:
            raise ValueError(f"{label} must be an integer >= {minimum}")
    if not isinstance(sku, str) or not sku.strip():
        raise ValueError("sku must be nonempty")

    stations = {}
    for role, station in (("pickup", pickup), ("dropoff", dropoff)):
        if (not isinstance(station, (list, tuple)) or len(station) != 2
                or not all(isinstance(item, str) and item.strip() for item in station)):
            raise ValueError(f"{role} requires [place, handler]")
        place, handler = station
        stations[role] = {
            "place": place, "handler": handler, "payload": [{"sku": sku, "quantity": quantity}],
        }
    return {
        "work_order": work_order,
        "attempt": attempt,
        "request_id": f"delivery_{work_order}_{attempt}",
        "json_msg": {
            "type": "dispatch_task_request",
            "request": {
                "category": "delivery",
                "requester": "portfolio_work_orders",
                "unix_millis_request_time": timestamp_ms,
                "unix_millis_earliest_start_time": timestamp_ms,
                "description": stations,
            },
        },
    }


def correlate_receipts(plans, receipts):
    plans_by_id = {}
    for plan in plans:
        request_id = plan["request_id"]
        if request_id in plans_by_id:
            raise ValueError(f"duplicate work order attempt {request_id}")
        plans_by_id[request_id] = {
            "request_id": request_id, "work_order": plan["work_order"],
            "attempt": plan["attempt"], "status": "no_response", "booking_id": None,
        }

    seen = {}
    for receipt in receipts:
        request_id = receipt["request_id"]
        if request_id not in plans_by_id:
            continue
        payload = receipt["json_msg"]
        if isinstance(payload, str):
            payload = json.loads(payload)
        if type(payload.get("success")) is not bool:
            raise ValueError(f"invalid response for {request_id}")
        if request_id in seen and seen[request_id] != payload:
            raise ValueError(f"conflicting responses for {request_id}")
        seen[request_id] = payload
        record = plans_by_id[request_id]
        record["status"] = "accepted" if payload["success"] else "rejected"
        if payload["success"]:
            booking = payload.get("state", {}).get("booking", {}).get("id")
            if not isinstance(booking, str) or not booking:
                raise ValueError(f"missing booking id for {request_id}")
            record["booking_id"] = booking
        elif "errors" in payload:
            record["errors"] = payload["errors"]
    return list(plans_by_id.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work_orders", type=Path)
    parser.add_argument("--responses", type=Path)
    args = parser.parse_args()
    data = json.loads(args.work_orders.read_text(encoding="utf-8"))
    plans = [prepare_delivery(**row) for row in data]
    if args.responses:
        receipts = json.loads(args.responses.read_text(encoding="utf-8"))
        output = correlate_receipts(plans, receipts)
    else:
        output = [{**plan, "json_msg": json.dumps(plan["json_msg"])} for plan in plans]
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
