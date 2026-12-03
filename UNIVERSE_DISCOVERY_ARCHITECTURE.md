# Universe Intelligence — Technical Architecture

## 1. Product boundary
A modular personal world-intelligence and decision-support system. It observes permitted sources, preserves evidence, connects knowledge across domains, detects meaningful changes, forecasts testable outcomes, and produces actionable reports.

Start as a modular monolith. Split services only when measured scale, reliability, or deployment needs justify it. Avoid premature microservices, agent swarms, and infrastructure that does not improve user utility.

## 2. End-to-end pipeline
Source Registry → Scheduler/Connectors → Raw Evidence Store → Normalize & Deduplicate → Knowledge Graph/Ledger → Intelligence Detectors → Forecast Ledger → Decision Analysis → Reports/Alerts → Outcome & Forecast Evaluation.

Every stage must be independently rerunnable, observable, and bounded by time, storage, API, and compute budgets.

## 3. Logical layers

### A. World Observation
- Registry of sources, domains, update cadence, terms, reliability, and access method.
- Pluggable connectors for APIs, RSS/Atom, public datasets, official releases, research repositories, and selected public sources.
- Scheduled polling plus event-triggered processing where supported.
- Store source-specific rate limits, failure state, last successful retrieval, and freshness.
- Polling frequency is not notification frequency.

### B. Evidence & Knowledge
Use typed, versioned records. Never flatten all knowledge into generic text.
- Source: canonical identifier/URL, publisher, source type, license/terms, reliability metadata.
- Snapshot: retrieval time, publication/event time, content hash, raw object location.
- Dataset: schema, coverage, units, missingness, version, checksum.
- Observation: measured value or directly observed statement, units, uncertainty, source locator.
- Claim: attributed statement made by a source; not automatically true.
- Entity: canonical person, organization, place, product, technology, concept, or institution.
- Event: what happened, where, when, affected entities, and evidence.
- Relation: typed edge between entities/events/claims, temporal scope, supporting evidence.
- Method: algorithm, version, assumptions, parameters, and limitations.
- Hypothesis: falsifiable explanation with evidence, alternatives, predictions, and test plan.
- Forecast: resolvable question, target, horizon, probability, assumptions, and timestamp.
- Decision: objective, constraints, alternatives, evaluation, chosen action, and approval.
- Outcome: observed result linked to forecast or decision.

Raw snapshots are immutable. Normalized records and graph edges are versioned and traceable to source snapshots.

### C. Intelligence & Discovery
Begin with interpretable methods:
- Entity resolution and event clustering.
- Near-duplicate detection and source corroboration.
- Change-point and distribution-shift detection.
- Trend analysis with seasonality and uncertainty.
- Anomaly detection against robust baselines.
- Contradiction and claim-status tracking.
- Relationship and dependency analysis.
- Causal analysis only when design and assumptions support it.
- Opportunity and risk detection using explicit criteria.
- Knowledge-gap detection and research prioritization.

Detectors produce candidates and explanations, never automatic facts or discoveries. Track false positives and missed events.

### D. Forecasting & Simulation
- Forecast questions have clear resolution criteria and a time horizon.
- Store forecast timestamp, probability/value range, evidence cutoff, assumptions, model/version, and source set.
- Separate conditional scenarios ("if X, then Y") from unconditional forecasts.
- Use simple baselines before complex models.
- Backtest on temporally correct holdouts; prevent future-data leakage.
- Score probabilistic forecasts with proper scoring rules where applicable; track calibration by domain and horizon.
- Revisions create new forecast versions; never silently rewrite history.
- Do not produce numeric probabilities when evidence or calibration is inadequate.

### E. Decision Intelligence
For each decision:
1. Define the user's objective and time horizon.
2. Identify constraints: budget, time, skills, risk tolerance, location, and reversibility.
3. Generate realistic alternatives, including wait/do-nothing.
4. Estimate benefits, costs, downside, uncertainty, and opportunity cost.
5. Evaluate expected utility and robust/worst-case outcomes.
6. Explain trade-offs and evidence.
7. Recommend a reversible next step or request approval for consequential action.

Do not optimize a single universal score. Different objectives and risk capacities require different trade-offs. Make assumptions editable and show sensitivity to them.

### F. Personal Assistant & Delivery
- Daily briefing: high-impact changes, what matters, evidence, uncertainty, recommended actions, and items to monitor.
- Urgent alerts: only when defined severity, evidence, and actionability thresholds are met.
- Weekly review: trends, forecast scorecards, decisions/outcomes, and priority changes.
- On-demand questions answered with cited evidence, data age, conflicting evidence, and uncertainty.
- User feedback: useful/not useful, already known, wrong, acted on, and outcome.

### G. Feedback & Learning
- Evaluate source reliability by domain and claim type, not one global score.
- Track alert precision, missed events, forecast calibration, and recommendation outcomes.
- Preserve negative results, user corrections, and model versions.
- Update priorities based on measured value, not output volume.
- Human review remains required for high-impact or ambiguous recommendations.

## 4. Storage and infrastructure
Start simple:
- PostgreSQL for relational records, event ledger, source registry, forecast ledger, and user settings.
- Object storage or local content-addressed files for immutable raw snapshots and larger datasets.
- PostgreSQL full-text search initially; add vector retrieval only when evaluation shows a measurable benefit.
- Relational tables plus typed edges can implement the first knowledge graph; adopt a graph database only when query patterns justify it.
- FastAPI or equivalent API boundary.
- Scheduler and bounded background worker; add a durable queue only when concurrency/retry needs justify it.
- Telegram or another user-approved channel for delivery.
- Structured logs, health checks, metrics, retries, idempotency keys, and dead-letter handling.

## 5. Suggested logical module boundaries
- core/: orchestration, configuration, event contracts
- connectors/: source adapters and source registry
- ingestion/: scheduling, fetching, parsing, deduplication
- evidence/: raw snapshots, provenance, quality checks
- knowledge/: typed records, entity resolution, temporal links
- intelligence/: trends, anomalies, contradictions, risks, opportunities
- forecasting/: forecast ledger, scenarios, backtesting, calibration
- decision/: objectives, constraints, alternatives, evaluation
- personal/: opt-in goals, preferences, resources, privacy controls
- assistant/: briefs, alerts, explanations, delivery
- evaluation/: quality, utility, forecast and alert scoring
- experiments/: reproducible scientific and computational experiments
- storage/: database and object-store adapters
- tests/: unit, integration, contract, and end-to-end tests

These are logical boundaries, not a requirement to create empty folders immediately.

## 6. Existing scientific engine
Keep engine.py and its Ising 2D, Potts q=3, and noisy cellular-automata backends intact. They are specialist simulation/experiment capabilities that can later be invoked through an experiment adapter. Preserve event sourcing, content-addressed artifacts, deterministic behavior, resumability, hash verification, and self-tests.

Do not confuse this simulation engine with general-world forecasting. Real-world forecasts need domain-appropriate data, models, baselines, temporal validation, and calibration.

The legacy practical/ scanner remains optional and must not drive the product roadmap.

## 7. Security, privacy, and governance
- Respect source terms, licenses, access controls, rate limits, and privacy law.
- Do not collect personal or sensitive data unless explicitly needed and approved.
- Separate public evidence from private user context; enforce access boundaries.
- Encrypt secrets and never commit API keys or bot tokens.
- Never execute code obtained from external sources during ingestion.
- No automatic purchases, trades, messages, publication, or irreversible actions.
- Keep audit trails for data changes, forecast revisions, recommendations, and approvals.
- Provide retention and deletion policies for user-specific information.

## 8. Reliability and resource controls
- Idempotent ingestion and processing.
- Exponential backoff with bounded retries.
- Per-source rate and cost limits.
- Maximum runtime, storage, and model-call budgets.
- Graceful degradation when sources or models fail.
- Explicit stale-data indicators.
- Scheduler checks can run hourly, but only material events should trigger alerts.
- Daily and weekly reports use the shared evidence/analysis ledger, not repeated full refetches.

## 9. Definition of done
A component is not complete because a module, workflow, or dashboard exists. It must pass tests and contribute to an end-to-end use case on real, legally usable data. Demonstrate provenance, repeatability, failure handling, output quality, limitations, resource cost, and user utility.

The first complete product slice should monitor a small set of reliable sources in one practical domain, create a traceable daily brief, and deliver it to a test channel with duplicate suppression and a working feedback path.
