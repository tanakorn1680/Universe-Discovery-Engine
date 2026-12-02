# Market evidence report

Run `python practical/evaluate/market_validation_report.py` from the repository root.
The tool reads only JSON files in `practical/knowledge/market_records/` and writes
`market_validation_latest.json` and `market_validation_latest.md` in
`practical/knowledge/`.

Malformed files are retained in the report as invalid records. Empty directories
produce an explicit zero-record report. The tool never creates evidence records,
fills missing values, or authorizes external actions. Every status requires human
review; no status permits a revenue claim.
