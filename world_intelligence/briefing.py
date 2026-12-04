"""Deterministic, evidence-linked daily briefing assembled from stored data."""
import argparse
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .changes import detect_store_changes
from .earthquakes import summarize_earthquakes
from .health import inspect_store
from .store import EvidenceStore


def summarize_thailand_macro(store_path):
    records_dir = Path(store_path) / "records"
    latest = {}
    if not records_dir.exists():
        return []
    for path in records_dir.glob("*.json"):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
            if record.get("record_type") != "indicator_observation" or record.get("source_id") != "world-bank-thailand-macro-indicators":
                continue
            item = record.get("item") or {}
            code = item.get("indicator_code")
            year = item.get("year")
            if not isinstance(code, str) or not isinstance(year, str) or not year.isdigit() or item.get("value") is None:
                continue
            previous = latest.get(code)
            if previous is None or year > previous["year"]:
                latest[code] = {
                    "indicator_code": code, "indicator": item.get("indicator"),
                    "year": year, "value": item["value"], "unit": item.get("unit", ""),
                    "source_url": item.get("source_url"),
                    "evidence_sha256": record.get("raw_snapshot_sha256"),
                    "observation_status": item.get("observation_status", ""),
                }
        except (OSError, json.JSONDecodeError):
            continue
    return [latest[key] for key in sorted(latest)]


def summarize_thailand_cpi(store_path):
    records_dir = Path(store_path) / "records"
    latest = None
    if not records_dir.exists():
        return None
    for path in records_dir.glob("*.json"):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
            if record.get("record_type") != "indicator_observation" or record.get("source_id") != "tpso-thailand-monthly-cpi":
                continue
            item = record.get("item") or {}
            if item.get("region_code") != "TG" or item.get("commodity_code") != "00000":
                continue
            year, month = item.get("year"), item.get("month")
            value = item.get("cpi_index")
            if not isinstance(year, int) or not isinstance(month, int) or not 1 <= month <= 12:
                continue
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                continue
            candidate = {
                "period": f"{year:04d}-{month:02d}",
                "year": year,
                "month": month,
                "year_base": item.get("year_base"),
                "cpi_index": value,
                "change_month": item.get("change"),
                "change_year": item.get("change_year"),
                "change_average": item.get("change_average"),
                "commodity": item.get("commodity") or "รวมทุกรายการ",
                "source_url": item.get("source_url"),
                "evidence_sha256": record.get("raw_snapshot_sha256"),
                "record_created_at": record.get("created_at", ""),
            }
            if latest is None or (year, month, candidate["record_created_at"]) > (
                latest["year"], latest["month"], latest["record_created_at"]
            ):
                latest = candidate
        except (OSError, json.JSONDecodeError):
            continue
    return latest


def build_daily_brief(registry_path, store_path, now=None, earthquake_limit=5):
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    now = now.astimezone(timezone.utc)
    store = EvidenceStore(store_path)
    health = inspect_store(registry_path, store_path, now=now)
    changes = detect_store_changes(store)

    recent_changes = []
    cutoff = now - timedelta(hours=24)
    for change in changes:
        try:
            observed = datetime.fromisoformat(change["observed_at"])
            if observed.tzinfo is None:
                continue
            if cutoff <= observed.astimezone(timezone.utc) <= now:
                recent_changes.append(change)
        except (TypeError, ValueError):
            continue

    earthquake_summary = summarize_earthquakes(store_path, limit=earthquake_limit)
    return {
        "report_type": "daily_world_intelligence_brief",
        "generated_at": now.isoformat(),
        "window_hours": 24,
        "source_health": health,
        "recent_source_revisions": recent_changes,
        "earthquakes": earthquake_summary,
        "thailand_macro_indicators": summarize_thailand_macro(store_path),
        "thailand_cpi": summarize_thailand_cpi(store_path),
        "interpretation_policy": (
            "This is a deterministic digest of stored source observations, not an AI-generated "
            "assessment of global significance, causality, forecast, or personal risk."
        ),
    }


def render_markdown(brief):
    lines = [
        "# Daily Intelligence Brief",
        "",
        f"Generated: {brief['generated_at']}",
        f"Observation window: last {brief['window_hours']} hours",
        "",
        "## Source health",
        "",
    ]
    health = brief["source_health"]
    lines.append(f"Operational: {'yes' if health['operational'] else 'no'}")
    if health["sources"]:
        for source in health["sources"]:
            age = source["age_minutes"]
            age_text = f"{age:.1f} min ago" if age is not None else "no snapshot"
            lines.append(f"- **{source['source_id']}** — {source['status']}; {age_text}; {source['snapshot_count']} snapshots")
    else:
        lines.append("- No sources are configured.")

    lines.extend(["", "## Source revisions observed in the last 24 hours", ""])
    revisions = brief["recent_source_revisions"]
    if revisions:
        for change in revisions:
            fields = ", ".join(change["changed_fields"])
            lines.append(
                f"- {change['source_id']} item {change['external_id']}: "
                f"changed {fields}; before {change['before_evidence']}, "
                f"after {change['after_evidence']}."
            )
    else:
        lines.append("- No source-item revisions detected in stored records.")

    cpi = brief.get("thailand_cpi")
    lines.extend(["", "## Thailand consumer prices (TPSO)", ""])
    if cpi:
        lines.append(
            f"- **National CPI — {cpi['commodity']}**: index {cpi['cpi_index']} "
            f"(base year {cpi['year_base']}, period {cpi['period']})."
        )
        lines.append(
            f"- Change: month-on-month {cpi['change_month']}%; "
            f"year-on-year {cpi['change_year']}%; average {cpi['change_average']}%."
        )
        lines.append(f"- Evidence: {cpi['evidence_sha256']}; source: {cpi['source_url']}")
        lines.append("This is a national aggregate CPI series, not a personal cost-of-living estimate.")
    else:
        lines.append("- No national TPSO CPI aggregate observation is stored.")

    macro = brief["thailand_macro_indicators"]
    lines.extend(["", "## Thailand macroeconomic indicators (World Bank)", ""])
    if macro:
        for observation in macro:
            value = observation["value"]
            unit = observation["unit"]
            lines.append(
                f"- **{observation['indicator']}** — {value}{(' ' + unit) if unit else ''} "
                f"({observation['year']}); evidence {observation['evidence_sha256']}; "
                f"{observation['source_url']}"
            )
        lines.append("These are the latest stored non-null annual observations, not real-time readings or forecasts.")
    else:
        lines.append("- No World Bank Thailand macro observations are stored.")

    eq = brief["earthquakes"]
    lines.extend(["", "## USGS earthquake feed", ""])
    lines.append(f"Stored events analyzed: {eq['records_analyzed']}")
    lines.append(f"Largest stored magnitude: {eq['largest_magnitude'] if eq['largest_magnitude'] is not None else 'not available'}")
    bands = eq["magnitude_bands"]
    lines.append(
        f"Magnitude bands: below 4 = {bands['below_4']}; "
        f"4–4.9 = {bands['4_to_4_9']}; 5–5.9 = {bands['5_to_5_9']}; "
        f"6+ = {bands['6_and_above']}."
    )
    if eq["latest_events"]:
        for event in eq["latest_events"]:
            lines.append(
                f"- M{event['magnitude']:.1f} — {event['place']} "
                f"({event['published_at'] or 'time unavailable'}); "
                f"evidence {event['evidence_sha256']}; {event['url']}"
            )
    else:
        lines.append("- No parseable earthquake events are stored.")

    lines.extend([
        "",
        "## Interpretation limits",
        "",
        brief["interpretation_policy"],
        "Earthquake magnitude alone does not estimate damage, shaking at a particular location, tsunami risk, or personal safety.",
        "No forecast, causal relationship, financial opportunity, or personalized recommendation is generated by this report.",
        "",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Generate a deterministic daily intelligence brief")
    parser.add_argument("--sources", default="config/sources.json")
    parser.add_argument("--store", default="state-world-intelligence")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--output")
    parser.add_argument("--earthquake-limit", type=int, default=5)
    args = parser.parse_args()
    brief = build_daily_brief(args.sources, args.store, earthquake_limit=args.earthquake_limit)
    rendered = render_markdown(brief) if args.format == "markdown" else json.dumps(brief, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).write_text(rendered + ("" if rendered.endswith("\n") else "\n"), encoding="utf-8")
    else:
        print(rendered)


if __name__ == "__main__":
    main()
