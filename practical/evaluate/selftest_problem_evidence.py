#!/usr/bin/env python3
"""Offline tests for transparent problem evidence extraction."""
from problem_evidence import extract_problem_evidence


def main() -> None:
    evidence = extract_problem_evidence({
        "title": "App crashes every time",
        "body": "Users often lose time, this blocks work and needs a manual workaround. Please add support."
    })
    assert evidence["evidence_categories"] >= 4
    assert evidence["needs_human_validation"] is True
    empty = extract_problem_evidence({"title": "Hello", "body": ""})
    assert empty["evidence_categories"] == 0
    assert empty["needs_human_validation"] is True
    thanks = extract_problem_evidence({"title": "App crashes every time", "body": "Thanks for looking into this; it still crashes."})
    assert thanks["has_negative_context"] is False
    resolved = extract_problem_evidence({"title": "App crashes every time", "body": "This is fixed and already implemented."})
    assert resolved["has_negative_context"] is True
    print("ok: problem evidence, conversational thanks, resolution detection, and empty-input behavior")


if __name__ == "__main__":
    main()
