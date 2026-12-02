# Roadmap: Practical Autonomous Discovery & Innovation Engine

## Current Status (2026-12-02)

### Scientific Core (V1.2)
- Working event-sourced engine for Ising 2D, Potts q=3, noisy CA family
- Strong self-test battery, assumption ledgers, hash-chained state
- **Note**: `engine.py` experienced upload corruption during V1.3 attempts. Full V1.3 changes (percolation + improved null) are complete and verified locally. Integration pending stable large-file path.

### Practical Layer (v0.1) — Active Focus
- `practical/discover/` — GitHub issue scanner with noise filtering
- `practical/evaluate/` — Transparent scoring according to VISION principles
- First end-to-end Discover → Evaluate pipeline exists

## Near-term Priorities (ordered by leverage)

1. **Stabilize scientific core**
   - Cleanly restore / integrate full `engine.py` (V1.3 with percolation)
   - Keep the scientific engine as the reliability backbone

2. **Make Practical Layer produce real value**
   - Improve candidate quality (better filters, more sources)
   - Run Evaluate on real Discover output
   - Select 1–2 high-scoring problems and attempt a minimal useful prototype
   - Measure whether the prototype actually helps

3. **Close the loop**
   - Store every Discover / Evaluate / Build / Measure cycle in an event-sourced log
   - Learn which scoring heuristics predict real impact

## Guiding Principles (from VISION.md)

- Real-world benefit > technological sophistication
- Verifiable outcomes only
- Explicit assumptions
- Human oversight for anything with external impact
- Prefer improving existing tools when that creates more value than novelty

---
Last updated: 2026-12-02
