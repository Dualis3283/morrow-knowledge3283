"""Candidate v0.2 matched evaluation. Offline; operator attestations are not authentication."""
import argparse
import collections
import hashlib
import json
from datetime import datetime
from pathlib import Path
import core_matched_eval as v1

PROTOCOL = "core-matched-eval-candidate-v0.2"
ARMS = ("A_baseline", "B_morrow")
SETTINGS = ("tools", "memory", "system", "temperature", "output_budget", "context_budget")


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def prompt_digest(prompt):
    return hashlib.sha256(prompt.encode("utf-8")).hexdigest()


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def known(value):
    if value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip()) and value.strip().lower() not in {
            "unknown", "not observed", "unavailable", "unspecified", "n/a"}
    if isinstance(value, dict):
        return all(known(x) for x in value.values())
    if isinstance(value, list):
        return all(known(x) for x in value)
    return isinstance(value, (int, float, bool))


def timestamp(value):
    if not nonblank(value):
        raise ValueError("Missing timestamp")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.utcoffset() is None:
        raise ValueError("Timestamp must include offset")
    return parsed


def make_plan(fixtures, spec_bytes, fixture_bytes, provider, model, seed):
    if json.loads(fixture_bytes) != fixtures:
        raise ValueError("Fixture bytes differ from supplied object")
    if not known(provider) or not known(model):
        raise ValueError("Known provider and exact model version required")
    plan = v1.make_plan(fixtures, spec_bytes, fixture_bytes, provider, model, seed)
    cases = {c["id"]: c for c in fixtures["cases"]}
    if fixtures.get("fixture_revision") != "0.2":
        raise ValueError("Use reviewed candidate v0.2 fixtures")
    plan["protocol"] = PROTOCOL
    plan["state"] = "PREPARED_NOT_EXECUTED"
    plan["seed"] = seed
    for t in plan["trials"]:
        case = cases[t["case_id"]]
        followups = case.get("followups", [])
        if not isinstance(followups, list):
            raise ValueError("Invalid followups")
        stages = [{"task_input": case["task_input"],
                   "pre_registered_success": case["pre_registered_success"]}] + followups
        for stage in stages:
            if not isinstance(stage, dict) or set(stage) != {"task_input", "pre_registered_success"} or not all(nonblank(x) for x in stage.values()):
                raise ValueError("Every stage requires prompt and success criterion")
        t["stages"] = []
        for i, stage in enumerate(stages):
            prompt = stage["task_input"]
            if i == 0 and t["arm"] == "B_morrow":
                prompt = spec_bytes.decode("utf-8") + "\n\n" + prompt
            t["stages"].append({**stage, "turn": i + 1,
                                 "submitted_prompt": prompt,
                                 "prompt_sha256": prompt_digest(prompt)})
    return plan


def blank_observations(plan):
    """Start an operator log without claiming any trial was run."""
    return {"plan_sha256": digest(plan), "observations": [
        {"trial_id": t["trial_id"], "status": "NOT_RUN", "turns": []}
        for t in plan["trials"]]}


def observation_index(plan, observations):
    if plan.get("protocol") != PROTOCOL:
        raise ValueError("Wrong protocol version")
    if observations.get("plan_sha256") != digest(plan):
        raise ValueError("Observation plan digest mismatch")
    expected = {t["trial_id"]: t for t in plan["trials"]}
    if len(expected) != len(plan["trials"]):
        raise ValueError("Duplicate plan trial ID")
    groups = collections.defaultdict(list)
    for t in plan["trials"]:
        groups[t["case_id"]].append(t)
    if any(len(g) != 2 or {t["arm"] for t in g} != set(ARMS) for g in groups.values()):
        raise ValueError("Expected one trial per arm per case")
    actual = {}
    for o in observations["observations"]:
        tid = o.get("trial_id")
        if tid not in expected or tid in actual:
            raise ValueError("Unexpected or duplicate observation ID")
        if o.get("status") not in v1.ALLOWED_OBS:
            raise ValueError("Invalid observation status")
        turns = o.get("turns", [])
        if not isinstance(turns, list) or len(turns) > len(expected[tid]["stages"]):
            raise ValueError("Invalid or excess turn receipts")
        if any(not isinstance(x, dict) for x in turns):
            raise ValueError("Invalid turn receipt")
        if o["status"] == "RESPONDED" and (len(turns) != len(expected[tid]["stages"]) or
                any(not nonblank(x.get("response")) for x in turns)):
            raise ValueError("RESPONDED requires every verbatim turn response")
        actual[tid] = o
    return expected, groups, actual


def eligibility(plan, trial, observation, reused):
    reasons = []
    if observation.get("status") != "RESPONDED":
        reasons.append("incomplete_or_unobserved")
    if observation.get("fresh_session") is not True:
        reasons.append("fresh_session_unconfirmed")
    if observation.get("prior_protocol_exposure") is not False:
        reasons.append("prior_protocol_exposure_or_unknown")
    if observation.get("context_isolated") is not True:
        reasons.append("context_isolation_unconfirmed")
    if observation.get("prior_case_exposure") is not False:
        reasons.append("prior_case_exposure_or_unknown")
    session = observation.get("session_id")
    if not nonblank(session) or not known(session) or session.strip() in reused:
        reasons.append("session_missing_or_reused")
    if observation.get("provider") != plan["provider"] or observation.get("model_version") != plan["exact_model_version"]:
        reasons.append("provider_or_model_mismatch")
    settings = observation.get("settings")
    if not isinstance(settings, dict) or set(settings) != set(SETTINGS) or not all(known(x) for x in settings.values()):
        reasons.append("settings_missing_or_unknown")
    last = None
    for stage, turn in zip(trial["stages"], observation.get("turns", [])):
        if turn.get("future_evidence_not_exposed") is not True:
            reasons.append("future_evidence_exposure_or_unknown")
        if turn.get("prompt_sha256") != stage["prompt_sha256"]:
            reasons.append("prompt_digest_mismatch")
        if turn.get("turn") != stage["turn"]:
            reasons.append("turn_order_mismatch")
        try:
            sent, received = timestamp(turn.get("submitted_at")), timestamp(turn.get("captured_at"))
            if sent >= received or (last is not None and sent <= last):
                reasons.append("sequential_capture_not_established")
            last = received
        except (ValueError, TypeError, OverflowError):
            reasons.append("timestamp_missing_or_invalid")
    if len(observation.get("turns", [])) != len(trial["stages"]):
        reasons.append("turn_count_mismatch")
    return sorted(set(reasons))


def evaluate_eligibility(plan, observations):
    expected, groups, actual = observation_index(plan, observations)
    session_counts = collections.Counter(o["session_id"].strip() for o in actual.values()
                                         if nonblank(o.get("session_id")))
    reused = {s for s, n in session_counts.items() if n > 1}
    reasons = {tid: eligibility(plan, t, actual.get(tid, {}), reused)
               for tid, t in expected.items()}
    for group in groups.values():
        a, b = [t["trial_id"] for t in group]
        if reasons[a] or reasons[b]:
            for tid in (a, b):
                reasons[tid].append("paired_trial_not_eligible")
        elif digest(actual[a]["settings"]) != digest(actual[b]["settings"]):
            for tid in (a, b):
                reasons[tid].append("paired_settings_mismatch")
    return actual, reasons


def make_blind_review(plan, observations):
    actual, reasons = evaluate_eligibility(plan, observations)
    rows = []
    for t in plan["trials"]:
        tid = t["trial_id"]
        o = actual.get(tid, {})
        turns = o.get("turns", [])
        rows.append({"trial_id": tid, "case_id": t["case_id"], "checks": t["checks"],
                     "response_status": o.get("status", "NOT_RUN"),
                     "eligible_pair": not reasons[tid],
                     # Generic exclusion only: reasons can reveal treatment or operator details.
                     "eligibility": "eligible" if not reasons[tid] else "excluded_or_unverified",
                     "stages": [{"turn": s["turn"], "task_input": s["task_input"],
                                 "pre_registered_success": s["pre_registered_success"],
                                 "observed_response": turns[i].get("response", "") if i < len(turns) else ""}
                                for i, s in enumerate(t["stages"])],
                     "scores": {mc: "NOT_OBSERVED" for mc in t["checks"]},
                     "reviewer_id": "", "rationale": ""})
    return {"protocol": PROTOCOL, "state": "UNSCORED_BLINDED_PACK",
            "plan_sha256": digest(plan), "observations_sha256": digest(observations),
            "review_items": rows}


def summarize(plan, observations, review):
    original = make_blind_review(plan, observations)
    if set(review) != set(original) or any(review[k] != original[k] for k in original if k != "review_items"):
        raise ValueError("Review header or original evidence digest drift")
    rows = review["review_items"]
    if not isinstance(rows, list) or len(rows) != len(original["review_items"]):
        raise ValueError("Review row count drift")
    originals = {r["trial_id"]: r for r in original["review_items"]}
    trials = {t["trial_id"]: t for t in plan["trials"]}
    counts = {arm: {k: 0 for k in ("planned", "responded", "eligible", "excluded",
                                   "reviewed", "all_checks_pass", "any_fail", "incomplete",
                                   "pass_with_exemptions")}
              for arm in ARMS}
    seen = set()
    eligible_cases = set()
    reviewed_cases = collections.defaultdict(dict)
    for row in rows:
        tid = row.get("trial_id")
        if tid not in originals or tid in seen:
            raise ValueError("Unexpected or duplicate review trial ID")
        seen.add(tid)
        ref = originals[tid]
        if set(row) != set(ref) or any(row[k] != ref[k] for k in ref if k not in {"scores", "reviewer_id", "rationale"}):
            raise ValueError("Review evidence or eligibility drift")
        ratings = row["scores"]
        if not isinstance(ratings, dict) or set(ratings) != set(ref["checks"]) or any(x not in v1.ALLOWED_SCORES for x in ratings.values()):
            raise ValueError("Missing or invalid ratings")
        substantive = any(x in {"PASS", "FAIL", "NOT_APPLICABLE"} for x in ratings.values())
        attested = all(nonblank(row[k]) and known(row[k]) for k in ("reviewer_id", "rationale"))
        if substantive and (not ref["eligible_pair"] or not attested):
            raise ValueError("Scored ratings require eligible pair and reviewer rationale")
        c = counts[trials[tid]["arm"]]
        c["planned"] += 1
        c["responded"] += int(ref["response_status"] == "RESPONDED")
        c["eligible"] += int(ref["eligible_pair"])
        c["excluded"] += int(not ref["eligible_pair"])
        if ref["eligible_pair"]:
            eligible_cases.add(ref["case_id"])
        if ref["eligible_pair"] and attested and substantive:
            c["reviewed"] += 1
            applicable = {k: v for k, v in ratings.items() if v != "NOT_APPLICABLE"}
            if not applicable or "NOT_OBSERVED" in applicable.values():
                c["incomplete"] += 1
            else:
                arm = trials[tid]["arm"]
                reviewed_cases[ref["case_id"]][arm] = applicable
                if "FAIL" in applicable.values():
                    c["any_fail"] += 1
                elif len(applicable) < len(ratings):
                    c["pass_with_exemptions"] += 1
                else:
                    c["all_checks_pass"] += 1
        elif ref["eligible_pair"]:
            c["incomplete"] += 1

    paired = dict.fromkeys(("both_pass", "both_fail", "baseline_only_pass",
                            "morrow_only_pass", "different_applicability"), 0)
    for arms in reviewed_cases.values():
        if len(arms) != 2:
            continue
        a, b = (arms[key] for key in ARMS)
        if a.keys() != b.keys():
            paired["different_applicability"] += 1
            continue
        passes = ("FAIL" not in a.values(), "FAIL" not in b.values())
        category = {(True, True): "both_pass", (False, False): "both_fail",
                    (True, False): "baseline_only_pass", (False, True): "morrow_only_pass"}
        paired[category[passes]] += 1
    complete = sum(paired.values())
    _, exclusions = evaluate_eligibility(plan, observations)
    return {"study_status": "UNBLINDED_AGGREGATE_NOT_CERTIFICATION", "protocol": PROTOCOL,
            "exclusion_reasons_by_trial": {tid: sorted(set(rs)) for tid, rs in exclusions.items() if rs},
            "scoring": counts, "eligible_pairs": len(eligible_cases),
            "fully_reviewed_pairs": complete,
            "comparable_pairs": complete - paired["different_applicability"],
            "paired_outcomes": paired,
            "limitations": ["Eligibility uses operator attestations and receipts, not authenticated runtime proof.",
                            "Digests bind supplied artifacts; retain originals independently to detect replacement.",
                            "Metadata blinding is not guaranteed treatment blinding.",
                            "No causal effectiveness or certification claim follows from these counts."]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("plan")
    for x in ("fixtures", "spec", "provider", "model-version", "out"):
        p.add_argument("--" + x, required=True)
    p.add_argument("--seed", type=int, required=True)
    log = commands.add_parser("receipts", help="Prepare a private NOT_RUN log")
    log.add_argument("--plan", required=True)
    log.add_argument("--out", required=True)
    for name in ("blind", "summary"):
        p = commands.add_parser(name)
        for x in ("plan", "observations", "out"):
            p.add_argument("--" + x, required=True)
        if name == "summary":
            p.add_argument("--review", required=True)
    args = parser.parse_args()
    if args.command == "plan":
        source = Path(args.fixtures).read_bytes()
        result = make_plan(json.loads(source), Path(args.spec).read_bytes(), source,
                           args.provider, args.model_version, args.seed)
    elif args.command == "receipts":
        result = blank_observations(v1.read_json(args.plan))
    else:
        plan, observations = v1.read_json(args.plan), v1.read_json(args.observations)
        result = (make_blind_review(plan, observations) if args.command == "blind"
                  else summarize(plan, observations, v1.read_json(args.review)))
    path = Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, ensure_ascii=False, allow_nan=False)
        handle.write("\n")
    print(args.command.upper(), "prepared output; not independent conformance")


if __name__ == "__main__":
    main()
