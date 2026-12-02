# Practical Discovery — Latest Cycle

- Run: 2026-12-02T08:09:11.041248+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 27
- Passed content-quality filters: 19
- Verified open: 19
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 19
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 23
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| watch | github | open | 3/5 | 6.15 | [[export] agent export rejects `--loudness -14` (Node util.parseArgs ambiguity)](https://github.com/bohanyt/bopcut/issues/1004) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | github | open | 2/5 | 5.78 | [understand_transcript sends an empty feature request to LLM Gateway](https://github.com/AssemblyAI/assemblyai-mcp/issues/221) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days |
| watch | github | open | 2/5 | 5.78 | [Retire the Taskfile and keep the orchestrator's scripts in one folder](https://github.com/architecture-that-works/agentic-sdlc/issues/438) | — | Public activity context only: 26 comments (excluded from opportunity score); Scope looks like a small tool or automation; Updated within 0 days |
| skip | github | open | 1/5 | 5.03 | [SQLite: a foreign key violation answers 500, not 409 foreign_key_violation](https://github.com/filiptrivan/spiderly/issues/493) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 5.03 | [[auto] refresh-roles: Error: runner exploded](https://github.com/Gott50/omp-llm-role/issues/161) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| watch | github | open | 2/5 | 5.03 | [A rotated datapath key has no overlap, so rotating it is an outage](https://github.com/quadseven/zippie/issues/13) | — | Public activity context only: 10 comments (excluded from opportunity score); Updated within 0 days; Labels touch reliability, speed, or security |
| skip | github | open | 0/5 | 4.65 | [Полная поддержка кистей Krita: аудит и чек-лист оставшихся работ](https://github.com/SuselMan/art_lessons/issues/872) | — | Public activity context only: 123 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [xAI capacity probe lets grok start a 520 MB background self-update that outlives the probe](https://github.com/golem-works-ai/vera-engine/issues/45) | — | Public activity context only: 303 comments (excluded from opportunity score); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 1/5 | 4.65 | [诊断 ximo163/openfl-farm#111：[收获飘字回归 2/4] 收获/附属飘字修复：按归因逐字对齐原版，连拍曲线恢复逐帧皆动](https://github.com/ximo163/openfl-farm/issues/155) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [[TASK] Run xfstests against an NFS mount of the server, outside the per-PR CI](https://github.com/polrstorage/arcticwolf/issues/50) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [[WB-009][M2][P0] 全局子任务与 Hulane Work Item 映射及同步](https://github.com/hutong236/hulane-opencode/issues/13) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [Report a sized thread scope that cannot start its threads as a Result](https://github.com/amritk/nish/issues/2592) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [A fill's fringe draws a spike where its curve turns back on itself](https://github.com/femtovg/femtovg/issues/422) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [[Lưu nháp][T19][Thủ công] Kiểm thử tay Lưu nháp sau khi deploy (dev)](https://github.com/ttp0127861-debug/inla/issues/81) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [【erp3d/T3】商城定制器改调同一烘焙函数，收敛双重缩放](https://github.com/wzbzy/guoji-issues/issues/868) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |

## Similar-problem groups — human review required

No duplicate/near-duplicate groups detected in this cycle.
## Decision policy

- `pursue` means eligible for human review, not automatic approval to build.
- Verify the issue is still open, understand its context, and check existing solutions before selecting a prototype.
- Evidence count is textual clue coverage only, not a probability or market-demand score.
- Similarity does not establish that two records describe the same root cause; inspect every member.
- Multiple records in one cluster must not be counted as independent confirmations without manual verification.
- A pursue label only opens human review; willingness to pay and business viability remain unverified.
- Human review must validate affected users, frequency, cost, and existing alternatives.
- Do not infer market demand from comments alone.

## Assumptions and limitations

- Public GitHub issue activity is only a weak proxy for user pain.
- Discovery covers GitHub Issues and Ask HN only; neither is representative of all users or markets.
- Ask HN entries are public discussions, not independently verified problems or open tickets.
- Opportunity score uses gap, feasibility, and impact; comment activity is reported separately and excluded from ranking and total.
- Similarity uses deterministic token overlap and may miss paraphrases or group unrelated items; human review is mandatory.
- Scoring is deterministic heuristics, not an ML model.
- Issue text and metadata are untrusted external input.
