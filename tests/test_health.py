import json
import tempfile
import unittest
from datetime import datetime, timezone, timedelta
from pathlib import Path

from world_intelligence.health import inspect_store
from world_intelligence.models import SourceSpec
from world_intelligence.store import EvidenceStore


class StoreHealthTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.store_path = self.root / "store"
        self.registry_path = self.root / "sources.json"
        self.source = SourceSpec(
            source_id="demo", url="https://example.org/feed", publisher="Example",
            domain="test", license="public", terms_url="https://example.org/terms",
            enabled=True, update_interval_minutes=10,
        )
        self._write_registry()

    def tearDown(self):
        self.temporary.cleanup()

    def _write_registry(self, source=None):
        source = source or self.source
        self.registry_path.write_text(json.dumps({"sources": [source.to_dict()]}))

    def test_never_ingested_source_is_reported(self):
        report = inspect_store(self.registry_path, self.store_path)
        self.assertEqual(report["sources"][0]["status"], "never_ingested")
        self.assertFalse(report["operational"])

    def test_recent_valid_snapshot_is_healthy(self):
        store = EvidenceStore(self.store_path)
        metadata = store.save_snapshot(self.source, b"<feed/>")
        retrieved = datetime.fromisoformat(metadata["retrieved_at"])
        report = inspect_store(self.registry_path, self.store_path, now=retrieved + timedelta(minutes=5))
        self.assertEqual(report["sources"][0]["status"], "healthy")
        self.assertTrue(report["operational"])

    def test_old_snapshot_is_stale(self):
        store = EvidenceStore(self.store_path)
        metadata = store.save_snapshot(self.source, b"<feed/>")
        retrieved = datetime.fromisoformat(metadata["retrieved_at"])
        report = inspect_store(self.registry_path, self.store_path, now=retrieved + timedelta(minutes=31))
        self.assertEqual(report["sources"][0]["status"], "stale")
        self.assertFalse(report["operational"])

    def test_explicit_data_freshness_threshold_overrides_poll_interval(self):
        monthly = SourceSpec(**{**self.source.to_dict(), "update_interval_minutes": 1440, "stale_after_minutes": 64800})
        self._write_registry(monthly)
        store = EvidenceStore(self.store_path)
        metadata = store.save_snapshot(monthly, b"monthly data")
        retrieved = datetime.fromisoformat(metadata["retrieved_at"])
        report = inspect_store(self.registry_path, self.store_path, now=retrieved + timedelta(days=20))
        self.assertEqual(report["sources"][0]["status"], "healthy")
        self.assertEqual(report["sources"][0]["stale_threshold_minutes"], 64800)

    def test_corrupted_raw_snapshot_is_integrity_error(self):
        store = EvidenceStore(self.store_path)
        metadata = store.save_snapshot(self.source, b"<feed/>")
        (self.store_path / metadata["raw_path"]).write_bytes(b"tampered")
        report = inspect_store(self.registry_path, self.store_path)
        self.assertEqual(report["sources"][0]["status"], "integrity_error")
        self.assertFalse(report["operational"])

    def test_disabled_source_does_not_make_store_non_operational(self):
        disabled = SourceSpec(**{**self.source.to_dict(), "enabled": False})
        self._write_registry(disabled)
        report = inspect_store(self.registry_path, self.store_path)
        self.assertEqual(report["sources"][0]["status"], "disabled")
        self.assertTrue(report["operational"])

    def test_rejects_snapshot_metadata_path_escape(self):
        store = EvidenceStore(self.store_path)
        metadata = store.save_snapshot(self.source, b"<feed/>")
        metadata_path = self.store_path / "raw" / "demo" / (metadata["sha256"] + ".json")
        saved = json.loads(metadata_path.read_text())
        saved["raw_path"] = "../../outside.bin"
        metadata_path.write_text(json.dumps(saved))
        report = inspect_store(self.registry_path, self.store_path)
        self.assertEqual(report["sources"][0]["status"], "integrity_error")

    def test_rejects_naive_check_time(self):
        with self.assertRaises(ValueError):
            inspect_store(self.registry_path, self.store_path, now=datetime(2026, 1, 1))


if __name__ == "__main__":
    unittest.main()
