# Practical Discovery — Latest Cycle

- Run: 2026-12-02T05:21:40.195097+00:00
- Query: `is:issue is:open label:"help wanted"`
- Raw issues: 30
- Passed noise filters: 30
- Evaluated: 25

> Scores are heuristic triage, not proof of demand or validation. No project is built or external action taken automatically.

## Highest-scoring candidates

| Recommendation | Score | Feasibility | Candidate | Reasons |
|---|---:|---:|---|---|
| watch | 5.38 | 5.5 | [[Bug] --check-licenses labels a nested npm dependency as direct when the root declares another version](https://github.com/OWASP/cve-lite-cli/issues/1878) | Some engagement (13 comments); Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| watch | 5.28 | 5.5 | [Receiving APRS](https://github.com/jgromes/RadioLib/issues/569) | Engagement 22 comments (log-scaled, not linear); Maintainers asked for help; Updated within 0 days |
| watch | 5.15 | 5.5 | [🐝 Hive Advisory Report](https://github.com/hivecommons/hive/issues/2364) | Some engagement (16 comments); Maintainers asked for help; Updated within 0 days |
| skip | 4.88 | 5.5 | [1735094535](https://github.com/AutomationSyncUser/Unit_Automation_Issues/issues/22691) | Little public engagement; Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| skip | 4.80 | 5.5 | [[Feature] Translations (start with Latin American Spanish)](https://github.com/brealorg/subshell/issues/299) | Some engagement (6 comments); Maintainers asked for help; Updated within 0 days |
| skip | 4.78 | 5.5 | [1464489799](https://github.com/AutomationSyncUser/Unit_Automation_Issues/issues/22690) | Little public engagement; Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| skip | 4.58 | 5.5 | [logs: the builder sandbox cannot run make gate — read-only /tmp, denied module CDN and denied AF_UNIX recur on every lan](https://github.com/akleizor/ccmorph/issues/1176) | Little public engagement; Maintainers asked for help; Updated within 0 days |
| skip | 4.33 | 5.5 | [2057389853](https://github.com/AutomationSyncUser/Unit_Automation_Issues/issues/22697) | Little public engagement; Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| skip | 4.33 | 5.5 | [1673880809](https://github.com/AutomationSyncUser/Unit_Automation_Issues/issues/22696) | Little public engagement; Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| skip | 4.33 | 5.5 | [1621131030](https://github.com/AutomationSyncUser/Unit_Automation_Issues/issues/22693) | Little public engagement; Maintainers asked for help; Updated within 0 days; Labels touch reliability, speed, or security |
| skip | 4.30 | 5.5 | [LaTeX: Сети и ускорение](https://github.com/romanychev-l/supercomputing-course/issues/3) | Little public engagement; Maintainers asked for help; Updated within 0 days |
| skip | 4.30 | 5.5 | [918315833](https://github.com/AutomationSyncUser/Unit_Automation_Issues/issues/22689) | Little public engagement; Maintainers asked for help; Updated within 0 days |
| skip | 4.03 | 5.5 | [Daily issue 20261202-1042 #60](https://github.com/SCALE-TEST-R-CLOUD/Repository-1/issues/5197) | Little public engagement; Maintainers asked for help; Updated within 0 days |
| skip | 4.03 | 5.5 | [Daily issue 20261202-1042 #56](https://github.com/SCALE-TEST-R-CLOUD/Repository-1/issues/5193) | Little public engagement; Maintainers asked for help; Updated within 0 days |
| skip | 4.03 | 5.5 | [Daily issue 20261202-1042 #51](https://github.com/SCALE-TEST-R-CLOUD/Repository-1/issues/5188) | Little public engagement; Maintainers asked for help; Updated within 0 days |

## Decision policy

- `pursue` means eligible for human review, not automatic approval to build.
- Verify the issue is still open, understand its context, and check existing solutions before selecting a prototype.
- Do not infer market demand from comments alone.

## Assumptions and limitations

- Public GitHub issue activity is only a weak proxy for user pain.
- Current discovery covers GitHub issues only; it is not representative of all users or markets.
- Scoring is deterministic keyword/engagement heuristics, not an ML model.
- Issue text and metadata are untrusted external input.
