import unittest
from decimal import Decimal

from world_intelligence.bot_exchange import fetch_daily_exchange_rates, normalize_daily_exchange_response


SAMPLE = {
    "result": {"data": {"data_detail": [{
        "period": "2026-12-01", "currency_id": "USD",
        "buying_sight": "33.7431000", "buying_transfer": "33.8292000",
        "selling": "34.1558000", "mid_rate": "33.9925000"
    }]}}
}


class BotExchangeTests(unittest.TestCase):
    def test_normalizes_response_without_float_rounding(self):
        rows = normalize_daily_exchange_response(SAMPLE)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["external_id"], "2026-12-01:USD")
        self.assertEqual(Decimal(rows[0]["rates"]["mid_rate"]), Decimal("33.9925000"))
        self.assertEqual(rows[0]["unit"], "THB per 1 unit of foreign currency")

    def test_rejects_unexpected_response_shape(self):
        with self.assertRaisesRegex(ValueError, "result.data.data_detail"):
            normalize_daily_exchange_response({"unexpected": []})

    def test_request_is_bounded_and_passes_parameters(self):
        captured = {}
        def fake_fetcher(url, **kwargs):
            captured["url"] = url
            captured.update(kwargs)
            return SAMPLE
        rows = fetch_daily_exchange_rates("2026-12-01", "2026-12-02", "usd",
                                          api_key="dummy", fetcher=fake_fetcher)
        self.assertEqual(len(rows), 1)
        self.assertEqual(captured["params"]["currency"], "USD")
        self.assertEqual(captured["params"]["start_period"], "2026-12-01")
        self.assertEqual(captured["api_key"], "dummy")

    def test_rejects_ranges_over_31_days_and_bad_currency(self):
        with self.assertRaises(ValueError):
            fetch_daily_exchange_rates("2026-01-01", "2026-02-01", fetcher=lambda *a, **k: self.fail())
        with self.assertRaises(ValueError):
            fetch_daily_exchange_rates("2026-12-01", "2026-12-01", "US", fetcher=lambda *a, **k: self.fail())


if __name__ == "__main__":
    unittest.main()
