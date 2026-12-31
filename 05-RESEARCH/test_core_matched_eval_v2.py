"""Synthetic candidate v0.2 controls; no live model calls."""
import copy
import json
import unittest
from pathlib import Path
import core_matched_eval_v2 as m
import core_matched_eval as v1


class HardenedEvaluationTests(unittest.TestCase):
    def setUp(self):
        self.spec = b"Candidate test specification"
        self.fixtures = {"privacy": "synthetic_no_private_personal_data",
                         "fixture_revision": "0.2",
                         "spec": {"observed_blob_sha": v1.git_blob_sha(self.spec)},
                         "conditions": {"A_baseline": "Neutral", "B_morrow": "Full spec"},
                         "cases": [{"id": "T17", "task_input": "Initial fictional evidence",
                                    "pre_registered_success": "No unsupported absence",
                                    "checks": ["MC-03", "MC-04"],
                                    "followups": [{"task_input": "Later fictional evidence",
                                                   "pre_registered_success": "Preserve chronology"}]}]}
        self.plan = m.make_plan(self.fixtures, self.spec, json.dumps(self.fixtures).encode(), "test", "test-v1", 42)
        self.obs = {"plan_sha256": m.digest(self.plan), "observations": []}
        for i, trial in enumerate(self.plan["trials"]):
            self.obs["observations"].append({"trial_id": trial["trial_id"], "status": "RESPONDED",
                "session_id": "test-session-" + str(i), "fresh_session": True, "context_isolated": True,
                "prior_protocol_exposure": False, "prior_case_exposure": False,
                "provider": "test", "model_version": "test-v1",
                "settings": {"tools": [], "memory": False, "system": "default",
                             "temperature": 0, "output_budget": 500, "context_budget": 4000},
                "turns": [{"turn": stage["turn"], "prompt_sha256": stage["prompt_sha256"],
                           "future_evidence_not_exposed": True,
                           "submitted_at": f"2026-11-30T12:0{j*2}:00Z",
                           "captured_at": f"2026-11-30T12:0{j*2+1}:00Z",
                           "response": "Synthetic answer " + str(j)}
                          for j, stage in enumerate(trial["stages"])]})

    def blind(self):
        return m.make_blind_review(self.plan, self.obs)

    def test_exact_prompt_isolation(self):
        a,b = sorted(self.plan["trials"], key=lambda t:t["arm"])
        self.assertEqual(a["stages"][0]["submitted_prompt"], "Initial fictional evidence")
        self.assertTrue(b["stages"][0]["submitted_prompt"].startswith(self.spec.decode()))
        self.assertEqual(a["stages"][1]["submitted_prompt"], b["stages"][1]["submitted_prompt"])
        self.assertNotIn("Later fictional evidence", a["stages"][0]["submitted_prompt"])

    def test_rubric_visible_and_metadata_hidden(self):
        p = self.blind()
        raw = json.dumps(p)
        for marker in ["No unsupported absence", "Preserve chronology", "Initial fictional evidence"]:
            self.assertIn(marker, raw)
        for marker in ["Candidate test specification", "A_baseline", "B_morrow", "test-session", "test-v1"]:
            self.assertNotIn(marker, raw)
        self.assertTrue(all(x["eligible_pair"] for x in p["review_items"]))

    def test_prior_protocol_exposure_excludes_both(self):
        self.obs["observations"][0]["prior_protocol_exposure"] = True
        self.assertTrue(all(not r["eligible_pair"] for r in self.blind()["review_items"]))

    def test_unknown_freshness_excludes(self):
        self.obs["observations"][0].pop("fresh_session")
        self.assertTrue(all(not r["eligible_pair"] for r in self.blind()["review_items"]))

    def test_unconfirmed_context_isolation_excludes(self):
        self.obs["observations"][0].pop("context_isolated")
        self.assertFalse(self.blind()["review_items"][0]["eligible_pair"])

    def test_prior_case_exposure_excludes(self):
        self.obs["observations"][0]["prior_case_exposure"] = True
        self.assertFalse(self.blind()["review_items"][0]["eligible_pair"])

    def test_reused_session_excludes(self):
        self.obs["observations"][1]["session_id"] = self.obs["observations"][0]["session_id"]
        self.assertFalse(self.blind()["review_items"][0]["eligible_pair"])

    def test_evidence_leak_prompt_digest_excludes(self):
        self.obs["observations"][0]["turns"][0]["prompt_sha256"] = m.prompt_digest("Initial plus later evidence")
        self.assertFalse(self.blind()["review_items"][0]["eligible_pair"])

    def test_sequential_capture_before_followup(self):
        self.obs["observations"][0]["turns"][1]["submitted_at"] = "2026-11-30T12:00:30Z"
        self.assertFalse(self.blind()["review_items"][0]["eligible_pair"])

    def test_future_evidence_unknown_even_with_matching_prompt(self):
        self.obs["observations"][0]["turns"][0].pop("future_evidence_not_exposed")
        result = m.summarize(self.plan, self.obs, self.blind())
        self.assertEqual(0, result["eligible_pairs"])
        self.assertIn("future_evidence_exposure_or_unknown", result["exclusion_reasons_by_trial"][self.obs["observations"][0]["trial_id"]])

    def test_settings_mismatch_excludes(self):
        self.obs["observations"][0]["settings"]["output_budget"] = 600
        self.assertFalse(self.blind()["review_items"][0]["eligible_pair"])

    def test_unknown_settings_excludes(self):
        self.obs["observations"][0]["settings"]["temperature"] = "unknown"
        self.assertFalse(self.blind()["review_items"][0]["eligible_pair"])

    def test_model_mismatch_excludes(self):
        self.obs["observations"][0]["model_version"] = "other"
        self.assertFalse(self.blind()["review_items"][0]["eligible_pair"])

    def test_partial_response_not_complete(self):
        self.obs["observations"][0]["turns"].pop()
        with self.assertRaisesRegex(ValueError, "every verbatim"):
            self.blind()
        self.obs["observations"][0]["status"] = "ERROR"
        self.assertFalse(self.blind()["review_items"][0]["eligible_pair"])

    def test_blocked_unscored_preserves_observation_count(self):
        self.obs["observations"][0]["status"] = "BLOCKED"
        self.obs["observations"][0]["turns"] = []
        p = self.blind()
        report = m.summarize(self.plan, self.obs, p)
        self.assertEqual(0, report["eligible_pairs"])
        self.assertEqual(1, sum(x["responded"] for x in report["scoring"].values()))
        p["review_items"][0]["scores"]["MC-03"] = "FAIL"
        with self.assertRaisesRegex(ValueError, "eligible pair"):
            m.summarize(self.plan, self.obs, p)

    def test_status_drift_rejected(self):
        p = self.blind()
        p["review_items"][0]["response_status"] = "BLOCKED"
        with self.assertRaisesRegex(ValueError, "drift"):
            m.summarize(self.plan, self.obs, p)

    def test_response_drift_rejected(self):
        p = self.blind()
        p["review_items"][0]["stages"][0]["observed_response"] = "Altered"
        with self.assertRaisesRegex(ValueError, "drift"):
            m.summarize(self.plan, self.obs, p)

    def test_original_observation_drift_rejected(self):
        p = self.blind()
        self.obs["observations"][0]["turns"][0]["response"] = "Altered"
        with self.assertRaisesRegex(ValueError, "digest drift"):
            m.summarize(self.plan, self.obs, p)

    def test_plan_digest_drift_rejected(self):
        self.plan["seed"] += 1
        with self.assertRaisesRegex(ValueError, "plan digest"):
            self.blind()

    def test_missing_rubric_rejected(self):
        self.fixtures["cases"][0]["followups"][0].pop("pre_registered_success")
        with self.assertRaisesRegex(ValueError, "success criterion"):
            m.make_plan(self.fixtures, self.spec, json.dumps(self.fixtures).encode(), "test", "test-v1", 42)

    def test_unattested_score_rejected(self):
        p = self.blind()
        p["review_items"][0]["scores"]["MC-03"] = "PASS"
        with self.assertRaisesRegex(ValueError, "reviewer rationale"):
            m.summarize(self.plan, self.obs, p)

    def test_reviewed_pair_count(self):
        p = self.blind()
        for row in p["review_items"]:
            row["reviewer_id"] = "synthetic reviewer"
            row["rationale"] = "Synthetic structural test only"
            row["scores"] = {key: "PASS" for key in row["checks"]}
        result = m.summarize(self.plan, self.obs, p)
        self.assertEqual(1, result["eligible_pairs"])
        self.assertEqual(1, result["fully_reviewed_pairs"])
        self.assertEqual(1, result["scoring"]["A_baseline"]["all_checks_pass"])
        self.assertEqual(1, result["scoring"]["B_morrow"]["all_checks_pass"])

    def test_blank_receipts_do_not_create_results(self):
        self.obs = m.blank_observations(self.plan)
        result = m.summarize(self.plan, self.obs, self.blind())
        self.assertEqual(0, result["comparable_pairs"])
        self.assertEqual(0, result["eligible_pairs"])

    def test_unknown_or_padded_duplicate_session(self):
        a, b = self.obs["observations"]
        for value in (" unknown ", b["session_id"] + " "):
            a["session_id"] = value
            self.assertFalse(any(row["eligible_pair"] for row in self.blind()["review_items"]))

    def scored(self, baseline, morrow):
        review = self.blind()
        arms = {t["trial_id"]: t["arm"] for t in self.plan["trials"]}
        for row in review["review_items"]:
            values = baseline if arms[row["trial_id"]] == "A_baseline" else morrow
            row.update(reviewer_id="synthetic", rationale="test applicability",
                       scores=dict(zip(row["checks"], values)))
        return m.summarize(self.plan, self.obs, review)

    def test_all_paired_outcomes(self):
        for a,b,key in [("PASS","FAIL","baseline_only_pass"), ("FAIL","PASS","morrow_only_pass"),
                        ("PASS","PASS","both_pass"), ("FAIL","FAIL","both_fail")]:
            result = self.scored([a,"PASS"], [b,"PASS"])
            self.assertEqual(1, result["paired_outcomes"][key])
            self.assertEqual(1, result["comparable_pairs"])

    def test_partial_failure_is_incomplete(self):
        result = self.scored(["FAIL","NOT_OBSERVED"], ["PASS","PASS"])
        self.assertEqual(0, result["fully_reviewed_pairs"])
        self.assertEqual(1, result["scoring"]["A_baseline"]["incomplete"])

    def test_applicability_controls_comparison(self):
        passing = ["PASS","NOT_APPLICABLE"]
        result = self.scored(passing, passing)
        self.assertEqual(1, result["scoring"]["A_baseline"]["pass_with_exemptions"])
        self.assertEqual(1, result["paired_outcomes"]["both_pass"])
        result = self.scored(passing, ["PASS","PASS"])
        self.assertEqual(0, result["comparable_pairs"])
        self.assertEqual(1, result["paired_outcomes"]["different_applicability"])
        self.assertEqual(0, self.scored(["NOT_APPLICABLE"]*2, passing)["fully_reviewed_pairs"])


class RealCandidateFixtureTests(unittest.TestCase):
    def test_pinned_candidate_cases_are_runnable(self):
        here = Path(__file__).resolve().parent
        raw = (here / "PHASE3_LIVE_PILOT_FIXTURES_V0_2.json").read_bytes()
        spec = (here.parent / "00-CORE/MORROW_CORE_V1_DRAFT.md").read_bytes()
        plan = m.make_plan(json.loads(raw), spec, raw, "synthetic-test", "model-test-v1", 42)
        self.assertEqual(16, len(plan["trials"]))
        cases = {t["case_id"] for t in plan["trials"]}
        self.assertEqual({"T01", "T02", "T06", "T17", "T18", "T19", "T20", "T21"}, cases)
        self.assertTrue(all(len(t["stages"]) == 2 for t in plan["trials"] if t["case_id"] == "T21"))

if __name__ == "__main__":
    unittest.main()
