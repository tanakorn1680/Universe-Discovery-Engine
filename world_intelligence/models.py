from dataclasses import asdict, dataclass
import re
from urllib.parse import urlparse


@dataclass(frozen=True)
class SourceSpec:
    source_id: str
    url: str
    publisher: str
    domain: str
    license: str
    terms_url: str = ""
    documentation_url: str = ""
    enabled: bool = True
    update_interval_minutes: int = 60
    stale_after_minutes: int | None = None

    def validate(self) -> None:
        if not self.source_id or not re.fullmatch(r"[A-Za-z0-9._-]+", self.source_id):
            raise ValueError("source_id must use only letters, numbers, dot, underscore, or hyphen")
        if not self.publisher or not self.domain:
            raise ValueError("publisher and domain are required")
        parsed = urlparse(self.url)
        if parsed.scheme != "https" or not parsed.netloc:
            raise ValueError("source URL must be an absolute HTTPS URL")
        if not self.license:
            raise ValueError("license/terms status must be recorded")
        if self.update_interval_minutes < 1:
            raise ValueError("update_interval_minutes must be positive")
        if self.stale_after_minutes is not None and self.stale_after_minutes < 1:
            raise ValueError("stale_after_minutes must be positive when provided")

    def to_dict(self) -> dict:
        return asdict(self)
