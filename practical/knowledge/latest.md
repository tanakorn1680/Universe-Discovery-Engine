# Practical Discovery — Latest Cycle

- Run: 2026-12-02T08:47:44.914184+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 28
- Passed content-quality filters: 23
- Verified open: 23
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 23
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 27
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| skip | github | open | 1/5 | 5.78 | [android type follow-ups: long text can outlast MCP timeouts, Alt path untested below API 34, key-before-paste unchecked ](https://github.com/kaeawc/simee/issues/1420) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 5.78 | [M2 · education, templates, the full jurisdiction set, tax-year export, Red day, simulator](https://github.com/dennisfsilva/proof-of-calm/issues/23) | — | Public activity context only: 5 comments (excluded from opportunity score); Scope looks like a small tool or automation; Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 5.78 | [Tool calls fail: argument fragments are split into separate nameless calls](https://github.com/JoShMiQueL/opencode-devin/issues/51) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 5.78 | [bug: Monaco search tools messages are visible outside the Dev UI Text Editor](https://github.com/quarkiverse/quarkus-flow/issues/1156) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 5.03 | [[ti_custom] CEL input: cursor.last_timestamp is overwritten on every poll with no monotonic guard, so added_after can mo](https://github.com/elastic/integrations/issues/22763) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 4.65 | [Gears core platform scope v1.0](https://github.com/constructorfabric/gears-rust/issues/5448) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [P3: Editor shows "Some information is invalid" and a partial note list while a large Private collection is still syncing](https://github.com/mdbase-dev/mdbase-connect/issues/2403) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [perf(redpanda): 限制帖子统计与热度的聚合批次，写库跟不上时暂停拉取](https://github.com/l0sgAi/qubar/issues/335) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 3/5 | 4.65 | [Agent execution chain lacks evidence gates: silent failures (cp-then-echo, swallowed env errors, no proactive progress)](https://github.com/NousResearch/hermes-agent/issues/162808) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[9.0][source-build] Could not find BROTLIDEC using the following names: brotlidec](https://github.com/dotnet/runtime/issues/112423) | — | Public activity context only: 7 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 3/5 | 4.65 | [[LUM-05] feat(documents): implement private document intake and upload status](https://github.com/Triad-Weave/Lumen/issues/5) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [Track breaking changes for LightNet v5](https://github.com/LightNetDev/LightNet/issues/362) | — | Public activity context only: 16 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [Stop silently swallowing 8 errors in surgeon/ (part 1)](https://github.com/ChardXBT/skill-surgeon/issues/2) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [System.Data.OleDb.Tests crash with exit code -1073740771](https://github.com/dotnet/runtime/issues/112360) | — | Public activity context only: 7 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [Desktop composer test cannot find the narrow composer in merge queue](https://github.com/t3grp/agenticos/issues/322) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |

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
