import tempfile
import unittest
from pathlib import Path

from world_intelligence.opportunities import AffiliateOpportunity, OpportunityRegistry


def sample(**changes):
    values = dict(
        title="Compare low-cost cloud storage",
        audience_problem="People need a low-cost way to back up files",
        intended_audience="Thai students and independent creators",
        asset_type="comparison_guide",
        evidence_refs=("evidence:sha256:" + "a" * 64,),
        program_name="Example affiliate program",
        program_url="https://example.com/affiliate",
        terms_url="https://example.com/terms",
        commission_terms="To be verified before qualification",
        payout_conditions="To be verified before qualification",
    )
    values.update(changes)
    return AffiliateOpportunity(**values)


class OpportunityRegistryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.registry = OpportunityRegistry(Path(self.temp.name) / "opportunities")

    def tearDown(self):
        self.temp.cleanup()

    def test_append_only_transition_and_idempotency(self):
        first = self.registry.save(sample())
        self.assertTrue(first["created"])
        self.assertFalse(self.registry.save(sample())["created"])
        second = self.registry.transition(first["record_id"], "qualified", eligibility="eligible", reviewed_by="human")
        self.assertTrue(second["created"])
        self.assertNotEqual(first["record_id"], second["record_id"])
        self.assertTrue((self.registry.root / (first["record_id"] + ".json")).exists())

    def test_approval_requires_eligible_program_and_reviewer(self):
        first = self.registry.save(sample())
        with self.assertRaises(ValueError):
            self.registry.transition(first["record_id"], "qualified")
        qualified = self.registry.transition(first["record_id"], "qualified", eligibility="eligible", reviewed_by="human")
        with self.assertRaises(ValueError):
            self.registry.transition(qualified["record_id"], "approved", eligibility="unknown",
                                     reviewed_by="human")
        approved = self.registry.transition(qualified["record_id"], "approved",
                                            eligibility="eligible", reviewed_by="human")
        self.assertTrue(approved["created"])

    def test_rejects_non_https_or_missing_evidence(self):
        with self.assertRaises(ValueError):
            sample(program_url="http://example.com").validate()
        with self.assertRaises(ValueError):
            sample(evidence_refs=()).validate()

    def test_retired_is_terminal(self):
        first = self.registry.save(sample())
        retired = self.registry.transition(first["record_id"], "retired")
        with self.assertRaises(ValueError):
            self.registry.transition(retired["record_id"], "qualified")


if __name__ == "__main__":
    unittest.main()
