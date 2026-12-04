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
- USGS earthquake feed and TPSO national monthly CPI are enabled production sources. TPSO's dataset is listed as Open Data Common (G0) and public in Thailand's Government Data Catalog; attribution is retained.
- TPSO CPI adapter passed live ingestion for October 2569 (base year 2566, national type TG, 175 rows), with zero duplicates on repeat. The daily workflow restored prior evidence, ingested the new source, passed health checks, rendered a CPI summary, and persisted the 480-file evidence archive to Supabase.
- World Bank is staged but disabled after live timeouts; legacy BOT RSS is retired; BOT FX remains blocked pending official OpenAPI verification.
- Current production brief combines operational source health, earthquake observations, and a national CPI summary; it is still not a multi-domain intelligence assistant or a personalized decision engine.

## Revenue Engine — parallel, zero-budget track
- R0 measurement foundation implemented: content-addressed event ledger, integer satang, idempotent writes, campaign summaries, and explicit separation of activity from confirmed income.
- R1 next: evidence-linked opportunity and affiliate-offer registry with eligibility, terms, payout conditions, expiry, and human-review state.
- R2: evidence-based content drafts with clear affiliate disclosure and freshness/quality checks; no auto-publication.
- R3: one free, policy-compliant distribution channel and privacy-minimal attribution after the channel is selected and verified.
- R4: display ads and direct sponsorship only after legitimate traffic and audience fit are demonstrated.
- Full design and gates: `docs/REVENUE_ENGINE.md`.

## Next steps
1. Pause the NSO SDMX route. Its legacy observation API requires a registered token, and the current research did not establish a verified observation endpoint. Reconsider NSO only if a directly downloadable public resource is found with clear terms and a successful unauthenticated HTTPS smoke test.
2. Use Thailand's Government Data Catalog as a discovery index only. The catalogue's Data API requires registration/API key; prefer direct public resource URLs and verify each publisher, licence, freshness, schema, and live availability independently. Do not build a blind crawler.
3. Identify one additional Thai livelihood/economic dataset that passes the access and reuse gates, then run a bounded live fetch and repeat-run test before writing an adapter.
4. Add cross-source trend/anomaly analysis only after at least two independent, fresh, provenance-complete datasets are operational; cite evidence and measure false positives.
5. Add useful opportunity/risk assessments only after multiple independent sources support them; keep human approval for consequential decisions.
6. Implement bounded backup history/retention after the single latest-object workflow has been stable.

Do not build dashboards, agent swarms, or hourly alerts before the evidence coverage and daily workflow demonstrate user value.
