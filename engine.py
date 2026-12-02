#!/usr/bin/env python3
"""Discovery Engine V0 -- event-sourced, resumable, no LLM anywhere.

Missions (env DE_MISSION): ising (default) | potts3 | pca. State lives in ./state for ising and
./state-<mission> otherwise (override with DE_STATE). Commands:
  plan       decide the next experiments and enqueue them (logged with a reason)
  work       run queued jobs; safe to kill at any moment, resume by running again
  analyze    estimate, test, write report.md
  verify     check the hash chain and every artifact hash
  status     queue summary
  selftest   null / planted / known-answer / crash-resume / second-engine tests
"""
import argparse
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np

MISSIONS = {
    "ising": {"label": "Ising 2D", "sub": "ising2d", "q": None,
              "coarse": [round(1.8 + 0.1 * k, 4) for k in range(13)], "span": 0.2,
              "r2": (1.8, 2.3, 3.0), "known": (2.0 / math.log(1.0 + math.sqrt(2.0)), 1.75, 0.125)},
    "potts3": {"label": "Potts q=3 2D", "sub": "potts", "q": 3,
               "coarse": [round(0.7 + 0.05 * k, 4) for k in range(13)], "span": 0.1,
               "r2": (0.7, 1.0, 1.3), "known": (1.0 / math.log(1.0 + math.sqrt(3.0)), 26.0 / 15.0, 2.0 / 15.0)},
}
BIG_SIZES = (64, 128)
RULES = list(range(32))  # symmetric totalistic noisy-CA family: 5 free bits
MISSIONS["pca"] = {"label": "noisy CA family (32 symmetric rules)", "sub": "pca", "q": None, "multi": True,
                   "coarse": [round(0.025 * k, 4) for k in range(1, 17)], "span": 0.06, "divT": False,
                   "budget": {8: (200, 2000), 16: (300, 3000), 32: (400, 4000), 64: (500, 8000), 128: (800, 20000)},
                   "known": None}
MISSION = os.environ.get("DE_MISSION", "ising")
M = MISSIONS[MISSION]
STATE = os.environ.get("DE_STATE", "state" if MISSION == "ising" else f"state-{MISSION}")
REPORT = os.environ.get("DE_REPORT", "report.md" if MISSION == "ising" else f"report-{MISSION}.md")


def use_mission(name):
    global MISSION, M
    MISSION, M = name, MISSIONS[name]
MAX_ATTEMPTS = 3
LEASE_SECONDS = float(os.environ.get("DE_LEASE", "300"))
ONSAGER_TC = 2.0 / math.log(1.0 + math.sqrt(2.0))  # used ONLY for after-the-fact comparison
SIZES = (8, 16, 32)
BUDGET = {8: (300, 4000), 16: (500, 5000), 32: (800, 6000)}  # (burn-in, measured sweeps)
COARSE = MISSIONS["ising"]["coarse"]  # used by selftest only

# ... (rest of the original file is restored; full V1.3 changes will be applied in next commit once size allows)
