# Practical Discovery — Latest Cycle

- Run: 2026-12-02T07:29:54.982515+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 28
- Passed content-quality filters: 20
- Verified open: 20
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 20
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 24
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| watch | github | open | 1/5 | 5.78 | [Scheduled fetches: nightly summary (automated)](https://github.com/parvathibntglobal/Model-Information-Board/issues/505) | — | Public activity context only: 47 comments (excluded from opportunity score); Scope looks like a small tool or automation; Updated within 0 days |
| watch | github | open | 0/5 | 5.03 | [[BUG] [DSAV] AvPagination dépasse en mobile](https://github.com/avenirs-esr/AVENIRS-Project/issues/3302) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security |
| watch | github | open | 0/5 | 5.03 | [The Morph Ball room's power-bomb wall closes its screen to the camera, not only to the display](https://github.com/MrJackSpade/SuperMetroidDecomp/issues/4195) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security |
| skip | github | open | 2/5 | 4.72 | [[Legend Mod][Architecture] Native TypeScript migration: Phase 1 classic-script compiler and zero-intentional-runtime-cha](https://github.com/jimboy3100/jimboy3100.github.io/issues/82) | — | Public activity context only: 69 comments (excluded from opportunity score); Scope looks like a small tool or automation; Scope looks like a large system change; Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [分类问题](https://github.com/wzbzy/guoji-issues/issues/893) | — | Public activity context only: 22 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [[F04.02] Time-based events](https://github.com/LeafAI/apexes/issues/252) | — | Public activity context only: 43 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [Support mounted macOS SwiftUI Slider binding interaction for audio seeking](https://github.com/jwfriese/Fleet/issues/132) | — | Public activity context only: 6 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [Please "set tx 17" to have 28dBm TX - Confusion](https://github.com/IoTThinks/EasySkyMesh/issues/139) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [Antigravity live adapter (observability and acp control)](https://github.com/xchrisbailey/scroll/issues/6) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [AudioCurve: only the first 25 ms of each frame reaches the curve, and keys start one frame late](https://github.com/NatronGitHub/openfx-arena/issues/326) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [ListView port follow-ups: move remaining items controls onto the WinUI infrastructure](https://github.com/unoplatform/uno/issues/26979) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [merge-pr.sh --release-hold merges a long-held PR on checks that predate main's movement: two consumer mains went red on ](https://github.com/2AMLogic/loom/issues/16144) | — | Public activity context only: 16 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [10-member cap can be exceeded by concurrent registrations (count-then-insert race)](https://github.com/Jeraldchen/ten/issues/4) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[GOAL] Remote drive provider seam: interface + config-driven HTTP backend + drive UI slots](https://github.com/IstiN/flutter_agent_harness/issues/2573) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [Objective: world facts project into an attributed, bounded graph of entities, claims and evidence](https://github.com/clockgrove/clockgrove/issues/543) | — | Public activity context only: 16 comments (excluded from opportunity score); Updated within 0 days |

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
