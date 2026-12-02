# Roadmap — Universe Discovery Engine

## Current assessment (2026-12-02)
The repository contains a substantial, reproducible simulation backend, but it does not yet contain a general cross-domain discovery loop.

### Retain
- engine.py: Ising 2D, Potts q=3, noisy cellular-automata experiments.
- Event-sourced state, content-addressed artifacts, resumability, hash verification, and self-tests.
- Existing scientific outputs and state directories.
- practical/ scanner as an optional legacy research module; do not treat its market leads as discoveries.

### De-emphasize
- GitHub issue ranking and Hacker News purchase-language scanning.
- Market-validation queues as the main project output.
- More regex filters, dashboards, or workflow counts without increasing discovery capability.

## Milestones (ordered)

### M0 — Correct direction and protect assets
- Align README, VISION, and ROADMAP with the actual mission.
- Preserve the scientific core and existing artifacts.
- Stop scheduled market-scanning runs; keep the legacy workflow manually callable.
- Establish explicit success criteria for a discovery.

### M1 — Evidence and knowledge foundation
- Define a versioned, domain-neutral schema for sources, datasets, observations, methods, entities, relations, and claims.
- Build immutable raw snapshots with source URL, retrieval time, license, checksum, and transformation lineage.
- Add a searchable local index without copying unsupported claims into facts.
- Test provenance, deduplication, schema migration, and integrity.

### M2 — Hypothesis generation
- Build detectors for anomalies, recurring structures, cross-dataset relationships, contradictions, and unexplained residuals.
- Require each candidate hypothesis to contain a falsifiable statement, supporting evidence, alternatives, expected observations, and a proposed test.
- Rank by novelty, evidence quality, testability, potential impact, and compute/data cost.

### M3 — Experiment orchestration
- Define a domain-adapter interface so the existing Ising/Potts/PCA engine becomes one backend among multiple experiment types.
- Add experiment specifications, baselines, null models, controls, deterministic seeds, resource budgets, and result schemas.
- Support reproducible execution, resume, and artifact verification.

### M4 — Validation and learning
- Add holdout evaluation, replication, sensitivity analysis, and multiple-testing controls where applicable.
- Record positive and negative outcomes.
- Update hypothesis priorities based on predictive and replication performance, not unverified confidence scores.

### M5 — Useful outputs
- Convert validated discoveries into reusable datasets, code, models, methods, or working prototypes.
- Measure improvement against a baseline and document limitations.
- Explore deployment or monetization only when a specific artifact demonstrates real utility.

## Definition of done
A milestone is not complete because files or workflows were added. It is complete only when tests pass; an end-to-end example runs on real, legally usable data; provenance and reproducibility checks pass; output includes a falsifiable claim and measurable result; and limitations/failed alternatives are recorded.

## Execution policy
- Do not expand market-scanning features unless explicitly reclassified as one optional data adapter.
- Do not modify the scientific core in bulk; use small tested changes.
- No uncontrolled self-modifying code.
- Human approval is required for paid APIs, external messages, public deployment, or irreversible actions.
- Prefer one complete end-to-end discovery over many disconnected subsystems.
