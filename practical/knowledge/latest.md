# Practical Discovery — Latest Cycle

- Run: 2026-12-02T07:07:44.002541+00:00
- Query: `is:issue is:open label:"help wanted"`
- Raw issues: 30
- Passed initial filters: 30
- Passed content-quality filters: 6
- Verified open: 6
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 28
- GitHub candidates after quality filters: 6
- Hacker News Ask HN candidates: 28
- Evaluated across sources: 34
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| watch | github | open | 0/5 | 5.83 | [kle7rx v. trip5 discussion - (partition tables, audio isolation, audio curve, VS1053 fixes, more)](https://github.com/trip5/ehRadio/issues/94) | — | Engagement 479 comments (log-scaled, not linear); Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | hacker_news | unknown | 1/5 | 5.78 | [Ask HN: How do you maintain APIs](https://news.ycombinator.com/item?id=50676068) | — | Little public engagement; Scope looks like a small tool or automation; Updated within 3 days |
| watch | github | open | 1/5 | 5.45 | [A blank span name gives an invalid span that ignores the parent](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1645) | — | Little public engagement; Maintainers asked for help; Updated within 0 days |
| watch | github | open | 0/5 | 5.45 | [Curation of downstream projects, adding optional dependencies on passagemath distributions](https://github.com/passagemath/passagemath/issues/248) | — | Engagement 42 comments (log-scaled, not linear); Maintainers asked for help; Updated within 0 days |
| watch | github | open | 0/5 | 5.45 | [Build minified Android smoke test app in CI](https://github.com/open-telemetry/opentelemetry-kotlin/issues/1522) | — | Little public engagement; Maintainers asked for help; Updated within 0 days |
| watch | github | open | 1/5 | 5.45 | [test integrity: completion should depend on tests surviving](https://github.com/PranavMishra28/kryn/issues/269) | — | Little public engagement; Maintainers asked for help; Updated within 0 days |
| watch | github | open | 0/5 | 5.45 | [Unpolished Writings](https://github.com/abdullahreed4/Islamic-Information-Science/issues/1) | — | Little public engagement; Maintainers asked for help; Updated within 0 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: How do you maintain depth of understanding and velocity when using AI?](https://news.ycombinator.com/item?id=49901420) | — | Some engagement (12 comments); Updated within 24 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: Dark mode for HN please? (2026)](https://news.ycombinator.com/item?id=50160116) | — | Some engagement (14 comments); Updated within 36 days |
| skip | hacker_news | unknown | 3/5 | 4.65 | [Ask HN: My Apple ID is locked for a week, Apple is a single point of failure](https://news.ycombinator.com/item?id=49976972) | — | Some engagement (6 comments); Updated within 53 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: GitHub won't let me sign in and it's frustrating me](https://news.ycombinator.com/item?id=50699863) | — | Little public engagement; Updated within 1 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: Anyone know someone at GitHub to help expedite a support request?](https://news.ycombinator.com/item?id=50618910) | — | Little public engagement; Updated within 8 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: How are tech recruiters assessed on their recruiting skills?](https://news.ycombinator.com/item?id=50609394) | — | Some engagement (5 comments); Updated within 4 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: Anyone else blurting?](https://news.ycombinator.com/item?id=50537272) | — | Some engagement (10 comments); Updated within 9 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: OpenAI Astra post-launch slump?](https://news.ycombinator.com/item?id=50493498) | — | Some engagement (6 comments); Updated within 8 days |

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
