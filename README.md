# Universe Intelligence — Universe Discovery Engine

ระบบข่าวกรองโลกและผู้ช่วยตัดสินใจเพื่อการดำเนินชีวิต เปลี่ยนข้อมูลจากโลกจริงให้เป็นความเข้าใจ การคาดการณ์ ทางเลือก และการกระทำที่ตรวจสอบผลได้

เป้าหมายไม่ใช่รวบรวมข่าวให้มากที่สุด แต่ช่วยให้ผู้ใช้เข้าใจความเปลี่ยนแปลง ค้นพบโอกาส มองเห็นความเสี่ยง และตัดสินใจได้ดีขึ้น ทั้งเรื่องรายได้ งาน ธุรกิจ การเงิน เทคโนโลยี สังคม สิ่งแวดล้อม วิทยาศาสตร์ และชีวิตประจำวัน

## หลักการออกแบบ
1. Evidence before opinion — แยกข้อเท็จจริง ข้อกล่าวอ้าง สมมติฐาน และการคาดการณ์
2. Provenance by default — ข้อมูลสำคัญย้อนกลับไปยังแหล่งที่มา เวลา และวิธีแปลงได้
3. Connect, don't merely collect — เชื่อมโยงเหตุการณ์และปัจจัยข้ามสาขา
4. Forecasts must be testable — ระบุกรอบเวลา ความน่าจะเป็น สมมติฐาน และวัดผลย้อนหลัง
5. Decisions are contextual — พิจารณาเป้าหมาย ทรัพยากร ข้อจำกัด และความเสี่ยง
6. Action over noise — แจ้งเตือนเฉพาะสิ่งที่มีนัยสำคัญ
7. Human authority — ไม่ใช้จ่ายเงิน ติดต่อบุคคล หรือทำสิ่งย้อนกลับไม่ได้โดยไม่ได้รับอนุญาต

## Architecture
World Observation → Evidence & Knowledge → Intelligence & Discovery → Forecasting & Simulation → Decision Intelligence → Personal Assistant → Feedback & Learning

รายละเอียดอยู่ใน VISION.md, UNIVERSE_DISCOVERY_ARCHITECTURE.md, PRODUCT_SPEC.md, ROADMAP.md และ STATUS.md

## Existing assets to preserve
- engine.py: scientific simulation backend for Ising 2D, Potts q=3, and noisy cellular automata (PCA).
- Event-sourced state, content-addressed artifacts, resumability, hash verification, deterministic execution, and self-tests.
- Existing scientific state and reports.
- practical/: optional legacy research/scanning module; not the central product.

The scientific engine remains a specialist experiment backend. It is not the world-intelligence system itself. Do not replace or rewrite it as part of this transition.

## Delivery model
The intended assistant checks supported sources on a schedule, processes changed information, and sends a concise daily brief, urgent alerts only when justified, and weekly trend reviews. Hourly checks are a monitoring cadence, not a promise of hourly messages. Source update frequency, terms, reliability, and cost determine polling.

## First ingestion pilot

A bounded RSS/RDF/Atom ingestion foundation now exists under `world_intelligence/`. The enabled production sources are the official USGS past-day earthquake Atom feed (five-minute polling) and TPSO monthly CPI (daily polling). The TPSO adapter passed live GitHub Actions ingestion against the official API: October 2569, base year 2566, national type `TG`, 175 observations, and zero duplicates on repeat. The Thai Government Data Catalog lists the dataset as Open Data Common (G0), public, and without access restrictions; the production source is enabled with TPSO attribution and a 45-day content freshness threshold. A World Bank Indicators API adapter covers annual Thailand GDP growth, inflation, and unemployment in tests, but live requests timed out from GitHub Actions, so it remains disabled. Annual macro statistics are delayed indicators, not live market quotes. The legacy Bank of Thailand FX RSS endpoint remains disabled because a live GitHub Actions check returned HTTP 404 on 2026-12-03. BOT's replacement API still requires verification of its official request/response schema and credentials. Run `python -m world_intelligence.run --check` for a local registry check (no network), or `python -m world_intelligence.run` to ingest. A manually triggered GitHub Actions smoke test fetched 200 live USGS items, stored 200 records on the first pass, and stored zero duplicates on an identical second pass. Generate a traceable magnitude summary with `python -m world_intelligence.earthquakes --store state-world-intelligence`; every listed event includes its source URL and evidence snapshot hash. Magnitude bands are descriptive only, not local hazard estimates. Export the append-only evidence store before moving it between runners with `python -m world_intelligence.backup export --store state-world-intelligence --archive evidence-backup.zip`; restore with `python -m world_intelligence.backup restore --archive evidence-backup.zip --store state-world-intelligence`. Restore verifies file hashes and refuses conflicting existing files. Check source freshness and raw-evidence integrity with `python -m world_intelligence.health --store state-world-intelligence`; sources older than three configured polling intervals are reported as stale by default. Generate a deterministic daily digest with `python -m world_intelligence.briefing --store state-world-intelligence` (JSON is available with `--format json`). It combines source health, source-item revisions from the last 24 hours, and the stored USGS earthquake summary. It does not claim global significance, causality, forecasts, or personalized advice. Human-reviewed opportunity/risk candidates can be represented with `world_intelligence.triage.SignalCandidate` and stored via `EvidenceStore.save_signal_candidate()`. Triage uses analyst-entered impact, urgency, actionability, and reversibility dimensions to prioritize review—not to estimate probability, returns, or recommend action. Candidates retain evidence hashes and are included in portable backups. See `STATUS.md` before enabling other sources.

## Revenue Engine (zero-budget pilot)

A separate affiliate-first revenue track is documented in `docs/REVENUE_ENGINE.md`. Its first measurement foundation records privacy-minimal clicks, conversions, confirmed commissions, refunds, and costs in an idempotent local ledger using integer satang. It does not yet discover affiliate programs, publish content, or generate income; human approval remains required for offers and publication.

## Engineering standards
- Preserve raw evidence immutably; version normalized records and transformations.
- Record source identity, retrieval time, event/publication time, license/terms, checksum, and lineage.
- Never turn an unverified claim into a fact.
- Keep uncertainty, counter-evidence, and negative results.
- Evaluate forecasts against baselines and actual outcomes.
- Minimize personal data; do not ingest sensitive data by default.
- Respect source terms, privacy, budgets, and access controls.
- A milestone is complete only when a real end-to-end workflow runs and its utility is measured.
