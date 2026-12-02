# Universe Discovery Engine — Vision

## Mission
สร้างระบบค้นพบความรู้ รูปแบบ ความสัมพันธ์ และวิธีแก้ปัญหาใหม่จากหลักฐานที่ตรวจสอบได้ โดยทำงานต่อเนื่อง สะสมองค์ความรู้ และเปลี่ยนข้อค้นพบเป็นผลลัพธ์ที่นำไปใช้ได้จริง

เป้าหมายหลักคือ discovery and invention ไม่ใช่การสแกนหาลูกค้า การรวบรวมไอเดียธุรกิจ หรือการสร้างรายงานจำนวนมาก รายได้เป็นผลลัพธ์ที่อาจเกิดจากการนำสิ่งที่ค้นพบไปใช้ ไม่ใช่เกณฑ์กำหนดทุกการค้นคว้า

## Required capabilities
1. Collect reusable evidence from multiple disciplines and public, legally accessible sources.
2. Preserve raw inputs, provenance, licenses, timestamps, and reproducible transformations.
3. Build connected knowledge of concepts, entities, methods, observations, and relationships.
4. Detect patterns, anomalies, contradictions, unexplained results, and knowledge gaps across datasets and disciplines.
5. Generate explicit, falsifiable hypotheses with supporting evidence and competing explanations.
6. Rank hypotheses by novelty, evidence quality, testability, potential impact, and resource cost.
7. Design controlled computational or analytical experiments, including baselines and null hypotheses.
8. Execute experiments reproducibly in bounded, isolated environments.
9. Validate results with holdout data, replication, sensitivity analysis, and statistical controls.
10. Turn supported discoveries into reusable datasets, algorithms, software, models, prototypes, or technical methods.
11. Feed verified results and failures back into the knowledge base.

## Core architecture
- Ingestion: pluggable adapters for open scientific datasets, papers, technical repositories, benchmarks, and other public data.
- Evidence store: immutable raw snapshots, normalized records, provenance, license metadata, and content hashes.
- Knowledge layer: entities, concepts, methods, observations, and typed relationships with source references.
- Discovery layer: cross-domain linking, anomaly detection, clustering, contradiction detection, and gap analysis.
- Hypothesis ledger: falsifiable claims, evidence, alternatives, confidence, and test criteria.
- Experiment planner: chooses experiments by expected information gain, impact, feasibility, and compute budget.
- Execution and validation: reproducible jobs, controls, baselines, replication, and statistical checks.
- Artifact and utility layer: versioned code, datasets, models, prototypes, and measured outcomes.
- Learning loop: updates knowledge and priorities from successful and failed experiments.

## Existing scientific core
The existing Ising, Potts, and noisy cellular-automata engine is retained as a domain-specific simulation backend. Its event-sourced state, deterministic artifacts, resumability, hash verification, and self-tests are valuable infrastructure.

It is not, by itself, a general discovery system. It must become one experimental domain called by a broader discovery and hypothesis workflow.

## Decision principles
- Evidence and reproducibility over novelty claims.
- Useful discoveries over activity metrics.
- Cross-domain discovery over one fixed topic or market.
- Falsifiable experiments over speculative explanations.
- Preserve negative results; do not silently discard failed hypotheses.
- Do not label correlation as causation.
- Respect source licenses, privacy, compute budgets, and data integrity.
- No uncontrolled self-modifying code or unsupervised external side effects.
- Human approval for paid resources, external communication, deployment, or irreversible actions.

## Success measures
A system is progressing only when it produces verifiable outputs: a replicated pattern beyond baseline; a validated hypothesis with limits; a reusable dataset or pipeline; an algorithm or model that beats a defined baseline; a useful prototype with measured improvement; or a negative result that prevents future waste.

Sources scanned, records collected, workflow runs, and reports generated are operational metrics, not discovery success.

## Long-term loop
Ingest → Connect Knowledge → Detect Gaps/Patterns → Form Hypotheses → Design Experiments → Execute → Validate/Replicate → Produce Artifacts → Measure Utility → Learn → Repeat
