import json
import tempfile
import unittest
from pathlib import Path

from world_intelligence.entities import EntityCatalog, EntitySpec, link_store_records
from world_intelligence.store import EvidenceStore


class EntityLinkingTests(unittest.TestCase):
    def setUp(self):
        self.catalog = EntityCatalog([
            EntitySpec("bot", "organization", "Bank of Thailand", ("BOT", "ธนาคารแห่งประเทศไทย")),
            EntitySpec("usd", "currency", "US dollar", ("USD", "ดอลลาร์สหรัฐ")),
        ])
        self.snapshot = "a" * 64

    def record(self, title, description=""):
        return {
            "record_id": "record-1",
            "source_id": "source-a",
            "external_id": "item-1",
            "raw_snapshot_sha256": self.snapshot,
            "item": {"title": title, "description": description},
        }

    def test_links_curated_aliases_case_insensitively_with_provenance(self):
        mentions = self.catalog.link_records([
            self.record("BOT updates USD reference data", "ธนาคารแห่งประเทศไทยเผยแพร่ข้อมูล")
        ])
        self.assertEqual({row["entity_id"] for row in mentions}, {"bot", "usd"})
        bot = next(row for row in mentions if row["entity_id"] == "bot" and row["field"] == "title")
        self.assertEqual(bot["matched_alias"], "BOT")
        self.assertEqual(bot["evidence_sha256"], self.snapshot)
        self.assertEqual(bot["record_id"], "record-1")

    def test_does_not_match_substrings_inside_words(self):
        mentions = self.catalog.link_records([self.record("BOTanical research and XUSD")])
        self.assertEqual(mentions, [])

    def test_rejects_ambiguous_aliases(self):
        with self.assertRaisesRegex(ValueError, "ambiguous entity alias"):
            EntityCatalog([
                EntitySpec("one", "company", "Alpha", ("A",)),
                EntitySpec("two", "company", "Beta", ("a",)),
            ])

    def test_rejects_duplicate_ids(self):
        with self.assertRaisesRegex(ValueError, "duplicate entity_id"):
            EntityCatalog([
                EntitySpec("same", "company", "Alpha"),
                EntitySpec("same", "company", "Beta"),
            ])

    def test_rejects_missing_or_invalid_evidence_hash(self):
        record = self.record("BOT")
        record["raw_snapshot_sha256"] = "not-a-hash"
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            self.catalog.link_records([record])

    def test_links_stored_records_and_persists_mentions_idempotently(self):
        with tempfile.TemporaryDirectory() as folder:
            store = EvidenceStore(folder)
            store.save_record({
                "source_id": "source-a", "external_id": "item-1",
                "raw_snapshot_sha256": self.snapshot,
                "item": {"title": "BOT updates USD reference data", "description": ""},
            })
            first = link_store_records(store, self.catalog)
            second = link_store_records(store, self.catalog)
        self.assertEqual(first, {"records_scanned": 1, "mentions_found": 2, "mentions_added": 2})
        self.assertEqual(second, {"records_scanned": 1, "mentions_found": 2, "mentions_added": 0})

    def test_mention_store_rejects_bad_evidence_hash(self):
        with tempfile.TemporaryDirectory() as folder:
            store = EvidenceStore(folder)
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                store.save_entity_mention({
                    "entity_id": "bot", "source_id": "source-a",
                    "external_id": "item-1", "evidence_sha256": "bad",
                })

    def test_loads_catalog_from_json(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "entities.json"
            path.write_text(json.dumps({"entities": [
                {"entity_id": "usd", "entity_type": "currency", "name": "US dollar", "aliases": ["USD"]}
            ]}), encoding="utf-8")
            loaded = EntityCatalog.from_file(path)
        self.assertEqual(loaded.entities[0].entity_id, "usd")


if __name__ == "__main__":
    unittest.main()
