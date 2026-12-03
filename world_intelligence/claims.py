"""Validated, evidence-linked claims for the world-intelligence layer."""

from dataclasses import asdict, dataclass
from datetime import datetime
import re


STATUSES = {"observed", "reported", "inferred", "hypothesis", "forecast"}
HEX_SHA256 = re.compile(r"^[0-9a-f]{64}$")


def _timestamp(value: str, field: str) -> None:
    if not isinstance(value, str) or not value:
        raise ValueError(f"{field} must be an ISO-8601 timestamp")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise ValueError(f"{field} must be an ISO-8601 timestamp") from None
    if parsed.tzinfo is None:
        raise ValueError(f"{field} must include a timezone")


@dataclass(frozen=True)
class Claim:
    """A statement whose epistemic status and evidence lineage are explicit."""

    statement: str
    status: str
    evidence_refs: tuple[str, ...]
    created_at: str
    confidence: float | None = None
    horizon: str = ""
    resolution_criteria: str = ""

    def validate(self) -> None:
        if not isinstance(self.statement, str) or not self.statement.strip():
            raise ValueError("claim statement is required")
        if self.status not in STATUSES:
            raise ValueError(f"status must be one of: {', '.join(sorted(STATUSES))}")
        if not self.evidence_refs:
            raise ValueError("claim must reference at least one evidence snapshot")
        if any(not isinstance(ref, str) or not HEX_SHA256.fullmatch(ref) for ref in self.evidence_refs):
            raise ValueError("evidence_refs must contain SHA-256 snapshot identifiers")
        if len(set(self.evidence_refs)) != len(self.evidence_refs):
            raise ValueError("evidence_refs must be unique")
        _timestamp(self.created_at, "created_at")
        if self.confidence is not None:
            if self.status != "forecast":
                raise ValueError("confidence is only allowed for forecasts")
            if isinstance(self.confidence, bool) or not isinstance(self.confidence, (int, float)) or not 0 <= self.confidence <= 1:
                raise ValueError("forecast confidence must be between 0 and 1")
        if self.status == "forecast" and (not self.horizon.strip() or not self.resolution_criteria.strip()):
            raise ValueError("forecasts require a horizon and resolution criteria")

    def to_dict(self) -> dict:
        self.validate()
        result = asdict(self)
        result["evidence_refs"] = list(self.evidence_refs)
        return result
