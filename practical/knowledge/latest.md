# Practical Discovery — Latest Cycle

- Run: 2026-12-02T07:10:11.464809+00:00
- Query: `is:issue is:open label:"help wanted"`
- Raw issues: 30
- Passed initial filters: 30
- Passed content-quality filters: 8
- Verified open: 8
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 8
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 12
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| watch | github | open | 2/5 | 6.58 | [test: validate documented JSON responses in both tools references](https://github.com/cubrid-lab/cubrid-mcp-server/issues/601) | — | Public activity context only: 5 comments (excluded from opportunity score); Maintainers asked for help; Scope looks like a small tool or automation; Updated within 0 days; Problem evidence is insufficient or contains resolution signals; human validation required |
| watch | github | open | 0/5 | 5.83 | [kle7rx v. trip5 discussion - (partition tables, audio isolation, audio curve, VS1053 fixes, more)](https://github.com/trip5/ehRadio/issues/94) | — | Public activity context only: 479 comments (excluded from opportunity score); Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | github | open | 3/5 | 5.45 | [NetworkPolicy tests for blocking north/south traffic](https://github.com/kubernetes/kubernetes/issues/114369) | — | Public activity context only: 39 comments (excluded from opportunity score); Maintainers asked for help; Updated within 0 days |
| watch | github | open | 0/5 | 5.45 | [Let's document: loginctl](https://github.com/tldr-pages/tldr/issues/25733) | — | Low public activity (context only; not evidence of demand); Maintainers asked for help; Updated within 0 days |
| watch | github | open | 1/5 | 5.45 | [A blank span name gives an invalid span that ignores the parent](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1645) | — | Low public activity (context only; not evidence of demand); Maintainers asked for help; Updated within 0 days |
| watch | github | open | 0/5 | 5.45 | [Curation of downstream projects, adding optional dependencies on passagemath distributions](https://github.com/passagemath/passagemath/issues/248) | — | Public activity context only: 42 comments (excluded from opportunity score); Maintainers asked for help; Updated within 0 days |
| watch | github | open | 0/5 | 5.45 | [Build minified Android smoke test app in CI](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1522) | — | Low public activity (context only; not evidence of demand); Maintainers asked for help; Updated within 0 days |
| watch | github | open | 1/5 | 5.45 | [test integrity: completion should depend on tests surviving](https://github.com/PranavMishra28/kryn/issues/269) | — | Low public activity (context only; not evidence of demand); Maintainers asked for help; Updated within 0 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: How do you maintain depth of understanding and velocity when using AI?](https://news.ycombinator.com/item?id=49901420) | — | Public activity context only: 12 comments (excluded from opportunity score); Updated within 24 days |
| skip | hacker_news | unknown | 3/5 | 4.65 | [Ask HN: My Apple ID is locked for a week, Apple is a single point of failure](https://news.ycombinator.com/item?id=49976972) | — | Public activity context only: 6 comments (excluded from opportunity score); Updated within 53 days |
| skip | hacker_news | unknown | 3/5 | 4.65 | [Ask HN: Windows Signing for FOSS Projects](https://news.ycombinator.com/item?id=50223730) | — | Low public activity (context only; not evidence of demand); Updated within 38 days |
| skip | hacker_news | unknown | 3/5 | 4.47 | [Ask HN: How would you harden AI changes to a 1M-line legacy SaaS before review?](https://news.ycombinator.com/item?id=49045271) | — | Public activity context only: 16 comments (excluded from opportunity score) |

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
