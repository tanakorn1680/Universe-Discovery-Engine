#!/usr/bin/env python3
"""Offline tests for preparing blank market evidence records."""
from prepare_market_record import prepare_record, slugify


def test_prefills_only_candidate_metadata():
    payload = {"review_queue": [{
        "title": "A Culture Bug / in CMS",
        "url": "https://example.com/issues/1",
        "review_status": "human_review_required",
        "build_approval": False,
        "market_validated": False,
    }]}
    record = prepare_record(payload, "https://example.com/issues/1")
    assert record["candidate"]["problem_statement"] == "A Culture Bug / in CMS"
    assert record["candidate"]["source_url"] == "https://example.com/issues/1"
    assert record["candidate"]["retrieved_at"] == ""
    assert record["schema"] == 2
    assert record["evidence"]["independent_user_reports"] == 0
    assert record["evidence"]["independent_report_sources"] == []
    assert record["evidence"]["alternatives_reviewed"] == []
    assert record["evidence"]["willingness_to_pay_evidence"] == ""
    assert record["review"]["decision"] == "pending"


def test_rejects_missing_duplicate_or_approved_candidates():
    base = {"title": "X", "url": "https://example.com/x",
            "review_status": "human_review_required", "build_approval": False,
            "market_validated": False}
    for queue, url in [([], base["url"]), ([base, base], base["url"])]:
        try:
            prepare_record({"review_queue": queue}, url)
        except ValueError:
            pass
        else:
            raise AssertionError("expected candidate selection to fail")
    approved = dict(base, build_approval=True)
    try:
        prepare_record({"review_queue": [approved]}, base["url"])
    except ValueError:
        pass
    else:
        raise AssertionError("approved candidate must be rejected")


def test_slugify_is_safe_and_nonempty():
    assert slugify("../../ Hello / World") == "hello-world"
    assert slugify("!!!") == "candidate"


if __name__ == "__main__":
    test_prefills_only_candidate_metadata()
    test_rejects_missing_duplicate_or_approved_candidates()
    test_slugify_is_safe_and_nonempty()
    print("ok: blank market records copy metadata only and reject unsafe selection")
