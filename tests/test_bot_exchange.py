import json
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from world_intelligence.bot_exchange import (
    fetch_daily_exchange_rates, ingest_daily_exchange_rates, normalize_daily_exchange_response,
)
from world_intelligence.store import EvidenceStore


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
        self.assertEqual(rows[0]["unit"], "THB per 1 USD")
        self.assertEqual(rows[0]["quote_units"], 1)

    def test_normalizes_currency_quote_units(self):
        payload = {"result": {"data": {"data_detail": [
            {"period": "2026-12-01", "currency_id": "JPY", "mid_rate": "21.3603000"},
            {"period": "2026-12-01", "currency_id": "IDR", "mid_rate": "0.0021000"},
            {"period": "2026-12-01", "currency_id": "USD", "mid_rate": "33.9925000"},
        ]}}}
        rows = normalize_daily_exchange_response(payload)
        self.assertEqual([row["quote_units"] for row in rows], [100, 1000, 1])
        self.assertEqual(rows[0]["unit"], "THB per 100 JPY")
        self.assertEqual(rows[1]["unit"], "THB per 1000 IDR")
        self.assertEqual(rows[2]["unit"], "THB per 1 USD")

    def test_skips_empty_period_rows_from_no_data_windows(self):
        payload = {"result": {"data": {"data_detail": [
            {"period": "", "currency_id": "", "buying_sight": "", "mid_rate": ""},
            {"period": "2026-12-01", "currency_id": "USD", "mid_rate": "33.9925000"},
        ]}}}
        rows = normalize_daily_exchange_response(payload)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["event_time"], "2026-12-01")

    def test_rejects_unexpected_response_shape(self):
        with self.assertRaisesRegex(ValueError, "result.data.data_detail"):
            normalize_daily_exchange_response({"unexpected": []})

    def test_unverified_official_contract_blocks_default_live_transport(self):
        with self.assertRaisesRegex(RuntimeError, "OpenAPI contract is unverified"):
            fetch_daily_exchange_rates(
                "2026-12-01", "2026-12-01", api_key="dummy",
            )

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

    def test_ingestion_stores_raw_snapshot_and_provenance_idempotently(self):
        with tempfile.TemporaryDirectory() as root:
            store = EvidenceStore(root)
            calls = []
            def fake_fetcher(url, **kwargs):
                calls.append((url, kwargs))
                return SAMPLE
            first = ingest_daily_exchange_rates("2026-12-01", "2026-12-01", store, "USD", fetcher=fake_fetcher)
            second = ingest_daily_exchange_rates("2026-12-01", "2026-12-01", store, "USD", fetcher=fake_fetcher)
            self.assertEqual(first["records_received"], 1)
            self.assertEqual(first["records_added"], 1)
            self.assertEqual(second["records_added"], 0)
            self.assertEqual(first["snapshot_sha256"], second["snapshot_sha256"])
            self.assertEqual(len(calls), 2)
            raw = Path(root, first["raw_path"]).read_bytes()
            self.assertEqual(json.loads(raw), SAMPLE)
            record_files = list(Path(root, "records").glob("*.json"))
            self.assertEqual(len(record_files), 1)
            saved = json.loads(record_files[0].read_text(encoding="utf-8"))
            self.assertEqual(saved["snapshot_sha256"], first["snapshot_sha256"])
            self.assertEqual(saved["publisher"], "Bank of Thailand")
            self.assertEqual(saved["terms_url"], "https://portal.api.bot.or.th/terms")

    def test_corrected_snapshot_creates_new_record_version(self):
        with tempfile.TemporaryDirectory() as root:
            store = EvidenceStore(root)
            changed = json.loads(json.dumps(SAMPLE))
            changed["result"]["data"]["data_detail"][0]["mid_rate"] = "34.0000000"
            responses = iter([SAMPLE, changed])
            first = ingest_daily_exchange_rates("2026-12-01", "2026-12-01", store, fetcher=lambda *a, **k: next(responses))
            second = ingest_daily_exchange_rates("2026-12-01", "2026-12-01", store, fetcher=lambda *a, **k: next(responses))
            self.assertNotEqual(first["snapshot_sha256"], second["snapshot_sha256"])
            self.assertEqual(second["records_added"], 1)
            self.assertEqual(len(list(Path(root, "records").glob("*.json"))), 2)


if __name__ == "__main__":
    unittest.main()
