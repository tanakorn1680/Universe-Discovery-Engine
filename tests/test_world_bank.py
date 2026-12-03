import json
import tempfile
import unittest
from pathlib import Path

from world_intelligence.models import SourceSpec
from world_intelligence.run import run_once
from world_intelligence.store import EvidenceStore
from world_intelligence.world_bank import fetch_world_bank, ingest_world_bank


class WorldBankTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.source = SourceSpec(
            source_id="world-bank-thailand-macro-indicators",
            url="https://api.worldbank.org/v2/country/TH/indicator/NY.GDP.MKTP.KD.ZG;FP.CPI.TOTL.ZG;SL.UEM.TOTL.ZS",
            publisher="World Bank",
            domain="thai-economy-and-labor",
            license="dataset-specific terms; attribution required",
            terms_url="https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets",
            documentation_url="https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api",
            enabled=True,
            update_interval_minutes=1440,
        )
        self.payload = [
            {"page": 1, "pages": 1, "per_page": 100, "total": 3},
            [
                {"indicator": {"id": "NY.GDP.MKTP.KD.ZG", "value": "GDP growth (annual %)"},
                 "country": {"id": "TH", "value": "Thailand"}, "date": "2024", "value": 2.5,
                 "unit": "", "obs_status": "", "sourceNote": "GDP growth note",
                 "sourceOrganization": "World Bank"},
                {"indicator": {"id": "FP.CPI.TOTL.ZG", "value": "Inflation, consumer prices (annual %)"},
                 "country": {"id": "TH", "value": "Thailand"}, "date": "2024", "value": 0.4,
                 "unit": "", "obs_status": "", "sourceNote": "", "sourceOrganization": "World Bank"},
                {"indicator": {"id": "SL.UEM.TOTL.ZS", "value": "Unemployment, total"},
                 "country": {"id": "TH", "value": "Thailand"}, "date": "2024", "value": 1.0,
                 "unit": "", "obs_status": "", "sourceNote": "", "sourceOrganization": "ILO"},
            ],
        ]

    def tearDown(self):
        self.temporary.cleanup()

    def test_ingestion_normalizes_three_macro_indicators_and_is_idempotent(self):
        store = EvidenceStore(self.root / "store")
        calls = []
        def fetcher(url, params):
            calls.append((url, params))
            return self.payload
        first = ingest_world_bank(self.source, store, fetcher=fetcher)
        second = ingest_world_bank(self.source, store, fetcher=fetcher)
        self.assertEqual(first["items_seen"], 3)
        self.assertEqual(first["items_added"], 3)
        self.assertEqual(second["items_added"], 0)
        self.assertEqual(calls[0][1], {"format": "json", "source": 2, "mrnev": 5, "per_page": 100})
        records = list((self.root / "store" / "records").glob("*.json"))
        self.assertEqual(len(records), 3)
        decoded = [json.loads(path.read_text()) for path in records]
        self.assertEqual({item["item"]["indicator_code"] for item in decoded}, {
            "NY.GDP.MKTP.KD.ZG", "FP.CPI.TOTL.ZG", "SL.UEM.TOTL.ZS"
        })

    def test_rejects_unexpected_country_or_indicator(self):
        payload = json.loads(json.dumps(self.payload))
        payload[1][0]["country"]["id"] = "US"
        with self.assertRaises(ValueError):
            ingest_world_bank(self.source, EvidenceStore(self.root / "store"), fetcher=lambda *_: payload)

    def test_rejects_unexpected_pagination(self):
        payload = json.loads(json.dumps(self.payload))
        payload[0]["pages"] = 2
        with self.assertRaises(ValueError):
            ingest_world_bank(self.source, EvidenceStore(self.root / "store"), fetcher=lambda *_: payload)

    def test_rejects_non_numeric_observation(self):
        payload = json.loads(json.dumps(self.payload))
        payload[1][0]["value"] = "unknown"
        with self.assertRaises(ValueError):
            ingest_world_bank(self.source, EvidenceStore(self.root / "store"), fetcher=lambda *_: payload)

    def test_fetch_transport_rejects_unapproved_host(self):
        with self.assertRaises(ValueError):
            fetch_world_bank("https://example.org/v2/country/TH")

    def test_runner_dispatches_world_bank_adapter(self):
        registry = self.root / "sources.json"
        registry.write_text(json.dumps({"sources": [self.source.to_dict()]}))
        results = run_once(registry, self.root / "runner-store", fetcher=lambda *_: self.payload)
        self.assertEqual(results[0]["status"], "ok")
        self.assertEqual(results[0]["items_added"], 3)


if __name__ == "__main__":
    unittest.main()
