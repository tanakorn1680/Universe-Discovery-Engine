# Universe Intelligence — Vision

## Mission
สร้างระบบข่าวกรองโลกและผู้ช่วยตัดสินใจเพื่อการดำเนินชีวิต ซึ่งเฝ้าสังเกตข้อมูลจากหลายสาขา ทำความเข้าใจความเปลี่ยนแปลง เชื่อมโยงเหตุการณ์ ค้นหาโอกาสและความเสี่ยง คาดการณ์สถานการณ์ และช่วยเลือกแนวทางที่เหมาะสมกับเป้าหมายและข้อจำกัดของผู้ใช้

ระบบต้องทำให้ผู้ใช้ใช้ชีวิตได้อย่างมีข้อมูลมากขึ้น ไม่ใช่รับข่าวมากขึ้น เป้าหมายคือเพิ่มคุณภาพการตัดสินใจ ลดความเสี่ยงที่หลีกเลี่ยงได้ ค้นพบโอกาสที่มีหลักฐาน และช่วยลงมือทำอย่างมีเหตุผล

## What it is
- A personal world-intelligence assistant.
- A cross-domain evidence and knowledge system.
- A continuous monitor that detects meaningful changes.
- A forecasting and scenario-analysis system whose predictions are scored.
- A decision-support tool that compares actions under uncertainty.
- A learning system that measures whether reports and recommendations were useful.

## What it is not
- Not a generic news aggregator or notification firehose.
- Not an oracle that claims to know the future.
- Not an autonomous agent allowed to spend money, trade, contact people, or make irreversible decisions.
- Not a substitute for professional medical, legal, or financial advice.
- Not a system that treats correlation, popularity, or AI confidence as proof.

## Core reasoning principles
1. Systems thinking: model interactions, feedback loops, delays, dependencies, and unintended consequences.
2. Scientific method: distinguish observations from claims and hypotheses; seek disconfirming evidence.
3. Bayesian reasoning: update confidence as evidence changes; represent uncertainty explicitly.
4. Causal inference: do not infer causation from correlation; identify confounders and alternatives.
5. Decision theory: compare expected outcomes, downside risk, reversibility, and opportunity cost.
6. Operations research: allocate limited time, money, attention, and compute efficiently.
7. Behavioral science: account for cognitive bias, incentives, and human behavior.
8. Network science: analyze dependencies, influence paths, and propagation of shocks.
9. Pragmatism: evaluate knowledge by whether it improves real decisions or solves problems.
10. Epistemic humility: state what is unknown, what would change the conclusion, and when not to act.

## Domains
The system is domain-open but should expand deliberately:
- Personal economy, cost of living, employment, skills, and income opportunities.
- Business, markets, supply chains, and technology adoption.
- Science, engineering, medicine and public-health information with strict evidence and safety boundaries.
- Government policy, law, public services, and geopolitics.
- Environment, weather, climate, hazards, and natural resources.
- Local events, infrastructure, transport, and community conditions.
- Education, productivity, tools, and practical problem solving.

Domains are adapters and knowledge vocabularies, not isolated intelligence silos. Cross-domain links are central.

## Core architecture
1. World Observation — source registry, scheduled polling, change detection, and event intake.
2. Evidence & Knowledge — immutable source snapshots, normalized observations, claims, entities, events, relationships, and temporal history.
3. Intelligence & Discovery — deduplication, trend/change detection, anomalies, contradictions, causal analysis, risks, opportunities, and knowledge gaps.
4. Forecasting & Simulation — forecast questions, time horizons, scenarios, probabilities, baselines, and backtesting.
5. Decision Intelligence — objectives, constraints, alternatives, expected utility, downside, reversibility, and recommended next actions.
6. Personal Assistant — daily brief, urgent alerts, weekly review, explanations, and user feedback.
7. Feedback & Learning — forecast scoring, recommendation outcomes, source-quality updates, and priority adjustment.

## Evidence and forecast standards
- Preserve source, publication/event time, retrieval time, license/terms, checksum, and transformation lineage.
- Distinguish fact, observation, claim, inference, hypothesis, forecast, recommendation, and outcome.
- Attach evidence and counter-evidence to material conclusions.
- Forecasts specify the question, target, horizon, resolution criteria, probability, assumptions, and timestamp.
- Evaluate calibration and accuracy against simple baselines; retain misses and revisions.
- Display confidence only when it has a defined basis. Do not invent numerical probabilities.
- Report stale, incomplete, conflicting, or low-quality data explicitly.

## Personalization and privacy
Personal context is optional, explicit, minimal, and user-controlled. Store goals and constraints only when needed. Sensitive health, financial, identity, or relationship data must not be collected by default. Separate general world knowledge from user-specific context and apply access controls.

## Autonomy and safety
The system may retrieve permitted public data, deduplicate, summarize, detect changes, and prepare analysis within bounded budgets. It must not bypass access controls, violate licenses, execute arbitrary downloaded code, place trades, spend money, contact people, publish externally, or perform irreversible actions without explicit approval.

For high-impact medical, legal, financial, or safety matters, provide sources, uncertainty, conservative next steps, and recommend qualified professionals where appropriate.

## Success measures
- Source coverage and freshness for selected use cases.
- Provenance completeness and data quality.
- Alert precision and missed important events.
- Forecast calibration and performance versus baseline.
- Decision usefulness and user-confirmed outcomes.
- Time saved, avoidable cost/risk reduced, and validated opportunities discovered.
- Reproducibility, reliability, and operating cost.

Downloads, number of sources, generated reports, AI calls, and workflow counts are diagnostics only.

## Long-term loop
Observe → Preserve → Understand → Connect → Detect → Explain → Forecast → Compare Actions → Recommend → Learn from Outcomes → Repeat.
