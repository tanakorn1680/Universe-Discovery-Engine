import unittest

from world_intelligence.changes import detect_changes


def record(version, snapshot, title, description, observed_at):
    return {
        "source_id": "source-a",
        "external_id": "item-1",
        "version": version,
        "raw_snapshot_sha256": snapshot,
        "snapshot_retrieved_at": observed_at,
        "item": {
            "guid": "item-1",
            "title": title,
            "link": "https://example.org/item-1",
            "description": description,
            "published_at": "2026-12-03T00:00:00+00:00",
        },
    }


class ChangeDetectionTests(unittest.TestCase):
    def test_first_seen_item_is_not_reported_as_change(self):
        rows = [record("v1", "a" * 64, "Original", "Text", "2026-12-03T00:00:00+00:00")]
        self.assertEqual(detect_changes(rows), [])

    def test_detects_revision_and_cites_both_snapshots(self):
        rows = [
            record("v1", "a" * 64, "Original", "Text", "2026-12-03T00:00:00+00:00"),
            record("v2", "b" * 64, "Updated", "Text", "2026-12-03T01:00:00+00:00"),
        ]
        changes = detect_changes(rows)
        self.assertEqual(len(changes), 1)
        self.assertEqual(changes[0]["changed_fields"], {
            "title": {"before": "Original", "after": "Updated"}
        })
        self.assertEqual(changes[0]["before_evidence"], "a" * 64)
        self.assertEqual(changes[0]["after_evidence"], "b" * 64)
        self.assertIn("not inferred", changes[0]["interpretation"])

    def test_ignores_duplicate_versions(self):
        row = record("v1", "a" * 64, "Original", "Text", "2026-12-03T00:00:00+00:00")
        duplicate_snapshot = {**row, "raw_snapshot_sha256": "b" * 64,
                              "snapshot_retrieved_at": "2026-12-03T01:00:00+00:00"}
        self.assertEqual(detect_changes([row, duplicate_snapshot]), [])

    def test_tracks_multiple_successive_revisions(self):
        rows = [
            record("v2", "b" * 64, "Second", "Text", "2026-12-03T02:00:00+00:00"),
            record("v1", "a" * 64, "First", "Text", "2026-12-03T01:00:00+00:00"),
            record("v3", "c" * 64, "Third", "Changed", "2026-12-03T03:00:00+00:00"),
        ]
        changes = detect_changes(rows)
        self.assertEqual(len(changes), 2)
        self.assertEqual(changes[0]["changed_fields"]["title"]["after"], "Second")
        self.assertEqual(changes[1]["changed_fields"]["description"]["after"], "Changed")

    def test_rejects_records_without_evidence_lineage(self):
        row = record("v1", "a" * 64, "Title", "Text", "2026-12-03T00:00:00+00:00")
        del row["raw_snapshot_sha256"]
        with self.assertRaisesRegex(ValueError, "provenance"):
            detect_changes([row])


if __name__ == "__main__":
    unittest.main()
