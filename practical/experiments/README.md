# Experiments Log

## 2026-12-02 — First Discover → Evaluate cycle

**Query**: `label:"help wanted" state:open`

**Raw results**: 20  
**After noise filter**: 16  
**Top candidates evaluated**: 10

### Observations

- High-comment issues are dominated by long-lived infrastructure projects (Homebrew, Go runtime, etc.).
- Many “help wanted” labels appear on issues that are extremely large in scope or require domain expertise that a small autonomous system cannot yet supply.
- Noise filter successfully removed most demo/test repositories, but some low-signal issues still pass.

### Current limitation

The scoring heuristics are still too generous with pure comment volume. Next iteration should penalize issues that are years old with no recent activity and boost issues that look like missing tooling / automation / data pipelines.

### Decision

No prototype will be started from this batch yet. The Evaluate step correctly flagged several as “pursue”, but deeper human review is required before any Build step (per VISION principle of human oversight).
