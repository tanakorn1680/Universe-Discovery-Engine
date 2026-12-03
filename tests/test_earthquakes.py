import json
import tempfile
import unittest
from pathlib import Path

from world_intelligence.earthquakes import summarize_earthquakes


class EarthquakeSummaryTests(unittest.TestCase):
    def _write(self, root, name, title, source_id="usgs-earthquakes-past-day"):
        path = Path(root) / "records" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({
            "record_id": name,
            "source_id": source_id,
            "raw_snapshot_sha256": "a" * 64,
            "item": {
                "title": title,
                "published_at": "2026-12-03T10:00:00+00:00",
                "link": "https://example.org/event",
            },
        }), encoding="utf-8")

    def test_summarizes_magnitude_bands_and_preserves_evidence(self):
        with tempfile.TemporaryDirectory() as root:
            self._write(root, "one.json", "M 6.2 - 10 km E of Example")
            self._write(root, "two.json", "M 4.3 - 2 km N of Example")
            self._write(root, "three.json", "M 2.1 - Example region")
            self._write(root, "other.json", "M 9.9 - Other source", "other-source")
            result = summarize_earthquakes(root)
            self.assertEqual(result["records_analyzed"], 3)
            self.assertEqual(result["magnitude_bands"]["below_4"], 1)
            self.assertEqual(result["magnitude_bands"]["4_to_4_9"], 1)
            self.assertEqual(result["magnitude_bands"]["6_and_above"], 1)
            self.assertEqual(result["largest_magnitude"], 6.2)
            self.assertEqual(result["latest_events"][0]["evidence_sha256"], "a" * 64)
            self.assertIn("do not estimate", result["interpretation_limit"])

    def test_empty_store_returns_empty_summary(self):
        with tempfile.TemporaryDirectory() as root:
            result = summarize_earthquakes(root)
            self.assertEqual(result["records_analyzed"], 0)
            self.assertIsNone(result["largest_magnitude"])

    def test_limit_is_bounded(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError):
                summarize_earthquakes(root, 101)


if __name__ == "__main__":
    unittest.main()
