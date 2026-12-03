# Roadmap — Universe Intelligence

## Strategic direction
Evolve Universe Discovery Engine into a Personal World Intelligence and Decision Support System: observe the world, preserve evidence, connect knowledge, detect meaningful changes, forecast testable outcomes, compare actions, and learn from real outcomes.

The product is a useful personal intelligence assistant, not a high-volume news feed or unrestricted autonomous agent.

## Preserve existing assets
- Keep engine.py, Ising/Potts/PCA simulations, event sourcing, deterministic artifacts, resumability, hash verification, and self-tests.
- Keep scientific reports and state directories.
- Keep practical/ as optional legacy research functionality, not the central workflow.
- Do not rewrite the scientific engine as part of this transition.

## M0 — Product and architecture alignment
- Align README, VISION, technical architecture, product specification, and roadmap.
- Define daily brief, urgent alert, weekly review, and on-demand query contracts.
- Set privacy, autonomy, source licensing, and resource-budget rules.
- Define measurable end-to-end acceptance criteria.

Exit gate: core docs agree on one mission and distinguish implemented capabilities from planned capabilities.

## M1 — Evidence foundation
- Define versioned schemas for sources, snapshots, observations, claims, entities, events, relations, and transformations.
- Preserve immutable raw snapshots with canonical source ID, retrieval/publication/event timestamps, license/terms, checksum, and lineage.
- Add normalization, deduplication, freshness, and quality checks.
- Start with a small source registry and a limited set of reliable public sources.
- Test provenance, idempotency, deduplication, malformed data, source failure, and schema migration.

Exit gate: a real public source can be ingested twice without duplicate records; every normalized item traces to its original snapshot and license metadata.

## M2 — Knowledge and intelligence
- Build typed entities/events/claims and temporal relationships.
- Detect event clusters, changes, trends, anomalies, contradictions, and knowledge gaps.
- Add source corroboration and counter-evidence tracking.
- Generate risk and opportunity candidates with transparent reasons.
- Begin with interpretable statistical methods and simple baselines.

Exit gate: demonstrate cross-source analysis on real data, with traceable evidence, deduplication, limitations, and reviewed false positives.

## M3 — First useful bot
- Build a daily briefing from the evidence and intelligence ledger.
- Add source links, timestamps, data-age warnings, and concise action implications.
- Add duplicate suppression and a user feedback path.
- Deliver to one approved test channel.
- Add quiet-hours and urgent-alert policy; do not send hourly noise.

Exit gate: a scheduled end-to-end report is delivered reliably over a defined pilot period and receives useful user feedback.

## M4 — Forecasting
- Define resolvable forecast questions and explicit horizons.
- Store forecast versions, probabilities, assumptions, evidence cutoff, and resolution criteria.
- Establish naive and domain-specific baselines.
- Add temporal backtesting, calibration, and proper scoring.
- Begin with a narrow domain where enough historical data exists.

Exit gate: demonstrate forecasts evaluated against a baseline on a temporally valid holdout; publish misses and uncertainty.

## M5 — Decision intelligence
- Represent user-approved objectives, constraints, and resources.
- Compare realistic alternatives including wait/no action.
- Evaluate expected benefit, downside, reversibility, opportunity cost, and sensitivity to assumptions.
- Generate practical next steps and explain trade-offs.
- Require human approval for consequential actions.

Exit gate: complete a documented decision case where the recommendation is traceable, useful, and evaluated against user feedback/outcome.

## M6 — Cross-domain expansion and continuous learning
- Add domains based on demonstrated user value and source quality.
- Connect events and drivers across domains.
- Track forecast quality, alert precision, source reliability, and recommendation usefulness.
- Reprioritize monitoring based on measured value, not volume.
- Turn validated findings into tools, models, datasets, or products when utility is demonstrated.

Exit gate: multiple domains contribute to one coherent analysis without collapsing evidence quality or creating unmanageable alert noise.

## Architecture principles
- Modular monolith first; split services only when justified.
- PostgreSQL-first; add graph/vector/queue infrastructure only when evaluated need exists.
- Immutable raw evidence; versioned derived data.
- One shared evidence and event ledger across domains.
- Human approval for external side effects, payments, trades, and irreversible operations.
- No uncontrolled self-modifying code or arbitrary external code execution.
- Never label correlation as causation.
- Never invent confidence or probabilities.

## Definition of done
A milestone is complete only when a real end-to-end use case runs on legally usable data, automated tests pass, provenance and repeatability are demonstrated, failure modes and resource costs are known, and output provides measurable user utility.

Operational counts such as sources scanned, records ingested, reports generated, and workflow runs are diagnostics, not success criteria.

## Immediate next implementation task
The first ingestion foundation is implemented and passes nine automated tests on commit `3494829`. A manual live check found that the documented legacy BOT RSS endpoint returns HTTP 404, so it is retired and must remain disabled. BOT's current Exchange Rates API is the replacement candidate; its portal documents an API-key Authorization header and a 200-calls/hour plan quota, but a credential-backed request and exact response contract remain unverified.

Progress: added a generic read-only JSON transport restricted to `gateway.api.bot.or.th`, with `BOT_API_KEY` environment-secret loading, bounded response size, timeouts, strict JSON validation, and redirect denial. Mocked transport tests are in place. This is not yet a BOT-specific endpoint adapter and has not contacted the live API.

Next:
1. Obtain and inspect the portal's downloadable OpenAPI spec; confirm exact operation path, query parameters, response envelope, and terms.
2. Implement the BOT-specific response mapper and mocked schema contract tests.
3. After the user supplies an API key through GitHub repository secrets, run one bounded live read-only request and inspect provenance and normalized records.
4. Add a second independent official source only after the first is stable.
5. Build a traceable daily briefing from ingested records.

Do not build the full folder tree, dashboard, agent swarm, or hourly alerting before the first real-source slice works.
