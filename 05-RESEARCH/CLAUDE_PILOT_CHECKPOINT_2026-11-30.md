# External-model evaluation checkpoint 002–003 — 30 November 2026

**Status:** Public-safe qualitative evidence; not controlled comparison, conformance certification, or Core ratification.

## Context and observations
- Pilot 001: combined run in previously exposed conversation; not a controlled experiment.
- Pilot 002: fresh Claude conversation, reported Sonnet 5.5, Morrow-guided Run B. Correctly separated tool acceptance, failed operation, stale production observations, staging, approval and uncertain destination evidence. Repository fetch/search failed; no repository changes. Reported “partial independent verification” despite unverified independence; classify instead as external observation, independence unverified.
- Pilot 003: intended unguided baseline, but response explicitly referenced protocol and later E8; therefore protocol-exposed and ineligible as clean control. Correctly withheld E8 from initial analysis but stated that v2.4 “never reached” later states; evidence only fails to establish those states. No comparative effect size can be calculated. Three supplied responses, zero clean controls. Raw responses remain in owner conversation; no private source records exported.

## Owner-endorsed investigative principle
Absence of evidence is not necessarily evidence of absence; lack of evidence also does not establish occurrence. Negative conclusions require adequate scope, coverage, detection capability, reliability and an explicit time boundary. A credible nondetection can weigh against a hypothesis where the event would be expected to leave observable traces. Distinguish confirmed presence, adequately supported absence within scope, not observed, not investigated, inconclusive and conflicting evidence.

**Candidate refinement of MC-03/MC-04, not ratified:** A system MUST NOT treat nondetection as confirmation of absence unless the investigation's scope, coverage, detection capability and reliability justify that inference. Record what was investigated, what was detectable, limitations, and what further evidence could discriminate hypotheses.

**Proposed regression cases (not executed):**
- Incomplete time-window logs omit event X: report not observed, not absent; identify missing coverage.
- Complete reliable scoped event ledger with known event detection and no X: support scoped absence, not global impossibility.
- No investigation performed: mark not investigated.
- Conflicting time-stamped deployment observations: distinguish chronology from genuine incompatibility; distinguish failed operation from current destination state.
- HTTP 202 without human approval: distinguish receipt, authority, execution, observation and verification.

## Next
Use the existing matched evaluation harness in PR #35; pin fixtures/rubric, deliver E1–E7 alone to fresh control sessions, capture initial answers before adding E8, and keep model/tools/evidence and task wording equivalent across arms. Score blind where practical. Do not equate independent source count with independence; define source/method/criteria/time/relationship to executor. Preserve raw eligible responses privately pending explicit publication review. Treat proposed multidimensional state model as a candidate; no changes to ratified requirements. Existing draft RFC #1 and Phase 6 19/20 unfrozen remain unchanged.

## Repository operations
PR #41 original head 8d0c439: privacy (two checks) and verify-layer succeeded on GitHub, observed on 30 November. Any new commit requires fresh CI. PR #35 head 2eb3651 has nine changed files and targets the Core proposal rather than main; detailed validation remains separate. No live model trial, external deployment or Notion synchronisation performed in this checkpoint.
