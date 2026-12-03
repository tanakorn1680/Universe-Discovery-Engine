import tempfile
import unittest
from pathlib import Path

from world_intelligence.store import EvidenceStore
from world_intelligence.triage import SignalCandidate, triage_candidate


class SignalTriageTests(unittest.TestCase):
    def setUp(self):
        self.candidate = SignalCandidate(
            title="New public data release",
            kind="opportunity",
            domain="technology",
            rationale="A verified source published a new dataset that may support a low-cost service.",
            evidence_refs=("a" * 64,),
            assessed_at="2026-12-03T12:00:00+00:00",
            impact=4,
            urgency=3,
            actionability=4,
            reversibility=5,
            analyst_note="Analyst assessment for review only.",
        )

    def test_transparent_score_and_review_gate(self):
        result = triage_candidate(self.candidate)
        self.assertEqual(result["triage_score"], 3.9)
        self.assertEqual(result["priority"], "normal_review")
        self.assertTrue(result["human_review_required"])
        self.assertIn("not probabilities", result["decision_policy"])

    def test_high_priority_is_only_review_priority(self):
        candidate = SignalCandidate(**{
            **self.candidate.__dict__,
            "impact": 5, "urgency": 5, "actionability": 5, "reversibility": 5,
        })
        result = triage_candidate(candidate)
        self.assertEqual(result["priority"], "high_review")
        self.assertTrue(result["human_review_required"])

    def test_invalid_dimension_and_evidence_are_rejected(self):
        with self.assertRaises(ValueError):
            triage_candidate(SignalCandidate(**{**self.candidate.__dict__, "impact": 6}))
        with self.assertRaises(ValueError):
            triage_candidate(SignalCandidate(**{**self.candidate.__dict__, "evidence_refs": ()}))

    def test_timestamp_must_be_timezone_aware(self):
        with self.assertRaises(ValueError):
            triage_candidate(SignalCandidate(**{**self.candidate.__dict__, "assessed_at": "2026-12-03T12:00:00"}))

    def test_store_is_idempotent_and_content_addressed(self):
        with tempfile.TemporaryDirectory() as temporary:
            store = EvidenceStore(Path(temporary) / "store")
            first = store.save_signal_candidate(self.candidate)
            second = store.save_signal_candidate(self.candidate)
            self.assertTrue(first["created"])
            self.assertFalse(second["created"])
            self.assertEqual(first["candidate_id"], second["candidate_id"])
            self.assertTrue((Path(temporary) / "store" / first["path"]).exists())


if __name__ == "__main__":
    unittest.main()
