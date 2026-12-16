"""Synthetic CEA conformance cases. No incident or personal data."""
import importlib.util
from pathlib import Path
import contextlib
import copy
import io
import json
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    "cea", Path(__file__).with_name("contextual_exposure_gate.py")
)
cea = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cea)


def candidate():
    return {
        "candidate_revision": "synthetic-revision",
        "purpose": "Teaching example",
        "audience": "Public",
        "destination": "Synthetic site",
        "evidence_refs": ["synthetic-review"],
        "scores": dict.fromkeys(cea.DIMENSIONS, 0),
        "checks": dict.fromkeys(cea.CHECKS, True),
        "review": dict.fromkeys(cea.REVIEWS, True),
    }


class CEAConformance(unittest.TestCase):
    def test_low_eligible(self):
        self.assertEqual(cea.evaluate(candidate())[0], "ELIGIBLE FOR RELEASE GATE")

    def test_all_hard_stops_override_zero(self):
        for k in cea.CHECKS:
            with self.subTest(k=k):
                r = candidate()
                r["checks"][k] = False
                self.assertEqual(cea.evaluate(r)[0], "HOLD")

    def test_unknown_not_zero(self):
        r = candidate()
        r["scores"]["identity"] = None
        self.assertEqual(cea.evaluate(r)[0], "HOLD")

    def test_bool_not_score(self):
        r = candidate()
        r["scores"]["identity"] = True
        self.assertEqual(cea.evaluate(r)[0], "HOLD")

    def test_invalid_scores(self):
        for v in (-1, 3, 1.0, "1"):
            r = candidate()
            r["scores"]["control"] = v
            self.assertEqual(cea.evaluate(r)[0], "HOLD")

    def test_missing_context(self):
        r = candidate()
        r["candidate_revision"] = ""
        self.assertEqual(cea.evaluate(r)[0], "HOLD")

    def test_missing_evidence(self):
        r = candidate()
        r["evidence_refs"] = []
        self.assertEqual(cea.evaluate(r)[0], "HOLD")

    def test_unknown_schema_holds(self):
        r = candidate()
        r["extra"] = True
        self.assertEqual(cea.evaluate(r)[0], "HOLD")

    def test_checks_must_be_boolean(self):
        r = candidate()
        r["checks"]["source_permissions_verified"] = "true"
        self.assertEqual(cea.evaluate(r)[0], "HOLD")

    def test_missing_check_holds(self):
        r = candidate()
        del r["checks"]["required_checks_passed"]
        self.assertEqual(cea.evaluate(r)[0], "HOLD")

    def test_low_needs_semantic_review(self):
        r = candidate()
        r["review"]["semantic_review_completed"] = False
        self.assertEqual(cea.evaluate(r)[0], "REVIEW REQUIRED")

    def test_medium_needs_every_review(self):
        r = candidate()
        r["scores"].update(identity=1, correlation=2, persistence=1)
        for k in cea.REVIEWS:
            q = copy.deepcopy(r)
            q["review"][k] = False
            self.assertEqual(cea.evaluate(q)[0], "REVIEW REQUIRED")
        self.assertEqual(cea.evaluate(r)[0], "ELIGIBLE FOR RELEASE GATE")

    def test_high_holds_even_with_all_approvals(self):
        r = candidate()
        r["scores"].update(identity=2, correlation=2, persistence=2, intent=1)
        self.assertEqual(cea.evaluate(r), ("HOLD", 7, "high_residual_exposure"))

    def test_boundaries(self):
        for scores, total in [((1,1,1,0,0),3), ((2,2,2,0,0),6), ((2,2,2,2,2),10)]:
            r = candidate()
            r["scores"] = dict(zip(cea.DIMENSIONS, scores))
            self.assertEqual(cea.evaluate(r)[1], total)

    def test_cli_no_record_values(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "record.json"
            r = candidate()
            r["purpose"] = "SYNTHETIC_DO_NOT_ECHO"
            p.write_text(json.dumps(r))
            stream = io.StringIO()
            with contextlib.redirect_stdout(stream):
                self.assertEqual(cea.main([str(p)]), 0)
            self.assertNotIn(r["purpose"], stream.getvalue())
            self.assertNotIn(str(p), stream.getvalue())

    def test_bad_file_fails_closed(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cea.main([]), 1)


if __name__ == "__main__":
    unittest.main()
