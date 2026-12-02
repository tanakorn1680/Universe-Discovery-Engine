# Opportunity validation protocol

This checklist prevents public issue activity from being mistaken for a market.

## Evidence stages

1. **Problem exists** — reproduce the failure or observe the missing workflow from the source issue.
2. **Affected users** — identify who experiences it and obtain independent reports beyond one repository thread.
3. **Frequency and cost** — estimate occurrences and time, money, or risk lost. Record the measurement method.
4. **Existing alternatives** — search for built-in features, competing tools, workarounds, and open-source substitutes.
5. **Buyer and budget** — identify who can approve spending. Ask for concrete willingness-to-pay evidence; likes, comments, and feature requests do not count.
6. **Smallest test** — define a prototype that tests one risky assumption, with a measurable pass/fail threshold.
7. **Impact** — compare baseline and post-test time, cost, reliability, or revenue. Keep raw observations.

## Candidate record

For each shortlisted opportunity, record:

- Source URL and retrieval timestamp
- Exact problem statement and reproduction steps
- Affected user segment and independent confirmations
- Frequency, severity, and measured cost
- Existing alternatives and why they are insufficient
- Buyer, budget owner, and willingness-to-pay evidence
- Prototype scope, cost, and success threshold
- Test results, limitations, and next decision

## Decision rules

- `watch`: interesting signal; more evidence needed.
- `pursue`: eligible for human review only, never automatic build approval.
- Do not estimate revenue until buyer, price, and conversion assumptions are explicitly recorded.
- Do not build from a single GitHub issue alone.
- A textual evidence count is not a confidence probability. A heuristic score is not proof of demand.
- No automatic deployment, merge, purchase, or external contact.
