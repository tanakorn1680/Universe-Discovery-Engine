# Roadmap — Universe Intelligence

## Strategic direction
Evolve Universe Discovery Engine into a practical world-intelligence and decision-support system: observe the world, preserve evidence, connect knowledge, detect meaningful changes, forecast testable outcomes, compare actions, and learn from outcomes.

The product should be a useful personal intelligence assistant, not a high-volume news feed or unrestricted autonomous agent.

## Preserve existing assets
- Keep the Ising/Potts/PCA scientific engine, event sourcing, deterministic artifacts, resumability, hash verification, reports, and state directories.
- Keep `practical/` as optional legacy functionality.
- Do not rewrite the scientific engine as part of this transition.

## Milestones
### M0 — Product and architecture
Align product docs; define briefing, urgent alert, weekly review, privacy, autonomy, source terms, budgets, and measurable acceptance criteria.

### M1 — Evidence foundation
Version schemas for sources, snapshots, observations, claims, entities, events, relations, and transformations. Preserve immutable raw evidence, timestamps, terms, checksums, and lineage. Add normalization, deduplication, freshness, and quality checks.

Exit gate: a real public source can be ingested twice without duplicate records; every normalized item traces to its original snapshot and terms metadata.

### M2 — Knowledge and intelligence
Build typed claims/entities/events and temporal relationships; detect changes, trends, anomalies, contradictions, and knowledge gaps. Track corroboration and counter-evidence.

Exit gate: demonstrate cross-source analysis on real data with traceable evidence and reviewed false positives.

### M3 — First useful assistant
Build a concise daily brief with source links, timestamps, data-age warnings, practical implications, duplicate suppression, feedback, quiet hours, and one approved delivery channel.

Exit gate: reliable scheduled end-to-end delivery over a pilot period with useful feedback.

### M4 — Forecasting
Store resolvable forecast questions, horizons, probabilities, assumptions, evidence cutoff, and resolution criteria. Backtest against naive baselines and publish uncertainty and misses.

### M5 — Decision intelligence
Compare realistic alternatives including no action; assess benefits, downside, reversibility, opportunity cost, and sensitivity. Require approval for consequential actions.

### M6 — Cross-domain learning
Expand only when source quality and user value justify it. Track forecast quality, alert precision, source reliability, and recommendation usefulness.

## Architecture principles
- Modular monolith first; split services only when justified.
- PostgreSQL-first; add graph/vector/queue infrastructure only after demonstrated need.
- Immutable raw evidence; versioned derived data.
- Shared evidence and event ledger across domains.
- Human approval for external side effects, payments, trades, and irreversible operations.
- No uncontrolled self-modifying code or arbitrary external code execution.
- Never label correlation as causation or invent confidence/probabilities.

## Current implementation status
- Evidence ingestion, provenance, versioned observations, claims, entity mentions, change detection, source health, deterministic briefings, and integrity-checked portable backup/restore are implemented.
- Private Supabase Storage persistence is configured and has passed a real cross-run restore test.
- The daily GitHub Actions workflow is scheduled for 22:00 Thailand time and can also be manually dispatched.
- USGS earthquake feed is the only enabled production source.
- TPSO CPI adapter is implemented and the live API contract has been verified for October 2569 (base year 2566, national type TG, 175 response rows). The source remains disabled pending confirmation of data reuse terms; a separate ephemeral live ingestion/idempotency smoke test is being finalized.
- World Bank is staged but disabled after live timeouts; legacy BOT RSS is retired; BOT FX remains blocked pending official OpenAPI verification.
- Current production brief is an operational evidence/earthquake digest, not yet a multi-domain intelligence assistant.

## Next steps
1. Complete and pass the TPSO live ingestion/idempotency smoke test using ephemeral CI storage; do not enable scheduled persistence before reuse terms are confirmed.
2. Confirm TPSO data reuse terms; then consider enabling monthly CPI ingestion.
3. Verify NSO SDMX labour/employment dataflow identifiers, dimensions, and access-token requirements; add a second independent Thai economic dataset.
4. Evaluate freshness, revisions, units, missingness, and cross-source agreement before drawing economic conclusions.
5. Add cross-source trend/anomaly analysis with evidence citations and reviewed false-positive rates.
6. Add useful opportunity/risk assessments only after multiple independent data sources support them; keep human approval for consequential decisions.
7. Implement bounded backup history/retention after the single latest-object workflow has been stable.

Do not build dashboards, agent swarms, or hourly alerts before the evidence coverage and daily workflow demonstrate user value.
