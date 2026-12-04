import json
import tempfile
import unittest
from pathlib import Path

from world_intelligence.models import SourceSpec
from world_intelligence.run import run_once
from world_intelligence.store import EvidenceStore
from world_intelligence.tpso_cpi import fetch_tpso_json, ingest_tpso_cpi


class TpsoCpiTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = SourceSpec(
            source_id="tpso-thailand-monthly-cpi",
            url="https://index-api.tpso.go.th/OpenApi/Cpig/Month",
            publisher="Trade Policy and Strategy Office, Ministry of Commerce",
            domain="thai-cost-of-living-and-prices",
            license="Official public statistics; reuse terms have not yet been confirmed; internal evaluation only pending review.",
            terms_url="https://www.tpso.go.th/en/economic-data/consumer-price-index",
            documentation_url="https://index.tpso.go.th/document/cpig/post-month",
            enabled=True,
            update_interval_minutes=1440,
        )
        self.master = {
            "types": [{"code": "TG", "name": "Thailand"}],
            "commodities": [{"code": "00000", "name": "All items", "level": 1}],
            "dataAvailablePeriods": [
                {"periodType": "month", "yearBase": 2566, "startPeriod": 1, "startYear": 2519,
                 "endPeriod": 9, "endYear": 2569}
            ],
        }
        self.rows = [{
            "type": "TG", "typeName": "Thailand", "commodityCode": "00000",
            "commodityNameTH": "All items", "month": 9, "year": 2569,
            "yearBase": 2566, "index": 108.4, "change": 0.2,
            "changeYear": 0.8, "changeAVG": 0.5, "level": 0,
            "createdAt": "2026-10-01T00:00:00",
        }]

    def tearDown(self):
        self.temp.cleanup()

    def test_latest_period_and_observations_are_stored_idempotently(self):
        calls = []
        def fetcher(url, method="GET", body=None):
            calls.append((url, method, body))
            return self.master if method == "GET" else self.rows
        store = EvidenceStore(self.root / "store")
        first = ingest_tpso_cpi(self.source, store, fetcher=fetcher)
        second = ingest_tpso_cpi(self.source, store, fetcher=fetcher)
        self.assertEqual(first["period"], "2569-09")
        self.assertEqual(first["year_base"], 2566)
        self.assertEqual(first["items_seen"], 1)
        self.assertEqual(first["items_added"], 1)
        self.assertEqual(second["items_added"], 0)
        self.assertEqual(calls[1][2], {
            "yearBase": 2566, "year": 2569, "month": 9, "type": "TG", "commodities": []
        })
        record = json.loads(next((self.root / "store" / "records").glob("*.json")).read_text())
        self.assertEqual(record["item"]["cpi_index"], 108.4)
        self.assertEqual(record["item"]["change_year"], 0.8)
        self.assertEqual(record["raw_snapshot_sha256"], first["snapshot_sha256"])

    def test_rejects_bad_master_data(self):
        with self.assertRaises(ValueError):
            ingest_tpso_cpi(self.source, EvidenceStore(self.root / "store"), fetcher=lambda *_args, **_kwargs: {})

    def test_rejects_period_mismatch(self):
        rows = json.loads(json.dumps(self.rows))
        rows[0]["month"] = 8
        calls = iter([self.master, rows])
        with self.assertRaises(ValueError):
            ingest_tpso_cpi(self.source, EvidenceStore(self.root / "store"),
                            fetcher=lambda *_args, **_kwargs: next(calls))

    def test_rejects_non_numeric_index(self):
        rows = json.loads(json.dumps(self.rows))
        rows[0]["index"] = "108.4"
        calls = iter([self.master, rows])
        with self.assertRaises(ValueError):
            ingest_tpso_cpi(self.source, EvidenceStore(self.root / "store"),
                            fetcher=lambda *_args, **_kwargs: next(calls))

    def test_rejects_non_national_rows(self):
        rows = json.loads(json.dumps(self.rows))
        rows[0]["type"] = "CC"
        calls = iter([self.master, rows])
        with self.assertRaises(ValueError):
            ingest_tpso_cpi(self.source, EvidenceStore(self.root / "store"),
                            fetcher=lambda *_args, **_kwargs: next(calls))

    def test_transport_rejects_unapproved_host_and_method(self):
        with self.assertRaises(ValueError):
            fetch_tpso_json("https://example.org/OpenApi/Cpig/Month")
        with self.assertRaises(ValueError):
            fetch_tpso_json("https://index-api.tpso.go.th/OpenApi/Cpig/Month", method="DELETE")

    def test_runner_dispatches_tpso_adapter(self):
        registry = self.root / "sources.json"
        source = SourceSpec(**{**self.source.to_dict(), "enabled": True})
        registry.write_text(json.dumps({"sources": [source.to_dict()]}))
        calls = iter([self.master, self.rows])
        results = run_once(registry, self.root / "runner-store",
                           fetcher=lambda *_args, **_kwargs: next(calls))
        self.assertEqual(results[0]["status"], "ok")
        self.assertEqual(results[0]["items_added"], 1)


if __name__ == "__main__":
    unittest.main()
