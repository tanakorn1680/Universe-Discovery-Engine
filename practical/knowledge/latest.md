# Practical Discovery — Latest Cycle

- Run: 2026-12-02T06:59:26.878447+00:00
- Query: `is:issue is:open label:"help wanted"`
- Raw issues: 30
- Passed initial filters: 30
- Passed content-quality filters: 6
- Verified open: 6
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 17
- GitHub candidates after quality filters: 6
- Hacker News Ask HN candidates: 17
- Evaluated across sources: 23
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| watch | github | open | 1/5 | 6.58 | [[JMX] ThreadMXBeanClient.findBlockedThreads uses dumpAllThreads(true, true), creating severe JMX serialization overhead ](https://github.com/oscarbol09/jvm-mcp/issues/344) | — | Little public engagement; Maintainers asked for help; Scope looks like a small tool or automation; Updated within 0 days; Problem evidence is insufficient or contains resolution signals; human validation required |
| watch | github | open | 0/5 | 5.83 | [[Bug]: Windows Debug 首次初始化数据库时迁移栈溢出（保持历史迁移不变）](https://github.com/AsterCommunity/AsterDrive/issues/718) | — | Little public engagement; Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | github | open | 1/5 | 5.45 | [fix(storage): blob lifecycle gaps 5 and 6 from #787 (staged dedup candidates, hash-keyed derived caches)](https://github.com/AsterCommunity/AsterDrive/issues/798) | — | Little public engagement; Maintainers asked for help; Updated within 0 days |
| watch | github | open | 1/5 | 5.45 | [A refused target does not say what is wrong with it](https://github.com/erkamyaman/angular-anything/issues/48) | — | Little public engagement; Maintainers asked for help; Updated within 0 days |
| watch | github | open | 1/5 | 5.45 | [replay and gate do not say which recording file is not valid JSON](https://github.com/erkamyaman/angular-anything/issues/47) | — | Little public engagement; Maintainers asked for help; Updated within 0 days |
| watch | github | open | 1/5 | 5.45 | [A goto path with a tab or a line break in it leaves the page under test](https://github.com/erkamyaman/angular-anything/issues/46) | — | Little public engagement; Maintainers asked for help; Updated within 0 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: How do you move on from an open-source project you've invested years in](https://news.ycombinator.com/item?id=50714247) | — | Little public engagement; Updated within 0 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: Best place to find useful AI knowledge?](https://news.ycombinator.com/item?id=50691799) | — | Little public engagement; Updated within 2 days |
| skip | hacker_news | unknown | 2/5 | 4.65 | [Ask HN: Is anyone using Gemini Live (3.8) in scaled production](https://news.ycombinator.com/item?id=50677377) | — | Little public engagement; Updated within 0 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: Do coding harnesses not have prompt queue management features?](https://news.ycombinator.com/item?id=50662997) | — | Little public engagement; Updated within 3 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: People who use Codex ultrafast, what workflows do you use it for?](https://news.ycombinator.com/item?id=50659983) | — | Little public engagement; Updated within 5 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: What do you all think of Rex (Superlogical)?](https://news.ycombinator.com/item?id=50657965) | — | Little public engagement; Updated within 4 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: Everything will get breached. How do you limit the blast radius?](https://news.ycombinator.com/item?id=50626772) | — | Some engagement (16 comments); Updated within 1 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: Why are you (still) not running models locally? (Part N)](https://news.ycombinator.com/item?id=50712094) | — | Some engagement (6 comments); Updated within 0 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: State of the Captcha](https://news.ycombinator.com/item?id=50601879) | — | Little public engagement; Updated within 3 days |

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
