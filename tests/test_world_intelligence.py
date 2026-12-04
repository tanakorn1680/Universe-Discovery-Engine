import json
import tempfile
import unittest
from pathlib import Path

from world_intelligence.models import SourceSpec
from world_intelligence.registry import load_sources
from world_intelligence.rss import ingest_rss, parse_rss
from world_intelligence.run import inspect_sources, run_once
from world_intelligence.store import EvidenceStore


FEED = b"""<?xml version='1.0' encoding='UTF-8'?>
<rss version='2.0'><channel><title>Example</title>
<item><title>Public notice</title><link>https://example.org/notice/1</link><guid>notice-1</guid><pubDate>Wed, 02 Dec 2026 08:00:00 GMT</pubDate><description>Test item</description></item>
</channel></rss>"""

RDF_FEED = b"""<?xml version='1.0' encoding='UTF-8'?>
<rdf:RDF xmlns:rdf='http://www.w3.org/1999/02/22-rdf-syntax-ns#'
 xmlns='http://purl.org/rss/1.0/' xmlns:dc='http://purl.org/dc/elements/1.1/'>
 <channel><title>Daily rates</title><items><rdf:Seq>
 <rdf:li rdf:resource='https://example.org/rates/usd'/>
 <rdf:li rdf:resource='https://example.org/rates/eur'/>
 </rdf:Seq></items></channel>
 <item rdf:about='https://example.org/rates/usd'><title>USD rate</title>
 <link>https://example.org/rates/usd</link><description>Daily rate</description>
 <dc:date>2026-12-02T08:00:00Z</dc:date></item>
</rdf:RDF>"""

ATOM_FEED = b"""<?xml version='1.0' encoding='UTF-8'?>
<feed xmlns='http://www.w3.org/2005/Atom'><entry><title>New release</title>
<id>tag:example.org,2026:1</id><link href='https://example.org/release/1'/>
<summary>Summary</summary><updated>2026-12-02T08:00:00Z</updated></entry></feed>"""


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

    def test_parse_rss2_extracts_item_and_normalizes_date(self):
        items = parse_rss(FEED)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["guid"], "notice-1")
        self.assertEqual(items[0]["published_at"], "2026-12-02T08:00:00+00:00")

    def test_parse_rss1_rdf_feed(self):
        items = parse_rss(RDF_FEED)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["guid"], "https://example.org/rates/usd")
        self.assertEqual(items[0]["published_at"], "2026-12-02T08:00:00+00:00")

    def test_parse_atom_feed(self):
        items = parse_rss(ATOM_FEED)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["link"], "https://example.org/release/1")
        self.assertEqual(items[0]["published_at"], "2026-12-02T08:00:00+00:00")

    def test_ingestion_is_idempotent_and_preserves_raw_snapshot(self):
        fetcher = lambda url: FEED
        first = ingest_rss(self.source, self.store, fetcher)
        second = ingest_rss(self.source, self.store, fetcher)
        self.assertEqual(first["items_added"], 1)
        self.assertEqual(second["items_added"], 0)
        self.assertEqual(first["snapshot_sha256"], second["snapshot_sha256"])
        first_snapshot = self.store.save_snapshot(self.source, FEED)
        second_snapshot = self.store.save_snapshot(self.source, FEED)
        self.assertEqual(first_snapshot["retrieved_at"], second_snapshot["retrieved_at"])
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

    def test_registry_rejects_duplicate_ids(self):
        path = Path(self.temp.name) / "sources.json"
        entry = self.source.to_dict()
        path.write_text(json.dumps({"sources": [entry, entry]}), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate source_id"):
            load_sources(path)

    def test_runner_isolates_source_failures(self):
        path = Path(self.temp.name) / "sources.json"
        good = self.source.to_dict()
        bad = {**good, "source_id": "second-source", "url": "https://example.org/other.xml"}
        path.write_text(json.dumps({"sources": [good, bad]}), encoding="utf-8")
        calls = []
        def fetcher(url):
            calls.append(url)
            if url.endswith("other.xml"):
                raise TimeoutError("source timeout")
            return FEED
        results = run_once(path, Path(self.temp.name) / "run-store", fetcher)
        self.assertEqual([x["status"] for x in results], ["ok", "error"])
        self.assertEqual(len(calls), 2)

    def test_source_readiness_reports_configured_sources_without_network(self):
        registry = Path(__file__).resolve().parents[1] / "config" / "sources.json"
        report = inspect_sources(registry)
        self.assertTrue(report["operational"])
        self.assertEqual(report["ready_count"], 1)
        self.assertEqual(report["disabled_count"], 3)
        self.assertFalse(report["network_checked"])
        statuses = {item["source_id"]: item["status"] for item in report["sources"]}
        self.assertEqual(statuses["usgs-earthquakes-past-day"], "ready")
        self.assertEqual(statuses["world-bank-thailand-macro-indicators"], "disabled")
        self.assertEqual(statuses["tpso-thailand-monthly-cpi"], "disabled")
        self.assertEqual(statuses["bot-daily-fx-rates-legacy-rss"], "disabled")

    def test_usgs_atom_source_is_enabled_and_uses_official_feed(self):
        registry = Path(__file__).resolve().parents[1] / "config" / "sources.json"
        sources = load_sources(registry)
        usgs = [source for source in sources if source.source_id == "usgs-earthquakes-past-day"]
        self.assertEqual(len(usgs), 1)
        self.assertTrue(usgs[0].enabled)
        self.assertTrue(usgs[0].url.endswith("/summary/all_day.atom"))
        self.assertEqual(usgs[0].update_interval_minutes, 5)

    def test_bot_candidate_is_valid_but_disabled(self):
        registry = Path(__file__).resolve().parents[1] / "config" / "sources.json"
        candidates = load_sources(registry)
        bot = [source for source in candidates if source.source_id == "bot-daily-fx-rates-legacy-rss"]
        self.assertEqual(len(bot), 1)
        self.assertFalse(bot[0].enabled)
        self.assertEqual(bot[0].url, "https://www.bot.or.th/App/RSS/fxrate-all.xml")


if __name__ == "__main__":
    unittest.main()
