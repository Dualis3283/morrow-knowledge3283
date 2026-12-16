# Morrow — Contextual Exposure Assessment (CEA)

**Version:** 0.1 · 16 December 2026
**State:** Owner-requested framework candidate; local verification does not establish adoption.
**Authority:** Extension of [Publication Privacy](PUBLICATION_PRIVACY.md), [Consistency Protocol](CONSISTENCY_PROTOCOL.md), [Release Review](RELEASE_REVIEW_PROTOCOL.md) and [Reference Retention Lifecycle](REFERENCE_RETENTION_LIFECYCLE.md). It does not override them or constitute legal certification.

> Understanding compounds through correlation. So does exposure.

## 1. Purpose and scope

Evaluate not only what an artifact reveals, but what becomes inferable when it is combined with other accessible information. Public availability is not blanket permission for reuse, correlation or republication.

Apply CEA before publication or expansion of access to repositories, websites, chatbot corpora, documents, screenshots, logs, downloads, metadata, integrations and public-facing summaries. Reassess when audience, source, permission, purpose, retention or linkage changes. Routine edits with no material exposure change may reuse a still-valid review after verifying the delta.

Keep real evidence, identities, candidate linkage paths and private review records in approved restricted storage. Publish only appropriately classified, deliberately approved outcomes and synthetic teaching examples. Do not collect additional personal data merely to prove a possible linkage.

## 2. Exposure dimensions

Rate each dimension before and after mitigation. Use 0 for low exposure supported by evidence, 1 for bounded or material exposure requiring review, and 2 for significant exposure. Unknown is not zero; record unknown and hold until resolved. Scores describe residual risk, not the value of a person or permission to publish.

| Dimension | 0 — bounded | 1 — material | 2 — significant |
|---|---|---|---|
| Identity | No unnecessary identifying data | Approved identity or indirect identifiers | Private or readily identifiable third-party details |
| Correlation | No material new linkage identified | Plausible linkage to other approved information | Combined sources reveal sensitive or unintended attributes |
| Persistence | Controlled retention and known copies | Public/versioned history or downstream caching | Difficult-to-remove copies, unmanaged mirrors or unknown onward retention |
| Intent | Destination and use align with approval | Foreseeable secondary use or broader audience | Credible misuse or incompatible purpose |
| Control | Scope, permissions and removal path verified | Partial control over onward copies | No reliable control, revocation or accountability |

Evidence for each score: observation, source reference, review date and coverage limits. Treat plausible adverse uses as hypotheses, not proven events. A private score record may refer to a controlled source rather than copying its contents.

## 3. Decision gates

Hard stops apply regardless of the total: unapproved private material, unauthorized third-party identifiers, credentials or protected source content, unverified classification or source permissions, failed or missing required checks, and unresolved material unknowns. Follow the stricter governing policy. Do not use consent from one person to authorize another person's disclosure.

After resolving hard stops, sum the five residual scores (0–10):

- 0–3: proportionate documented review; routine low-risk changes may be reviewed by the author when policy allows.
- 4–6: independent semantic review, explicit mitigation and owner approval required.
- 7–10: hold publication; reduce exposure and reassess. No score overrides a hard stop.

A score is a prioritization aid, not a probability, compliance result or substitute for judgement. Escalate a single consequential condition even if the arithmetic suggests low risk. A review is bound to the exact candidate revision, audience and purpose; changes invalidate the applicable approval.

Outcomes: HOLD, REVIEW REQUIRED, or ELIGIBLE FOR RELEASE GATE. Eligibility is not publication authority, deployment or independent verification.

## 4. Operating loop

Context: identify the artifact, purpose, audience, destination, policy, authorized scope and candidate revision.
Evidence: classify content and inspect relevant metadata, history, links, access and already-public context.
Pattern: consider combinations that create a new identification or disclosure path; avoid unnecessary collection.
Interpretation: distinguish observations, credible hypotheses, alternatives and unknowns; rate the five dimensions.
Action: minimize, generalize, redact, segregate, restrict access or do not publish. Prefer deletion of unnecessary identifiers over plain hashing. Pseudonyms and hashes can remain linkable; use synthetic identifiers for public examples.
Verification: confirm candidate revision, source permissions, applicable scans, semantic review, retention and residual risk. If approved, use normal release controls and independently read back the destination.
Lesson: retain a private checkpoint with the decision, changed assumptions, remediation, review trigger and remaining dependency. A new copy or exposure is a new finding, not proof of compromise.

## 5. Lifecycle and incident boundary

Prepared, reviewed, accepted, active, independently verified and owner-confirmed are distinct. A deleted current file is not proof of deletion from history, caches, forks or third-party stores. Record confirmed removal receipts separately from attempted removal and unavailable copies.

For suspected disclosure: restrict access where authorized, record minimum necessary evidence privately, assess affected surfaces and dependencies, rotate exposed secrets where applicable, coordinate controlled remediation, and verify outcomes. Do not republish sensitive values in a ticket, diff, test, public review record or CI log. Do not rewrite public history or alter protections without an explicitly approved controlled plan.

For public AI: admission of a source into a public corpus is a separate decision from publication of an individual excerpt. Review generated combinations and access scope; do not grant the public assistant access to private continuity records.

## 6. Synthetic examples

These are invented teaching scenarios, not incident reports.

| Scenario | Initial dimensions I/C/P/I/Ctl | Decision and mitigation |
|---|---|---|
| A generic method document without personal examples | 0/0/1/0/1 = 2 | Routine review; verify history and publish only through ordinary gate |
| Project timeline plus a separately approved public biography permits an unintended inference | 1/2/1/1/1 = 6 | Independent review; remove unnecessary dates or linkage; reassess |
| A sample export contains an unapproved private identifier | 2/1/2/1/2 = 8 | Hard stop; remove or replace with synthetic data; verify the new candidate |
| A clean current file has an unresolved historical copy | 0/1/2/1/2 = 6 | Hold if material unknown; assess history and permissions; do not claim erasure |

## 7. Implementation boundary

The private review template in [CEA review template](../05-RESEARCH/CEA_REVIEW_TEMPLATE.md) is reusable across projects. The local evaluator in [contextual_exposure_gate.py](../05-RESEARCH/contextual_exposure_gate.py) validates a minimal decision record and fails closed on missing evidence or approval. It does not discover PII, validate evidence truth, inspect access, identify people, certify anonymity, or authorize a push.

The existing publication scanner remains required. A passing static scan is not sufficient for contextual exposure. Routine CI executes evaluator regression tests; actual semantic assessments remain restricted and must not be uploaded to a public CI job. Adoption and effectiveness require independent review and a pilot; no improvement percentage is claimed.
