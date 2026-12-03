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
Build a concise daily brief with source links, timestamps, data-age warnings, and practical implications. Add duplicate suppression, feedback, quiet hours, and one approved delivery channel.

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

## Immediate implementation status
- A local source-readiness diagnostic (`python -m world_intelligence.run --check`) reports enabled and disabled registry entries without network access. The official USGS past-day earthquake Atom feed has passed a live GitHub Actions ingestion test: 200 records stored on the first run and zero duplicates on an identical repeat. A deterministic earthquake summary now reports magnitude bands and evidence-linked recent events; it does not estimate local hazard. A portable, integrity-checked evidence-store backup/restore primitive now exists, but no remote storage destination or recurring scheduler is configured. Use the new source-health diagnostics to monitor freshness and evidence integrity. Configure durable remote storage and test cross-run restore before scheduling automated ingestion.
- Feed item content is now versioned by normalized-content hash, preserving publisher corrections even when an item keeps the same external ID. A deterministic change detector compares successive versions and cites both evidence snapshots; it reports field-level differences without guessing why the source changed.
- A first typed claim model distinguishes observed, reported, inferred, hypothesis, and forecast statements. Claims must cite immutable evidence snapshot hashes; forecasts require a horizon and explicit resolution criteria. Content-addressed claim persistence is idempotent. Automated extraction and cross-source reasoning are not yet implemented.
- A first typed claim model now distinguishes observed, reported, inferred, hypothesis, and forecast statements. Claims must cite immutable evidence snapshot hashes; forecasts require a horizon and explicit resolution criteria. Content-addressed claim persistence is idempotent. Automated extraction and cross-source reasoning are not yet implemented.
- Conservative entity linking now matches curated aliases in stored feed titles/descriptions and rejects ambiguous aliases. An explicit offline command (`python -m world_intelligence.linking`) persists deterministic mentions with raw-evidence hashes and transformation/version lineage; repeated runs are idempotent. It identifies textual mentions only—not causation or semantic relationships. The catalog remains empty by default, and linking is intentionally separate from ingestion.
- A bounded RSS/RDF/Atom ingestion foundation exists. The official USGS past-day earthquake Atom feed is configured at a five-minute polling interval. The old BOT RSS endpoint returned HTTP 404 and remains retired.
- Generic BOT JSON transport exists with secret-only Authorization, strict host allowlist, size/time bounds, and redirect denial.
- A provisional BOT daily exchange-rate adapter and mocked schema tests now exist. The official portal confirms the product, base listen path, daily operation, and Authorization header, but its downloadable OpenAPI query/response schema remains unavailable for verification. Default live requests are explicitly blocked until the contract is reviewed; mock-based tests remain available.
- CI now discovers all `tests/test_*.py` modules.

## Next steps
1. Implement a conservative scheduled ingestion workflow and operational run-health summary; keep manual smoke test available for on-demand verification.
2. Evaluate entity-linking precision on a reviewed corpus; keep catalog entries curated and avoid fuzzy matching until measured.
3. If the user chooses to activate BOT, configure the key as a GitHub Actions secret and perform one bounded read-only request after contract verification.
4. Verify raw snapshot provenance and normalized records.
5. A human-reviewed opportunity/risk candidate schema and transparent review-priority triage now exist, but no automatic candidate generation or recommendation is enabled. The first second-domain source is now World Bank annual macro data for Thailand (GDP growth, CPI inflation, unemployment); the adapter is staged but disabled because live API requests timed out from GitHub Actions; resolve connectivity and verify data quality before activation. Expand the briefing only when additional verified sources provide useful coverage; prioritize durable storage and scheduled ingestion before promising a daily delivery.

Do not build dashboards, agent swarms, or hourly alerts before the first real-source workflow works.
