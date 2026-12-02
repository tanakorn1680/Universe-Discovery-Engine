# Human review queue

Run `python practical/evaluate/human_review_queue.py` after a discovery cycle.
It reads `practical/knowledge/latest.json` and writes
`human_review_queue.json` and `human_review_queue.md`.

Only non-skipped candidates freshly verified as open and containing at least two
distinct textual problem-evidence categories enter the queue. The priority score
orders manual review; it is not a probability, demand score, or approval to build.
The report lists mandatory human checks and never authorizes prototype creation,
external contact, purchases, merges, or deployment.
