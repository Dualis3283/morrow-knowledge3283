#!/usr/bin/env python3
"""Evaluate a private CEA decision record. Never print supplied values or paths."""
import json
import sys
from pathlib import Path

DIMENSIONS = ("identity", "correlation", "persistence", "intent", "control")
CHECKS = (
    "classification_verified", "private_material_cleared",
    "third_party_authorized", "protected_material_cleared",
    "source_permissions_verified", "material_unknowns_resolved",
    "required_checks_passed",
)
REVIEWS = (
    "semantic_review_completed", "independent_review_completed",
    "owner_approval", "mitigation_recorded",
)
CONTEXT = ("candidate_revision", "purpose", "audience", "destination")


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def exact_object(value, keys):
    return isinstance(value, dict) and set(value) == set(keys)


def evaluate(record):
    """Return a fixed-label outcome and score; never include private inputs."""
    fields = (*CONTEXT, "evidence_refs", "scores", "checks", "review")
    if not exact_object(record, fields):
        return "HOLD", None, "invalid_record"
    if not all(nonblank(record[k]) for k in CONTEXT):
        return "HOLD", None, "missing_context"
    refs = record["evidence_refs"]
    if not isinstance(refs, list) or not refs or not all(map(nonblank, refs)):
        return "HOLD", None, "missing_evidence"
    scores, checks, review = (record[k] for k in ("scores", "checks", "review"))
    if not exact_object(scores, DIMENSIONS):
        return "HOLD", None, "invalid_dimensions"
    if any(type(v) is not int or v not in (0, 1, 2) for v in scores.values()):
        return "HOLD", None, "unknown_or_invalid_score"
    total = sum(scores.values())
    if not exact_object(checks, CHECKS) or not all(type(v) is bool for v in checks.values()):
        return "HOLD", total, "invalid_checks"
    if not all(checks.values()):
        return "HOLD", total, "unresolved_hard_stop"
    if not exact_object(review, REVIEWS) or not all(type(v) is bool for v in review.values()):
        return "HOLD", total, "invalid_review"
    if total >= 7:
        return "HOLD", total, "high_residual_exposure"
    if not review["semantic_review_completed"]:
        return "REVIEW REQUIRED", total, "semantic_review_required"
    if total >= 4 and not all(review.values()):
        return "REVIEW REQUIRED", total, "independent_review_and_approval_required"
    return "ELIGIBLE FOR RELEASE GATE", total, "declared_review_conditions_met"


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        if len(argv) != 1:
            raise ValueError()
        record = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
        outcome, score, reason = evaluate(record)
    except (OSError, UnicodeError, ValueError, RecursionError):
        outcome, score, reason = "HOLD", None, "unreadable_record"
    print(json.dumps({"outcome": outcome, "score": score, "reason": reason}))
    return 0 if outcome == "ELIGIBLE FOR RELEASE GATE" else 1


if __name__ == "__main__":
    raise SystemExit(main())
