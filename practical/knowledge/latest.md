# Practical Discovery — Latest Cycle

- Run: 2026-12-02T07:41:23.218696+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 28
- Passed content-quality filters: 21
- Verified open: 21
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 21
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 25
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| skip | github | open | 1/5 | 6.15 | [bug(lifecycle): 'Plugin cliq consumer is closed' loop (~2/s) after thinking-placeholder cleanup failures; replies stop u](https://github.com/sprintberlin/openclaw-cliq/issues/351) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 3/5 | 4.65 | [SPEC.md cites the mail server stubs that replace the deleted mail scenarios (pair of ops #532)](https://github.com/catenahq/catena-ce/issues/260) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [`Config` and `ConfigurableResource` constructors aren't type-checked under ty](https://github.com/dagster-io/dagster/issues/34506) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [AppShell: ignore stale board and connection responses](https://github.com/vtmocanu/uzi/issues/4902) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [[AI 网站审查] 2026-12-02T07:39:26.326Z](https://github.com/jason33333333/trading-aggregation-v2/issues/15) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 4.65 | [[Follow-up] 成员改角色路径（UpdateMemberRole / MerchantUpdateRole）对 pending 成员仍同步角色模板 → 假 role_errors 或硬失败](https://github.com/HiJohns/tuneloop/issues/2815) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 4.65 | [feat: Custom font for Sofascore](https://github.com/heval99/Heval-Morphe-Patches/issues/213) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 4.65 | [feat(i18n): localize shared UI and app shell interfaces](https://github.com/happyvertical/smrt/issues/5867) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 4.65 | [Add issue templates](https://github.com/kavyagupta3011/vayusense/issues/5) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 4.65 | [Fix the overlapping text in EVS Explorer: SOlat System](https://github.com/nandita-dot/vaayana/issues/2) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 3/5 | 4.65 | [Cycle 0158: the Study arranges itself from a window with no editor open](https://github.com/laststance/codebook/issues/398) | — | Public activity context only: 22 comments (excluded from opportunity score); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 1/5 | 4.65 | [[Diagnostics][Diagram/Formula/Process] Rogowski Coil Engineering and Enclosed-Current Inference](https://github.com/VEST-Tokamak/vaft/issues/2386) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 3/5 | 4.65 | [action describe / actions MCP: typed email target is a literal placeholder; schema regex $ accepts a trailing newline](https://github.com/manaty/ameesh/issues/6908) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [Crew line, backup (Nov 27)](https://github.com/lamontaes/Political-Game-Git/issues/10703) | — | Public activity context only: 259 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [Phase 4h — Crafting model](https://github.com/WestonChan/ddo-data/issues/72) | — | Public activity context only: 7 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |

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
