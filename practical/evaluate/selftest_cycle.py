#!/usr/bin/env python3
"""Offline tests for the Practical Layer cycle persistence primitives."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("practical_run_cycle", ROOT / "practical" / "run_cycle.py")
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
import sys
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


def test_hash_chain() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        original = MODULE.EVENTS
        try:
            MODULE.EVENTS = Path(tmp) / "events.jsonl"
            first = MODULE.append_event({"event_type": "test", "n": 1})
            second = MODULE.append_event({"event_type": "test", "n": 2})
            rows = [json.loads(line) for line in MODULE.EVENTS.read_text().splitlines()]
            assert rows[0]["event_hash"] == first
            assert rows[1]["event_hash"] == second
            assert rows[1]["previous_hash"] == first
            for row in rows:
                claimed = row.pop("event_hash")
                actual = hashlib.sha256(MODULE.canonical(row)).hexdigest()
                assert claimed == actual
        finally:
            MODULE.EVENTS = original


def test_evidence_policy_fails_closed() -> None:
    weak = MODULE.apply_evidence_policy({"recommendation": "watch", "reasons": []}, {"evidence_categories": 1, "has_negative_context": False})
    assert weak["recommendation"] == "skip"
    resolved = MODULE.apply_evidence_policy({"recommendation": "pursue", "reasons": []}, {"evidence_categories": 4, "has_negative_context": True})
    assert resolved["recommendation"] == "skip"
    partial = MODULE.apply_evidence_policy({"recommendation": "pursue", "reasons": []}, {"evidence_categories": 2, "has_negative_context": False})
    assert partial["recommendation"] == "watch"


def test_chain_detects_tampering() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        original = MODULE.EVENTS
        try:
            MODULE.EVENTS = Path(tmp) / "events.jsonl"
            MODULE.append_event({"event_type": "test", "n": 1})
            MODULE.EVENTS.write_text(MODULE.EVENTS.read_text().replace('"n": 1', '"n": 9'))
            try:
                MODULE.append_event({"event_type": "test", "n": 2})
            except RuntimeError:
                return
            raise AssertionError("tampered event log was accepted")
        finally:
            MODULE.EVENTS = original


if __name__ == "__main__":
    test_hash_chain()
    test_chain_detects_tampering()
    test_evidence_policy_fails_closed()
    print("ok: event hash-chain, tamper detection, and evidence policy")
