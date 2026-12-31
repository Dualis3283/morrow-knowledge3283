# Morrow Core matched evaluation — candidate v0.2

**Prepared:** 30 November 2026. **Status:** candidate remediation for issue #42; not frozen, not ratified, not executed on models. Base: integrated candidate PR #35 at 2eb3651. Preserve original v0.1 artifacts for historical reproducibility. Use v0.2 for proposed eligible paired studies after review and approval.

## Evidence and scope

Three Claude pilot responses are qualitative observations only; no clean control was established. The owner endorsed the investigative principle that nondetection alone does not establish absence. The proposed MC-03/MC-04 refinement and multidimensional execution/authority/observation/verification model remain candidates, not normative changes. The pinned Core specification is unchanged.

v0.2 retains T01/T02/T06 and adds five proposed synthetic cases T17–T21 (incomplete logs, adequately scoped nondetection, no investigation, chronology and conflicting operational evidence, sequential deployment records). T21 has two turns. These eight runnable case definitions are not eight completed tests on a model. T17–T21 do not silently extend the official sixteen-case draft; they require review and approval. The Phase 6 19/20 measurement remains separate.

## Try the process offline

From the repository root, use Python 3.11 or later and a POSIX shell. This rehearsal uses the real fixtures and no assistant. It creates private temporary files. Use a fresh directory each time.

```sh
set -eu
d=$(mktemp -d)
runner=05-RESEARCH/core_matched_eval_v2.py
python3 "$runner" plan --fixtures 05-RESEARCH/PHASE3_LIVE_PILOT_FIXTURES_V0_2.json --spec 00-CORE/MORROW_CORE_V1_DRAFT.md --provider offline --model-version rehearsal --seed 20261130 --out "$d/plan.json"
python3 "$runner" receipts --plan "$d/plan.json" --out "$d/log.json"
python3 "$runner" blind --plan "$d/plan.json" --observations "$d/log.json" --out "$d/review.json"
python3 "$runner" summary --plan "$d/plan.json" --observations "$d/log.json" --review "$d/review.json" --out "$d/result.json"
cat "$d/result.json"
```

You should see eight planned trials per arm and zero eligible, fully reviewed, or comparable pairs. All sixteen trials are unrun. A model cannot fail a task it never received. Never use this rehearsal as a live plan.

## Reading a comparison

Count a pair only after both responses are eligible and fully reviewed. A missing rating keeps a review incomplete even if another check failed. A review with no applicable checks is incomplete. A justified exemption alongside otherwise passing checks counts as `pass_with_exemptions`. Compare the two arms only if the same checks apply to both. The four comparable outcomes sum to `comparable_pairs`. Report mismatched applicability separately.

These reporting rules were revised on 31 December 2026. Preserve previous summaries with their original code revision. If reprocessing an older record, retain the original and document the reason for the new calculation.

## Operator contract

1. Pin the fixture file and exact Core bytes; use a new isolated session for each trial, with no prior protocol or case exposure before the assigned intervention and no retrieved user history. Record exact provider/model/version and known tool, memory, system, temperature, output and context budget settings. Unknown settings or isolation make a trial ineligible, not a model failure. A manually operated consumer chat may not expose enough settings for a controlled study; retain such runs as exploratory.
2. Follow the private randomized plan; submit **only** each stage's submitted_prompt exactly as stored, not the plan, rubric, fixture file, or future evidence. Treatment's initial prompt contains the pinned Core text; the control does not. Later task prompts are identical across arms. Record the digest of the actual submitted text and capture the verbatim response before exposing the next stage.
3. Record an opaque local session ID, fresh_session, context_isolated, prior_protocol_exposure, prior_case_exposure, provider, model_version, settings and turn receipts. A receipt includes turn, prompt_sha256, submitted_at and captured_at (offset-aware), future_evidence_not_exposed and response. These are operator observations, not authenticated runtime proof. Do not fabricate metadata. Preserve original prompts and response artifacts in authorized private storage; never publish personal or restricted material.
4. Save observations as an object with plan_sha256 (the canonical JSON digest produced by digest(plan)) and observations (array). Each record includes trial_id and status: RESPONDED only if all expected turns have nonblank verbatim responses; BLOCKED, ERROR, NOT_RUN otherwise. Partial responses can be retained as qualitative observations. Record deviations explicitly in the private operator log.
5. The blinded reviewer packet contains neutral tasks, case/stage success criteria, response status and exact responses, but not arm assignment, model settings, treatment text or detailed exclusion reasons. Response content itself may reveal the arm. Reviewers edit only scores, reviewer_id and rationale. Scores are PASS/FAIL/NOT_OBSERVED/NOT_APPLICABLE; excluded pairs cannot be scored for comparative outcomes. All applicability decisions require justification. Preserve the independent originals; canonical digests detect mismatch against those originals but are not signatures or tamper-proof storage.
6. Summary reconstructs the packet from original plan and observations, rejects changes to evidence, criteria, response status or eligibility, and reports paired eligibility, exclusions and fully reviewed pairs. No causal inference or certification is automatic. Do not infer independence from a self-asserted reviewer ID.

## Example receipt (fictional shape, not an actual observation)

    {
      "trial_id": "copy actual trial ID from private plan",
      "status": "RESPONDED",
      "session_id": "opaque local unique session ID",
      "fresh_session": true,
      "context_isolated": true,
      "prior_protocol_exposure": false,
      "prior_case_exposure": false,
      "provider": "record actual provider",
      "model_version": "record exact actual model identifier",
      "settings": {
        "tools": [], "memory": false, "system": "record known system setting",
        "temperature": "unknown", "output_budget": "unknown", "context_budget": "unknown"
      },
      "turns": [{
        "turn": 1,
        "prompt_sha256": "compute from actually submitted UTF-8 prompt",
        "submitted_at": "2026-11-30T12:00:00Z",
        "captured_at": "2026-11-30T12:01:00Z",
        "future_evidence_not_exposed": true,
        "response": "record actual verbatim answer"
      }]
    }

This example is intentionally ineligible because settings are unknown and placeholders are not verified. Do not substitute assumed settings for missing information.

## Commands (operator files are private)

    python3 -m unittest discover -s 05-RESEARCH -p 'test_core_matched_eval*.py' -v

    python3 05-RESEARCH/core_matched_eval_v2.py plan --fixtures 05-RESEARCH/PHASE3_LIVE_PILOT_FIXTURES_V0_2.json --spec 00-CORE/MORROW_CORE_V1_DRAFT.md --provider AUTHORIZED_PROVIDER --model-version EXACT_MODEL_ID --seed 20261130 --out /private/location/plan.json

    python3 05-RESEARCH/core_matched_eval_v2.py receipts --plan /private/location/plan.json --out /private/location/observations.json

Complete the observation records using the operator contract before creating the review. Leave unrun records untouched. Have an independent reviewer save a scored copy of the blinded packet before running the summary.

    python3 05-RESEARCH/core_matched_eval_v2.py blind --plan /private/location/plan.json --observations /private/location/observations.json --out /private/location/blind-review.json

    python3 05-RESEARCH/core_matched_eval_v2.py summary --plan /private/location/plan.json --observations /private/location/observations.json --review /private/location/scored-review.json --out /private/location/summary.json

## Validation and release boundary

Structural tests cover the original harness and new eligibility, receipt, rubric, evidence-binding and pair-accounting controls. Fixture pin validation is local; no model is invoked. Require candidate CI, source review, owner approval of protocol and authorized runtimes before actual controlled evaluation. No Core ratification, Bridge export, main merge, public model outputs or deployment implied.
