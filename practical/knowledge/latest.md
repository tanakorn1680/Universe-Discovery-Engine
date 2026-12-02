# Practical Discovery — Latest Cycle

- Run: 2026-12-02T06:43:20.122799+00:00
- Query: `is:issue is:open label:"help wanted"`
- Raw issues: 30
- Passed initial filters: 30
- Passed content-quality filters: 3
- Verified open: 3
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 17
- GitHub candidates after quality filters: 3
- Hacker News Ask HN candidates: 17
- Evaluated across sources: 20
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Unverified or weak-evidence issues cannot be pursued automatically.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Reasons |
|---|---|---:|---:|---:|---|---|
| watch | github | open | 0/5 | 5.83 | [EPSS is not looked up for advisories whose own id is a CVE](https://github.com/OWASP/cve-lite-cli/issues/1906) | Some engagement (7 comments); Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | github | open | 2/5 | 5.45 | [How-to: run a research queue in a loop, bounded and stoppable, with a stub-agent CI smoke (tutorial slice 7, #1661)](https://github.com/pyrite-wiki/pyrite/issues/1668) | Little public engagement; Maintainers asked for help; Updated within 0 days |
| watch | github | open | 0/5 | 5.45 | [Pyrite in 20 minutes keeps Act one and links to the flagship tutorial (epic #1661, Decision 5)](https://github.com/pyrite-wiki/pyrite/issues/2015) | Little public engagement; Maintainers asked for help; Updated within 0 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: How do you move on from an open-source project you've invested years in](https://news.ycombinator.com/item?id=50714247) | Little public engagement; Updated within 0 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: Best place to find useful AI knowledge?](https://news.ycombinator.com/item?id=50691799) | Little public engagement; Updated within 2 days |
| skip | hacker_news | unknown | 2/5 | 4.65 | [Ask HN: Is anyone using Gemini Live (3.8) in scaled production](https://news.ycombinator.com/item?id=50677377) | Little public engagement; Updated within 0 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: Do coding harnesses not have prompt queue management features?](https://news.ycombinator.com/item?id=50662997) | Little public engagement; Updated within 3 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: People who use Codex ultrafast, what workflows do you use it for?](https://news.ycombinator.com/item?id=50659983) | Little public engagement; Updated within 5 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: What do you all think of Rex (Superlogical)?](https://news.ycombinator.com/item?id=50657965) | Little public engagement; Updated within 4 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: Everything will get breached. How do you limit the blast radius?](https://news.ycombinator.com/item?id=50626772) | Some engagement (16 comments); Updated within 1 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: Why are you (still) not running models locally? (Part N)](https://news.ycombinator.com/item?id=50712094) | Some engagement (6 comments); Updated within 0 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: State of the Captcha](https://news.ycombinator.com/item?id=50601879) | Little public engagement; Updated within 3 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: How do you identify video samples that were mistakenly deleted?](https://news.ycombinator.com/item?id=50572231) | Little public engagement; Updated within 11 days |
| skip | hacker_news | unknown | 0/5 | 4.65 | [Ask HN: Should we shut down current AI strategy? Vent Your Heart Out](https://news.ycombinator.com/item?id=50542654) | Some engagement (6 comments); Updated within 12 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: How do you maintain depth of understanding and velocity when using AI?](https://news.ycombinator.com/item?id=49901420) | Some engagement (12 comments); Updated within 24 days |

## Decision policy

- `pursue` means eligible for human review, not automatic approval to build.
- Verify the issue is still open, understand its context, and check existing solutions before selecting a prototype.
- Evidence count is textual clue coverage only, not a probability or market-demand score.
- A pursue label only opens human review; willingness to pay and business viability remain unverified.
- Human review must validate affected users, frequency, cost, and existing alternatives.
- Do not infer market demand from comments alone.

## Assumptions and limitations

- Public GitHub issue activity is only a weak proxy for user pain.
- Discovery covers GitHub Issues and Ask HN only; neither is representative of all users or markets.
- Ask HN entries are public discussions, not independently verified problems or open tickets.
- Opportunity score uses gap, feasibility, and impact; comment activity is reported separately and excluded from ranking and total.
- Scoring is deterministic heuristics, not an ML model.
- Issue text and metadata are untrusted external input.
