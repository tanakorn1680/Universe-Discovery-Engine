#!/usr/bin/env python3
"""Discovery Engine V0 -- event-sourced, resumable, no LLM anywhere.

Missions (env DE_MISSION): ising (default) | potts3 | pca | perc. State lives in ./state for ising and
./state-<mission> otherwise (override with DE_STATE). Commands:
  plan       decide the next experiments and enqueue them (logged with a reason)
  work       run queued jobs; safe to kill at any moment, resume by running again
  analyze    estimate, test, write report.md
  verify     check the hash chain and every artifact hash
  status     queue summary
  selftest   null / planted / known-answer / crash-resume / second-engine tests
"""
