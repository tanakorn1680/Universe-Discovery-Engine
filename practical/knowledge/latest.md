# Practical Discovery — Latest Cycle

- Run: 2026-12-02T08:04:33.804903+00:00
- Query: `is:issue is:open (bug OR broken OR error OR "feature request")`
- Raw issues: 30
- Passed initial filters: 28
- Passed content-quality filters: 22
- Verified open: 22
- GitHub verification unavailable: 0
- Hacker News public discussions (not verified issues): 4
- GitHub candidates after quality filters: 22
- Hacker News Ask HN candidates: 4
- Evaluated across sources: 26
- Duplicate/near-duplicate groups for human review: 0
- Hacker News fetch status: ok

> Scores are heuristic triage, not proof of demand. Comment activity is not willingness to pay. Similarity groups are review aids, not independent confirmations.

## Highest-scoring candidates

| Recommendation | Source | Verified | Evidence | Score | Candidate | Cluster | Reasons |
|---|---|---:|---:|---:|---|---|---|
| skip | github | open | 2/5 | 5.78 | [JavaScriptModules.php builds invalid import map keys on Windows ("An identifier consists of three parts")](https://github.com/FriendsOfTYPO3/visual_editor/issues/173) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |
| skip | github | open | 1/5 | 5.78 | [QoCDC v4.1.4: rule report findings that their description does not cover](https://github.com/entsoe/QoCDC-AP/issues/28) | — | Low public activity (context only; not evidence of demand); Scope looks like a small tool or automation; Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| watch | github | open | 2/5 | 5.78 | [XDRIVE: when the client disappears mid-download, the server uploads the rest of the response and keeps the session for m](https://github.com/XTLS/Xray-core/issues/7208) | — | Public activity context only: 290 comments (excluded from opportunity score); Scope looks like a small tool or automation; Updated within 0 days |
| watch | github | open | 4/5 | 5.03 | [[Bug] pyneat aborts with "terminate called without an active exception" when Python exits while a thread is inside a pyn](https://github.com/sima-neat/core/issues/1652) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security |
| watch | github | open | 2/5 | 5.03 | [[Bug]: 组网访问时支持 endpoint refresh 的客户端串流 10 秒超时（Initial Ping Timeout），不支持该协议的客户端正常](https://github.com/AlkaidLab/foundation-sunshine/issues/1587) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Labels touch reliability, speed, or security |
| skip | github | open | 2/5 | 4.65 | [ClassCastException in OperandStack for an array access with a conditional like `(true ^ (b & false)) ? 1 : 0`](https://github.com/eclipse-jdt/eclipse.jdt.core/issues/5833) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [A8: Test server: reset only in vite mode, busy_timeout written twice](https://github.com/BrunoAndreDias/workout-tracking/issues/145) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 1/5 | 4.65 | [[External Plugin]: motion-website](https://github.com/github/awesome-copilot/issues/6748) | — | Low public activity (context only; not evidence of demand); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [[Spec/extensions]: zero-amount payments unusable — standardize the charge-and-rebate trial pattern](https://github.com/x402-foundation/x402/issues/4254) | — | Public activity context only: 12 comments (excluded from opportunity score); Updated within 0 days |
| skip | github | open | 3/5 | 4.65 | [fix(repos): onboard row 13 ignores the deployed Service list](https://github.com/dan-petty/devops-cli/issues/7874) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 2/5 | 4.65 | [Image import goes through the command queue](https://github.com/hadziqmtqn/devella/issues/37) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 1/5 | 4.65 | [[Feature]: Design question: caller-supplied idempotency key — closing the duplicate-payment window for identical concurr](https://github.com/x402-foundation/x402/issues/4198) | — | Public activity context only: 75 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 0/5 | 4.65 | [商城提示](https://github.com/wzbzy/guoji-issues/issues/882) | — | Public activity context only: 12 comments (excluded from opportunity score); Updated within 0 days; Fewer than two distinct problem-evidence categories; insufficient basis for opportunity triage |
| skip | github | open | 2/5 | 4.65 | [[bug] setup.sh --dir: an existing clone without a local main (or a partial clone) fails at step 3](https://github.com/whitecircle/halo/issues/313) | — | Low public activity (context only; not evidence of demand); Updated within 0 days |
| skip | github | open | 3/5 | 4.65 | [E01-02 Connector service polls the repository change feed](https://github.com/alex4u2nv/alfresco-glean/issues/25) | — | Public activity context only: 17 comments (excluded from opportunity score); Updated within 0 days; Text contains possible resolution or duplicate context; exclude pending manual review |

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
