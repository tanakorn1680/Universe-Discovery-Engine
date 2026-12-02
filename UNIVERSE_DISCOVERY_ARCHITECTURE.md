# Universe Discovery Engine — Technical Architecture

## 1. System boundary
The engine is a research and invention system. It consumes public/licensed evidence, creates testable hypotheses, runs bounded experiments, and publishes reproducible artifacts. It is not a general-purpose web scraper, sales lead finder, or unrestricted autonomous agent.

## 2. Data model
Use versioned, typed records. Every record has a stable ID and provenance.

- Source: canonical URL/identifier, publisher, retrieval timestamp, license/terms, content hash.
- Dataset: source IDs, schema, coverage, units, missingness, version, checksum.
- Observation: dataset ID, row/record locator, measured variables, units, uncertainty.
- Entity/Concept: canonical label, aliases, domain, definition, source references.
- Relation: subject, predicate, object, evidence references, confidence basis, temporal scope.
- Method: algorithm, parameters, implementation version, assumptions.
- Claim: statement, claim type, evidence, counter-evidence, scope, status.
- Hypothesis: falsifiable statement, rationale, alternatives, predicted observations, test plan, resource estimate, status.
- Experiment: hypothesis ID, protocol, baseline/null, controls, seed, code version, data versions, budget.
- Result: experiment ID, metrics, uncertainty, artifacts, validation status, limitations.

Do not collapse claims, hypotheses, and observations into one generic text record.

## 3. Pipeline
Acquire → Preserve → Normalize → Link → Discover → Hypothesize → Plan → Execute → Validate → Artifact → Learn

Each stage writes immutable inputs and versioned outputs. Re-running a stage with the same versions and seeds should reproduce the same result where deterministic execution is expected.

## 4. Discovery methods
Start with interpretable methods before introducing opaque models:
- Distribution shifts and change-point detection.
- Anomaly and outlier detection with robust baselines.
- Clustering and recurring motif discovery.
- Cross-dataset correlation with confounder checks.
- Graph motif and relationship discovery.
- Contradiction and replication-gap detection.
- Residual analysis against established models.
- Parameter sweeps and phase/transition detection in simulation domains.

A detector produces candidates, never a discovery claim by itself.

## 5. Hypothesis quality gate
A hypothesis is eligible for experiment planning only if it states:
1. What relationship or effect is proposed.
2. Which observations support it.
3. At least one plausible alternative explanation.
4. What result would falsify it.
5. What baseline/null model it must beat.
6. What data and compute are required.

## 6. Experiment and validation
- Pin dataset versions, source hashes, code revision, parameters, and random seeds.
- Include baseline and null/control experiments.
- Separate exploratory data from holdout validation data.
- Replicate promising results independently where possible.
- Measure effect size and uncertainty, not only statistical significance.
- Correct for multiple comparisons when screening many hypotheses.
- Run sensitivity checks for parameter and preprocessing choices.
- Store negative and inconclusive results.

## 7. Experiment backends
Define a stable adapter contract: validate_spec, estimate_cost, run, summarize, verify_artifacts.

The existing Ising/Potts/PCA engine is the first simulation backend. Future backends can analyze tabular datasets, time series, graphs, text-derived structured claims, or other computational models without changing the core ledger.

## 8. Autonomy and safety
The scheduler may ingest permitted public data, generate hypotheses, and run experiments within explicit CPU/time/storage budgets. It must not:
- Bypass source access controls or dataset licenses.
- Silently overwrite raw evidence.
- Execute arbitrary downloaded code.
- Spend money or contact people without approval.
- Deploy or publish externally without approval.

## 9. What counts as progress
Operational counts (downloads, records, candidates, jobs) are diagnostics only. A discovery requires a documented hypothesis, a result beyond a credible baseline, validation, reproducibility, and explicit limitations. A useful artifact additionally needs a measured benefit against an existing method or workflow.
