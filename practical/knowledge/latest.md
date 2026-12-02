# Practical Discovery — Latest Cycle

- Run: 2026-12-02T06:40:30.353490+00:00
- Query: `is:issue is:open label:"help wanted"`
- Raw issues: 30
- Passed initial filters: 30
- Passed content-quality filters: 3
- Verified open: 3
- Verification unavailable: 30
- GitHub candidates after quality filters: 3
- Hacker News Ask HN candidates: 30
- Evaluated across sources: 33
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Unverified or weak-evidence issues cannot be pursued automatically.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Reasons |
|---|---|---:|---:|---:|---|---|
| watch | github | open | 0/5 | 6.60 | [kle7rx v. trip5 discussion - (partition tables, audio isolation, audio curve, VS1053 fixes, more)](https://github.com/trip5/ehRadio/issues/94) | Engagement 479 comments (log-scaled, not linear); Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security; High comment count without a small-tool shape; impact capped |
| watch | hacker_news | unknown | 0/5 | 5.33 | [Tell HN: Don't use AI to write your comments or they'll get automatically killed](https://news.ycombinator.com/item?id=50685061) | Engagement 69 comments (log-scaled, not linear); Updated within 0 days |
| watch | github | open | 1/5 | 5.20 | [Windows: UDP links fail with WinError 10054 (ConnectionResetError)](https://github.com/kestrel-research/flypi/issues/21) | Some engagement (8 comments); Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | github | open | 0/5 | 5.05 | [EPSS is not looked up for advisories whose own id is a CVE](https://github.com/OWASP/cve-lite-cli/issues/1906) | Some engagement (5 comments); Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| skip | hacker_news | unknown | 0/5 | 4.75 | [Ask HN: Everything will get breached. How do you limit the blast radius?](https://news.ycombinator.com/item?id=50626772) | Some engagement (16 comments); Updated within 1 days |
| skip | hacker_news | unknown | 1/5 | 4.65 | [Ask HN: How do you maintain depth of understanding and velocity when using AI?](https://news.ycombinator.com/item?id=49901420) | Some engagement (12 comments); Updated within 24 days |
| skip | hacker_news | unknown | 3/5 | 4.58 | [Ask HN: How would you harden AI changes to a 1M-line legacy SaaS before review?](https://news.ycombinator.com/item?id=49045271) | Some engagement (16 comments) |
| skip | hacker_news | unknown | 1/5 | 4.40 | [Ask HN: Why are you (still) not running models locally? (Part N)](https://news.ycombinator.com/item?id=50712094) | Some engagement (6 comments); Updated within 0 days |
| skip | hacker_news | unknown | 0/5 | 4.40 | [Ask HN: Should we shut down current AI strategy? Vent Your Heart Out](https://news.ycombinator.com/item?id=50542654) | Some engagement (6 comments); Updated within 12 days |
| skip | hacker_news | unknown | 0/5 | 4.40 | [Ask HN: Looking for a CI/CD project for my local lab](https://news.ycombinator.com/item?id=48583441) | Some engagement (10 comments) |
| skip | hacker_news | unknown | 1/5 | 4.35 | [Free pilot: BitSong AI, a music generator studio built on an open-weight model](https://news.ycombinator.com/item?id=50713441) | Some engagement (5 comments); Updated within 0 days |
| skip | hacker_news | unknown | 1/5 | 4.35 | [What are you doing while your agents are working?](https://news.ycombinator.com/item?id=50680076) | Some engagement (5 comments); Updated within 1 days |
| skip | hacker_news | unknown | 1/5 | 4.33 | [Ask HN: I use coding agents daily, but how do real engineers use them?](https://news.ycombinator.com/item?id=48806479) | Some engagement (8 comments) |
| skip | hacker_news | unknown | 0/5 | 4.28 | [Tell HN: I'm working on original approaches to tag-based file organization](https://news.ycombinator.com/item?id=50467717) | Little public engagement; Updated within 10 days |
| skip | hacker_news | unknown | 0/5 | 4.17 | [Ask HN: How do you move on from an open-source project you've invested years in](https://news.ycombinator.com/item?id=50714247) | Little public engagement; Updated within 0 days |

## Decision policy

- `pursue` means eligible for human review, not automatic approval to build.
- Verify the issue is still open, understand its context, and check existing solutions before selecting a prototype.
- Evidence count is textual clue coverage only, not a probability or market-demand score.
- A pursue label only opens human review; willingness to pay and business viability remain unverified.
- Human review must validate affected users, frequency, cost, and existing alternatives.
- Do not infer market demand from comments alone.

## Assumptions and limitations

- Public GitHub issue activity is only a weak proxy for user pain.
- Current discovery covers GitHub issues only; it is not representative of all users or markets.
- Scoring is deterministic keyword/engagement heuristics, not an ML model.
- Issue text and metadata are untrusted external input.
