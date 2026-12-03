import json
import tempfile
import unittest
from pathlib import Path

from world_intelligence.claims import Claim
from world_intelligence.store import EvidenceStore


SNAPSHOT = "a" * 64
CREATED = "2026-12-03T10:00:00+07:00"


class ClaimTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.store = EvidenceStore(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_observed_claim_requires_evidence_and_timezone(self):
        claim = Claim("The feed reports a rate.", "observed", (SNAPSHOT,), CREATED)
        self.assertEqual(claim.to_dict()["status"], "observed")
        with self.assertRaisesRegex(ValueError, "evidence snapshot"):
            Claim("Unsupported statement", "observed", (), CREATED).validate()
        with self.assertRaisesRegex(ValueError, "timezone"):
            Claim("No timezone", "reported", (SNAPSHOT,), "2026-12-03T10:00:00").validate()

    def test_unknown_status_and_bad_evidence_reference_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "status"):
            Claim("Claim", "fact", (SNAPSHOT,), CREATED).validate()
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            Claim("Claim", "reported", ("not-a-hash",), CREATED).validate()

    def test_confidence_is_reserved_for_forecasts(self):
        with self.assertRaisesRegex(ValueError, "only allowed for forecasts"):
            Claim("Reported claim", "reported", (SNAPSHOT,), CREATED, confidence=0.8).validate()
        with self.assertRaisesRegex(ValueError, "between 0 and 1"):
            Claim("Forecast", "forecast", (SNAPSHOT,), CREATED, confidence=1.2,
                  horizon="30 days", resolution_criteria="Compare with published result").validate()

    def test_forecast_requires_horizon_and_resolution_criteria(self):
        with self.assertRaisesRegex(ValueError, "horizon and resolution"):
            Claim("Forecast", "forecast", (SNAPSHOT,), CREATED, confidence=0.6).validate()

    def test_claim_storage_is_content_addressed_and_idempotent(self):
        claim = Claim("The feed reports a rate.", "reported", (SNAPSHOT,), CREATED)
        first = self.store.save_claim(claim)
        second = self.store.save_claim(claim)
        self.assertTrue(first["created"])
        self.assertFalse(second["created"])
        self.assertEqual(first["claim_id"], second["claim_id"])
        saved = json.loads((Path(self.temp.name) / first["path"]).read_text(encoding="utf-8"))
        self.assertEqual(saved["evidence_refs"], [SNAPSHOT])

    def test_forecast_is_stored_with_explicit_resolution(self):
        claim = Claim("Rate remains above threshold.", "forecast", (SNAPSHOT,), CREATED,
                      confidence=0.65, horizon="30 days",
                      resolution_criteria="Use the official 30-day published series")
        result = self.store.save_claim(claim)
        self.assertTrue(result["created"])


if __name__ == "__main__":
    unittest.main()
