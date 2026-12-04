import hashlib
import json
import tempfile
import unittest
from datetime import datetime, timezone, timedelta
from pathlib import Path

from world_intelligence.briefing import build_daily_brief, render_markdown, summarize_thailand_macro, summarize_thailand_cpi
from world_intelligence.models import SourceSpec
from world_intelligence.store import EvidenceStore


class DailyBriefTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.store_path = self.root / "store"
        self.registry_path = self.root / "sources.json"
        self.source = SourceSpec(
            source_id="usgs-earthquakes-past-day",
            url="https://example.org/feed",
            publisher="Example",
            domain="earth-science",
            license="public domain",
            terms_url="https://example.org/terms",
            enabled=True,
            update_interval_minutes=60,
        )
        self.registry_path.write_text(json.dumps({"sources": [self.source.to_dict()]}))
        self.now = datetime.now(timezone.utc) + timedelta(minutes=1)

    def tearDown(self):
        self.temporary.cleanup()

    def _add_record(self, store, external_id, title, observed_at, snapshot):
        metadata = store.save_snapshot(self.source, snapshot)
        item = {
            "title": title,
            "link": "https://example.org/event/" + external_id,
            "guid": external_id,
            "description": "test event",
            "published_at": observed_at.isoformat(),
        }
        version = hashlib.sha256(json.dumps(item, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        store.save_record({
            "record_type": "source_item",
            "source_id": self.source.source_id,
            "external_id": external_id,
            "version": version,
            "item": item,
            "raw_snapshot_sha256": metadata["sha256"],
            "snapshot_retrieved_at": metadata["retrieved_at"],
            "raw_snapshot_path": metadata["raw_path"],
        })

    def test_brief_contains_health_events_and_evidence_linked_revisions(self):
        store = EvidenceStore(self.store_path)
        old = self.now - timedelta(minutes=20)
        self._add_record(store, "quake-1", "M 4.1 - Test region", old, b"snapshot one")
        self._add_record(store, "quake-1", "M 4.2 - Test region", old + timedelta(minutes=2), b"snapshot two")
        brief = build_daily_brief(self.registry_path, self.store_path, now=self.now)
        self.assertTrue(brief["source_health"]["operational"])
        self.assertEqual(len(brief["recent_source_revisions"]), 1)
        self.assertEqual(brief["earthquakes"]["records_analyzed"], 2)
        self.assertIn("before_evidence", brief["recent_source_revisions"][0])
        markdown = render_markdown(brief)
        self.assertIn("Daily Intelligence Brief", markdown)
        self.assertIn("Interpretation limits", markdown)
        self.assertIn("M4.2", markdown)

    def test_first_seen_items_are_not_reported_as_revisions(self):
        store = EvidenceStore(self.store_path)
        self._add_record(store, "quake-1", "M 3.2 - Test region", self.now, b"snapshot one")
        brief = build_daily_brief(self.registry_path, self.store_path, now=self.now)
        self.assertEqual(brief["recent_source_revisions"], [])

    def test_empty_store_is_explicitly_not_operational(self):
        brief = build_daily_brief(self.registry_path, self.store_path, now=self.now)
        self.assertFalse(brief["source_health"]["operational"])
        self.assertEqual(brief["earthquakes"]["records_analyzed"], 0)
        self.assertEqual(brief["recent_source_revisions"], [])

    def test_macro_summary_selects_latest_non_null_observation_per_indicator(self):
        records = self.store_path / "records"
        records.mkdir(parents=True)
        base = {
            "record_type": "indicator_observation",
            "source_id": "world-bank-thailand-macro-indicators",
            "raw_snapshot_sha256": "a" * 64,
            "item": {
                "indicator_code": "FP.CPI.TOTL.ZG",
                "indicator": "Inflation, consumer prices (annual %)",
                "year": "2023", "value": 1.2, "unit": "",
                "source_url": "https://api.worldbank.org/example",
            },
        }
        (records / "old.json").write_text(json.dumps(base))
        newer = json.loads(json.dumps(base))
        newer["item"]["year"] = "2024"
        newer["item"]["value"] = 0.4
        newer["raw_snapshot_sha256"] = "b" * 64
        (records / "new.json").write_text(json.dumps(newer))
        result = summarize_thailand_macro(self.store_path)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["year"], "2024")
        self.assertEqual(result[0]["value"], 0.4)

    def test_cpi_summary_selects_latest_national_all_items_observation(self):
        records = self.store_path / "records"
        records.mkdir(parents=True)
        def record(name, year, month, value, evidence):
            payload = {
                "record_type": "indicator_observation",
                "source_id": "tpso-thailand-monthly-cpi",
                "created_at": f"{year:04d}-{month:02d}-02T00:00:00+00:00",
                "raw_snapshot_sha256": evidence * 64,
                "item": {
                    "region_code": "TG", "commodity_code": "00000",
                    "commodity": "รวมทุกรายการ", "year": year, "month": month,
                    "year_base": 2566, "cpi_index": value,
                    "change": 0.2, "change_year": 0.8, "change_average": 0.5,
                    "source_url": "https://index-api.tpso.go.th/OpenApi/Cpig/Month",
                },
            }
            (records / name).write_text(json.dumps(payload, ensure_ascii=False))
        record("old.json", 2569, 9, 108.1, "a")
        record("new.json", 2569, 10, 108.4, "b")
        record("regional.json", 2569, 11, 109.0, "c")
        regional = json.loads((records / "regional.json").read_text())
        regional["item"]["region_code"] = "CC"
        (records / "regional.json").write_text(json.dumps(regional, ensure_ascii=False))
        result = summarize_thailand_cpi(self.store_path)
        self.assertEqual(result["period"], "2569-10")
        self.assertEqual(result["cpi_index"], 108.4)
        self.assertEqual(result["evidence_sha256"], "b" * 64)

    def test_rejects_naive_report_time(self):
        with self.assertRaises(ValueError):
            build_daily_brief(self.registry_path, self.store_path, now=datetime(2026, 12, 3, 12))


if __name__ == "__main__":
    unittest.main()
