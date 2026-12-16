# Contextual Exposure Assessment — private review template

**Classification:** Complete in approved restricted storage; do not commit a populated record to a public repository. This blank template is public-safe.

## Context and evidence

- Review ID / date / reviewer role:
- Artifact and immutable candidate revision:
- Purpose, audience, destination and approved scope:
- Governing policy / classification / source approval:
- Evidence references (restricted), coverage and unknowns:
- Existing public information relevant to this review:
- Alternative interpretations / plausible secondary use:
- Third-party interests, consent or applicable authorization:

## Dimensions and mitigation

| Dimension | Initial score (0–2 or unknown) | Evidence / limitation | Mitigation | Residual score |
|---|---|---|---|---|
| Identity | | | | |
| Correlation | | | | |
| Persistence | | | | |
| Intent | | | | |
| Control | | | | |

Hard stops checked: classification, private material, third-party authorization, secrets/protected material, source permissions, material unknowns, required checks. Record actual verification evidence separately.

Residual score / decision / rationale:
Independent reviewer and owner approval (where required):
Candidate revision, intended destination and purpose bound to approval:
Action owner / verification method / retention and removal controls:
Review trigger (including a changed candidate or audience):
Post-release readback / remaining exposure / lesson:

## Minimal evaluator record

Store the following JSON privately. Values are intentionally incomplete; the example holds rather than passing.

```json
{
  "candidate_revision": "",
  "purpose": "",
  "audience": "",
  "destination": "",
  "evidence_refs": [],
  "scores": {
    "identity": null,
    "correlation": null,
    "persistence": null,
    "intent": null,
    "control": null
  },
  "checks": {
    "classification_verified": false,
    "private_material_cleared": false,
    "third_party_authorized": false,
    "protected_material_cleared": false,
    "source_permissions_verified": false,
    "material_unknowns_resolved": false,
    "required_checks_passed": false
  },
  "review": {
    "semantic_review_completed": false,
    "independent_review_completed": false,
    "owner_approval": false,
    "mitigation_recorded": false
  }
}
```

Run locally: `python3 05-RESEARCH/contextual_exposure_gate.py path-to-private-review.json`. This checks the declared structure and decision thresholds only. Use false when a check is unresolved. A true value is a recorded assertion, not machine-verified evidence. Never pass a private record to public automation. A separate release gate and post-release verification remain required.
