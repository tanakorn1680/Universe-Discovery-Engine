import json
import tempfile
import unittest
from pathlib import Path

from world_intelligence.entities import EntityCatalog, EntitySpec
from world_intelligence.linking import link_store_records
from world_intelligence.store import EvidenceStore


class OfflineEntityLinkingTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = EvidenceStore(self.temp.name)
        self.catalog = EntityCatalog([
            EntitySpec("bot", "organization", "Bank of Thailand", ("BOT", "ธนาคารแห่งประเทศไทย")),
            EntitySpec("usd", "currency", "US dollar", ("USD",)),
        ])

    def save_record(self, title, external_id="item-1"):
        return self.store.save_record({
            "record_type": "source_item",
            "source_id": "source-a",
            "external_id": external_id,
            "raw_snapshot_sha256": "b" * 64,
            "item": {"title": title, "description": ""},
        })

    def test_persists_mentions_with_evidence_and_transformation_lineage(self):
        self.save_record("BOT publishes USD data")
        result = link_store_records(self.store, self.catalog)
        self.assertEqual(result["records_scanned"], 1)
        self.assertEqual(result["mentions_found"], 2)
        self.assertEqual(result["mentions_created"], 2)
        files = list((Path(self.temp.name) / "entity_mentions").glob("*.json"))
        rows = [json.loads(path.read_text(encoding="utf-8")) for path in files]
        self.assertEqual({row["entity_id"] for row in rows}, {"bot", "usd"})
        self.assertTrue(all(row["evidence_sha256"] == "b" * 64 for row in rows))
        self.assertTrue(all(row["transformation_version"] == "1" for row in rows))

    def test_repeated_run_is_idempotent(self):
        self.save_record("BOT publishes USD data")
        first = link_store_records(self.store, self.catalog)
        second = link_store_records(self.store, self.catalog)
        self.assertEqual(first["mentions_created"], 2)
        self.assertEqual(second["mentions_created"], 0)
        self.assertEqual(second["mentions_total"], 2)

    def test_new_record_version_adds_new_evidence_linked_mentions(self):
        self.save_record("BOT publishes USD data", "item-1")
        self.save_record("BOT revises USD data", "item-2")
        result = link_store_records(self.store, self.catalog)
        self.assertEqual(result["records_scanned"], 2)
        self.assertEqual(result["mentions_found"], 4)
        self.assertEqual(result["mentions_created"], 4)

    def test_corrupt_stored_record_fails_closed(self):
        (self.store.records_dir / "broken.json").write_text("{", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "unreadable"):
            link_store_records(self.store, self.catalog)


if __name__ == "__main__":
    unittest.main()
