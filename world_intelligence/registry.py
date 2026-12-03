import json
from pathlib import Path

from .models import SourceSpec


def load_sources(path) -> list[SourceSpec]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("sources"), list):
        raise ValueError("source registry must contain a 'sources' array")
    sources = []
    seen = set()
    for entry in data["sources"]:
        source = SourceSpec(**entry)
        source.validate()
        if source.source_id in seen:
            raise ValueError(f"duplicate source_id: {source.source_id}")
        seen.add(source.source_id)
        sources.append(source)
    return sources
