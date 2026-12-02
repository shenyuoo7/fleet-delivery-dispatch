import unittest

from delivery import prepare_delivery, correlate_receipts


class DeliveryTest(unittest.TestCase):
    def plan(self):
        return prepare_delivery("W-01", 2, 1234, ("kitchen", "coke_dispenser"),
                                ("bedroom_1", "coke_ingestor_bedroom_1"), "box", 1)

    def test_order_maps_to_dispatch_request(self):
        plan = self.plan()
        self.assertEqual(plan["request_id"], "delivery_W-01_2")
        payload = plan["json_msg"]
        self.assertEqual(payload["type"], "dispatch_task_request")
        self.assertEqual(payload["request"]["description"]["pickup"], {
            "place": "kitchen", "handler": "coke_dispenser",
            "payload": [{"sku": "box", "quantity": 1}],
        })

    def test_response_replay_and_missing_receipt(self):
        plan = self.plan()
        other = prepare_delivery("W-02", 1, 1234, ("source", "out"), ("dest", "in"), "box", 1)
        receipt = {"request_id": plan["request_id"], "json_msg": '{"success":true,"state":{"booking":{"id":"delivery.dispatch-1"}}}'}
        results = correlate_receipts([plan, other], [receipt, receipt])
        self.assertEqual([item["status"] for item in results], ["accepted", "no_response"])
        self.assertEqual(results[0]["booking_id"], "delivery.dispatch-1")

    def test_conflicting_receipts_are_rejected(self):
        plan = self.plan()
        receipt = {"request_id": plan["request_id"], "json_msg": {"success": False}}
        other = {**receipt, "json_msg": {"success": True, "state": {"booking": {"id": "a"}}}}
        with self.assertRaises(ValueError):
            correlate_receipts([plan], [receipt, other])
