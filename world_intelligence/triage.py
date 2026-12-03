"""Transparent triage for human-reviewed opportunity and risk candidates.

Scores are analyst-entered decision dimensions, not probabilities or model predictions.
Candidates never become recommendations automatically.
"""
from dataclasses import asdict, dataclass
from datetime import datetime
import re

HEX_SHA256 = re.compile(r"^[0-9a-f]{64}$")
KINDS = {"opportunity", "risk"}
DIMENSIONS = ("impact", "urgency", "actionability", "reversibility")


@dataclass(frozen=True)
class SignalCandidate:
    title: str
    kind: str
    domain: str
    rationale: str
    evidence_refs: tuple[str, ...]
    assessed_at: str
    impact: int
    urgency: int
    actionability: int
    reversibility: int
    analyst_note: str = ""

    def validate(self):
        for field in ("title", "domain", "rationale"):
            value = getattr(self, field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field} is required")
        if self.kind not in KINDS:
            raise ValueError("kind must be opportunity or risk")
        if not self.evidence_refs or len(set(self.evidence_refs)) != len(self.evidence_refs):
            raise ValueError("candidate requires unique evidence references")
        if any(not isinstance(ref, str) or not HEX_SHA256.fullmatch(ref) for ref in self.evidence_refs):
            raise ValueError("evidence references must be SHA-256 hashes")
        if not isinstance(self.assessed_at, str):
            raise ValueError("assessed_at must be an ISO-8601 timestamp")
        try:
            timestamp = datetime.fromisoformat(self.assessed_at.replace("Z", "+00:00"))
        except ValueError:
            raise ValueError("assessed_at must be an ISO-8601 timestamp") from None
        if timestamp.tzinfo is None:
            raise ValueError("assessed_at must include a timezone")
        for dimension in DIMENSIONS:
            value = getattr(self, dimension)
            if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
                raise ValueError(f"{dimension} must be an integer from 1 to 5")
        if not isinstance(self.analyst_note, str):
            raise ValueError("analyst_note must be text")

    def to_dict(self):
        self.validate()
        result = asdict(self)
        result["evidence_refs"] = list(self.evidence_refs)
        return result


def triage_candidate(candidate):
    """Return transparent priority bands; never infer likelihood or recommend action."""
    candidate.validate()
    score = (
        candidate.impact * 0.35
        + candidate.urgency * 0.25
        + candidate.actionability * 0.25
        + candidate.reversibility * 0.15
    )
    if score >= 4.0:
        priority = "high_review"
    elif score >= 3.0:
        priority = "normal_review"
    else:
        priority = "watch"
    return {
        "title": candidate.title,
        "kind": candidate.kind,
        "domain": candidate.domain,
        "priority": priority,
        "triage_score": round(score, 2),
        "dimensions": {name: getattr(candidate, name) for name in DIMENSIONS},
        "evidence_refs": list(candidate.evidence_refs),
        "assessed_at": candidate.assessed_at,
        "human_review_required": True,
        "decision_policy": (
            "Analyst-entered dimensions rank review priority only. They are not probabilities, "
            "expected returns, risk estimates, or autonomous recommendations. Compare action, "
            "wait, and no-action alternatives before deciding."
        ),
    }
