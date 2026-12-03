import tempfile
import unittest
from pathlib import Path

from world_intelligence.models import SourceSpec
from world_intelligence.rss import ingest_rss, parse_rss
from world_intelligence.store import EvidenceStore


FEED = b"""<?xml version='1.0' encoding='UTF-8'?>
<rss version='2.0'><channel><title>Example</title>
<item><title>Public notice</title><link>https://example.org/notice/1</link><guid>notice-1</guid><pubDate>Wed, 02 Dec 2026 08:00:00 GMT</pubDate><description>Test item</description></item>
</channel></rss>"""


class WorldIntelligenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.store = EvidenceStore(self.temp.name)
        self.source = SourceSpec(
            source_id="example-public-feed",
            url="https://example.org/feed.xml",
            publisher="Example Publisher",
            domain="public-information",
            license="Review source terms before production use",
        )

    def tearDown(self):
        self.temp.cleanup()

    def test_source_requires_https_and_terms(self):
        invalid = SourceSpec("bad", "http://example.org/feed", "P", "D", "unknown")
        with self.assertRaises(ValueError):
            invalid.validate()
        missing_terms = SourceSpec("bad2", "https://example.org/feed", "P", "D", "")
        with self.assertRaises(ValueError):
            missing_terms.validate()

    def test_parse_rss_extracts_item_and_normalizes_date(self):
        items = parse_rss(FEED)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["guid"], "notice-1")
        self.assertEqual(items[0]["published_at"], "2026-12-02T08:00:00+00:00")

    def test_ingestion_is_idempotent_and_preserves_raw_snapshot(self):
        fetcher = lambda url: FEED
        first = ingest_rss(self.source, self.store, fetcher)
        second = ingest_rss(self.source, self.store, fetcher)
        self.assertEqual(first["items_added"], 1)
        self.assertEqual(second["items_added"], 0)
        self.assertEqual(first["snapshot_sha256"], second["snapshot_sha256"])
        raw_files = list((Path(self.temp.name) / "raw").rglob("*.bin"))
        metadata_files = list((Path(self.temp.name) / "raw").rglob("*.json"))
        record_files = list((Path(self.temp.name) / "records").glob("*.json"))
        self.assertEqual(len(raw_files), 1)
        self.assertEqual(len(metadata_files), 1)
        self.assertEqual(len(record_files), 1)

    def test_disabled_source_is_not_fetched(self):
        disabled = SourceSpec("disabled", "https://example.org/feed", "P", "D", "terms", enabled=False)
        result = ingest_rss(disabled, self.store, lambda url: self.fail("fetch must not run"))
        self.assertTrue(result["skipped"])


if __name__ == "__main__":
    unittest.main()
