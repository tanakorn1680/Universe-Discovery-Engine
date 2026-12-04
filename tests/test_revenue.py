import tempfile
import unittest
from pathlib import Path

from world_intelligence.revenue import RevenueEvent, RevenueLedger


class RevenueLedgerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.ledger = RevenueLedger(Path(self.temp.name) / "revenue")

    def tearDown(self):
        self.temp.cleanup()

    def test_idempotent_events_and_confirmed_net_revenue(self):
        events = [
            RevenueEvent("camp-a", "click", "2026-12-04T10:00:00+07:00"),
            RevenueEvent("camp-a", "conversion", "2026-12-04T10:01:00+07:00"),
            RevenueEvent("camp-a", "commission_confirmed", "2026-12-04T10:02:00+07:00", 12500),
            RevenueEvent("camp-a", "refund_confirmed", "2026-12-04T10:03:00+07:00", 2500),
            RevenueEvent("camp-a", "cost_incurred", "2026-12-04T10:04:00+07:00", 1000),
            RevenueEvent("camp-b", "commission_confirmed", "2026-12-04T10:05:00+07:00", 9000),
        ]
        for event in events:
            self.assertTrue(self.ledger.record(event)["created"])
            self.assertFalse(self.ledger.record(event)["created"])
        result = self.ledger.summary("camp-a")
        self.assertEqual(result["clicks"], 1)
        self.assertEqual(result["conversions"], 1)
        self.assertEqual(result["confirmed_commission_satang"], 12500)
        self.assertEqual(result["net_satang"], 9000)
        self.assertEqual(result["conversion_rate"], 1.0)
        self.assertTrue(result["income_is_confirmed_only"])

    def test_rejects_naive_timestamp_and_money_on_click(self):
        with self.assertRaises(ValueError):
            RevenueEvent("camp", "click", "2026-12-04T10:00:00").validate()
        with self.assertRaises(ValueError):
            RevenueEvent("camp", "click", "2026-12-04T10:00:00Z", 100).validate()

    def test_financial_event_requires_positive_integer_satang(self):
        with self.assertRaises(ValueError):
            RevenueEvent("camp", "commission_confirmed", "2026-12-04T10:00:00Z", 0).validate()
        with self.assertRaises(ValueError):
            RevenueEvent("camp", "refund_confirmed", "2026-12-04T10:00:00Z", 1.5).validate()


if __name__ == "__main__":
    unittest.main()
