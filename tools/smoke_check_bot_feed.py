"""Manually verify the documented BOT RSS endpoint without ingesting or storing data."""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from world_intelligence.registry import load_sources
from world_intelligence.rss import RSS1, fetch_feed, parse_rss


def main() -> int:
    sources = load_sources(ROOT / "config" / "sources.json")
    matches = [source for source in sources if source.source_id == "bot-daily-fx-rates"]
    if len(matches) != 1:
        raise SystemExit("expected exactly one bot-daily-fx-rates source")
    source = matches[0]
    if source.url != "https://www.bot.or.th/App/RSS/fxrate-all.xml":
        raise SystemExit("BOT candidate URL differs from the reviewed endpoint")

    payload = fetch_feed(source.url)
    root = ET.fromstring(payload)
    parsed_items = parse_rss(payload)
    rdf_sequences = root.findall(f".//{{{RSS1}}}items/{{http://www.w3.org/1999/02/22-rdf-syntax-ns#}}Seq")
    linked_resources = sum(
        len(sequence.findall("{http://www.w3.org/1999/02/22-rdf-syntax-ns#}li"))
        for sequence in rdf_sequences
    )
    root_name = root.tag.rsplit("}", 1)[-1]
    if root_name not in {"rss", "RDF", "feed"}:
        raise SystemExit(f"unexpected XML root: {root_name}")
    if not parsed_items and not linked_resources:
        raise SystemExit("valid XML, but no feed items or RDF sequence resources were found")

    print(json.dumps({
        "source_id": source.source_id,
        "http_fetch": "success",
        "content_bytes": len(payload),
        "xml_root": root_name,
        "parsed_items": len(parsed_items),
        "rdf_sequence_resources": linked_resources,
        "production_ingestion_enabled": source.enabled,
        "stored": False,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
