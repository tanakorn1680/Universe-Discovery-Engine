# Practical Discovery — Latest Cycle

- Run: 2026-12-02T07:55:12.910850+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 30
- Passed content-quality filters: 17
- Verified open: 17
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 17
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 21
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| watch | github | open | 4/5 | 6.15 | [🛡️ People keep standing tool permissions (Allow always / once / Block) and review them in Settings](https://github.com/elewa-git/opencrane-new/issues/1164) | — | Public activity context only: 16 comments (excluded from opportunity score); Scope looks like a small tool or automation; Updated within 0 days; Labels touch reliability, speed, or security |
| skip | github | open | 1/5 | 5.78 | [Read config with the toml crate instead of a hand-written line parser (5 TOML-shape bugs in 3 days)](https://github.com/yologdev/yoyo-evolve/issues/1184) | — | Public activity context only: 25 comments (excluded from opportunity score); Scope looks like a small tool or automation; Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| watch | github | open | 2/5 | 5.25 | [Assertion failed '!"Missing flags on tree"' during 'Morph - Global'](https://github.com/dotnet/runtime/issues/138488) | — | Low public activity (context only; not evidence of demand); Title describes a missing capability; Updated within 0 days |
| watch | github | open | 2/5 | 5.03 | [Fix a deleted QAction when switching to MaxEnt offscreen](https://github.com/BenHuddart/asymmetry/issues/935) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security |
| skip | github | open | 1/5 | 5.03 | [bug: restore local Server installation and service management in the redesigned Desktop](https://github.com/oceanbase/powercontext/issues/2817) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 3/5 | 4.65 | [Lab offload refuses Homeboy's own runner.env session-send settings as undeclared controller secret env](https://github.com/Extra-Chill/homeboy/issues/19865) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [1.x CI: drop coverage, split the unit tests, and stop requiring up-to-date branches on dev-1.*](https://github.com/linksys/PrivacyGUI/issues/2034) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [research(rust): freeze the Python code-facts extraction boundary before porting](https://github.com/oceanbase/powercontext/issues/2742) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 0/5 | 4.65 | [运行：实现 Desktop 只读多 Agent 本地原生会话浏览器](https://github.com/ora-space/circus/issues/1725) | — | Public activity context only: 18 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [feat(rust): port the approved Python code-facts unit behind the supervised worker](https://github.com/oceanbase/powercontext/issues/2743) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 4/5 | 4.65 | [bug: a deterministic reconciliation identity-rule failure is retried indefinitely and blocks later Sources](https://github.com/oceanbase/powercontext/issues/2746) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [Audit B1045: MATLAB mode set and search functions: unique/ismember/intersect/union/setdiff with 'rows' and 'stable', sor](https://github.com/sagemathinc/sagebrush/issues/2886) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 0/5 | 4.65 | [[Feature]: Pi chats: "Fork from this response" on any finished response](https://github.com/stablyai/orca/issues/54789) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 3/5 | 4.65 | [codygunton: current work and intentions](https://github.com/eth-act/clifv/issues/44) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [`kirocrew cron list` shows ✅ for a job that is failing](https://github.com/kirodotdev/KiroCrew/issues/45877) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |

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
