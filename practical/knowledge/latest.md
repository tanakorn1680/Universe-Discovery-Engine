# Practical Discovery — Latest Cycle

- Run: 2026-12-02T07:17:40.262163+00:00
- Query: `is:issue is:open label:"help wanted"`
- Raw issues: 30
- Passed initial filters: 30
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
| watch | github | open | 1/5 | 5.78 | [[Feature Request]: `mw translate export\|import`](https://github.com/tyrann0us/mw-cli/issues/47) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Scope looks like a small tool or automation; Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[Feature Request]: `mw abusefilter list`](https://github.com/tyrann0us/mw-cli/issues/46) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [[Feature Request]: `mw cargo recreate`](https://github.com/tyrann0us/mw-cli/issues/45) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [[Feature Request]: `mw search index`](https://github.com/tyrann0us/mw-cli/issues/44) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [[Feature Request]: `mw user 2fa disable`](https://github.com/tyrann0us/mw-cli/issues/43) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[Feature Request]: `mw smw property list`](https://github.com/tyrann0us/mw-cli/issues/42) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [[Feature Request]: `mw smw rebuild`](https://github.com/tyrann0us/mw-cli/issues/41) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[Feature Request]: `mw site stats`](https://github.com/tyrann0us/mw-cli/issues/40) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [[Feature Request]: `mw interwiki list\|add\|remove`](https://github.com/tyrann0us/mw-cli/issues/39) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[Feature Request]: `mw namespace list`](https://github.com/tyrann0us/mw-cli/issues/38) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[Feature Request]: `mw page links`](https://github.com/tyrann0us/mw-cli/issues/37) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[Feature Request]: `mw page undelete`](https://github.com/tyrann0us/mw-cli/issues/36) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [[Feature Request]: `mw page delete --by=<user>`](https://github.com/tyrann0us/mw-cli/issues/35) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[Feature Request]: `mw log list`](https://github.com/tyrann0us/mw-cli/issues/34) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [[Feature Request]: `mw user rename`](https://github.com/tyrann0us/mw-cli/issues/33) | — | Low public activity (context only; not evidence of demand); Repository seeks a contributor (context only; not user-demand evidence); Updated within 0 days |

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
