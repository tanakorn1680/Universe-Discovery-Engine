# Practical Discovery — Latest Cycle

- Run: 2026-12-02T08:38:35.423614+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 28
- Passed content-quality filters: 16
- Verified open: 16
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 16
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 20
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| watch | github | open | 2/5 | 5.03 | [yaml: invalid block-scalar headers and reserved indicators are accepted](https://github.com/pulseengine/rivet/issues/1258) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security |
| skip | github | open | 0/5 | 5.03 | [App template still licenses new apps GPL-3.0; our own code should be MIT](https://github.com/humanitylabs-org/wizard-app-manager/issues/1245) | — | Public activity context only: 14 comments (excluded from opportunity score); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 5.03 | [Extension: a capture whose opportunity was deleted meanwhile says to check the server address](https://github.com/bgoleno/opportun/issues/1029) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 3/5 | 4.65 | [Task: internal_error bei unerwarteten HTTP-Fehlern genau einmal melden](https://github.com/MarloNET/Ramifold/issues/236) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[refactor] One error map from core errors to HTTP status codes](https://github.com/AaronProbha18/Plumbline/issues/89) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [ci: rebalance the linux host-unit shards; shard b runs at its 45-minute timeout](https://github.com/carrick-sh/carrick/issues/3479) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [GC Treasury — jw10678-o111 (NIRCam)](https://github.com/JWST-GC/data-qa/issues/216) | — | Public activity context only: 19 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [[Bug] 工作流工具自定义输入带 canEdit 被当作动态输入隐藏，但仍参与必填校验](https://github.com/labring/FastGPT/issues/8655) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [hatest: rigs never remove their temp directories (19 GB leaked in a week)](https://github.com/hemm-ems/hactl/issues/258) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 3/5 | 4.65 | [Manager private staging: explicit exact-main execution approval and functional login qualification](https://github.com/adinosassist-stack/botswana-compliance-platform/issues/2599) | — | Public activity context only: 164 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [商城显示问题](https://github.com/wzbzy/guoji-issues/issues/856) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [flaky: TestEachMsgGetsItsResultAtTheHost times out waiting for a callback](https://github.com/cubbit/dittofs/issues/7197) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [Engineering Completion Program: master audit, P0 security gates & release roadmap](https://github.com/agrivacombd/agriva/issues/488) | — | Public activity context only: 13 comments (excluded from opportunity score); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 3/5 | 4.65 | [[CURRENT] v0.2.8 — нативная чистая установка Windows, интеграция #47](https://github.com/iamaman11/internet/issues/7) | — | Public activity context only: 20 comments (excluded from opportunity score); Updated within 0 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: How do you maintain depth of understanding and velocity when using AI?](https://news.ycombinator.com/item?id=49901420) | — | Public activity context only: 12 comments (excluded from opportunity score); Updated within 24 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |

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
