# Morrow Context Bridge & Relevance Engine v1

**Established:** 2 October 2026

## Purpose

Operationalise the Relational Context Ruleset.

The Context Bridge answers:

> **What from the past may help us understand this better now, and does it still apply?**

It is neither a memory dump nor a personality-prediction system.

## What have we seen before?

I can remember that we fixed a layout and still miss the same problem on another page. What I need to remember is that the page passed our checks while the lettering was visibly cut off. That changes what I check next time.

Start with the question closest to yours. Follow the link for the circumstances, evidence, and limits of the original finding.

| What are we trying to understand? | What we learned and when to use it |
| --- | --- |
| [Why did a page pass when it was visibly broken?](../07-ARCHIVE/WEBSITE_LAYOUT_PHOTO_CHECKPOINT_2026-10-12.md#evidence) | Laptop photos exposed clipped text inside a component. Measure the lettering against its own container, even when the page fits the screen. |
| [Can someone comfortably use the controls?](../01-PROJECTS/WEBSITE_AND_APPS.md#live-mobile-evidence) | Three mobile controls were raised to 44px. Open collapsed sections before measuring. A hidden control has no visible height to check. |
| [What survives a rollback?](../05-RESEARCH/WORKFLOW_LOG.md#historical-public-snapshot-retirement) | Removing content from the latest page left older deployments available. We retired 91 deployments. Recheck public copies after a privacy correction and keep recovery material in authorised storage. |
| [Did the model produce that result?](../01-PROJECTS/MORROW_SITE_ASSISTANT.md#workers-ai-proof-of-concept-checkpoint--1-october-2026) | The response check went from 12/26 to 26/26. All 42 safety trials ran without inference. Establish which component handled a request before crediting the model. |
| [Can we compare two answers fairly?](../05-RESEARCH/CLAUDE_PILOT_CHECKPOINT_2026-11-30.md#context-and-observations) | A proposed control had already seen the protocol. Keep the observation for investigation and exclude it from the comparison. |
| [What if the search found nothing?](../05-RESEARCH/CLAUDE_PILOT_CHECKPOINT_2026-11-30.md#owner-endorsed-investigative-principle) | Ask whether the event would have been visible in the period and sources checked. Say what could still be missing. |
| [Does an old preference still apply?](../05-RESEARCH/CONTEXT_BRIDGE_PILOT_01.md#b--historical-preference--change) | A later design decision withdrew an earlier preference. Keep the history and follow the current brief. |
| [Can we reuse a solution from another project?](../05-RESEARCH/CONTEXT_BRIDGE_PILOT_01.md#c--false-direct-analogy) | A safeguard mattered in both places. The implementation only worked in one. Check what each system can actually enforce. |
| [Why did we disagree?](../05-RESEARCH/CONTEXT_BRIDGE_PILOT_01.md#e--disagreement-as-discovery) | We meant different things by continuity. Ask what each person understands before choosing a solution. |
| [Does an approved design settle the print question?](../01-PROJECTS/COMPLEATED_LOYALTY.md#design-closure--23-december-2026) | The design is closed. Physical quality needs separate evidence. Use the submitted edition if a defect is reported. |
| [Can I safely close this tab?](../apps/deck-lab/README.md#saving-an-import) | The import worked even when storage failed. Check the final message, preserve the list, and retry without adding a second copy. |

### How to keep an experience accessible

Keep the full account in one place. Link to the exact section from the question or project that would lead someone back to it. Leave enough in the link’s surrounding text to explain why it matters and when it stops applying.

Before removing a copy, try finding the lesson from a different project. Can you reach the original evidence, explain what changed, and tell whether any action remains? Keep unique observations and corrections. If a reader has to work offline or lacks permission to follow a link, keep a short approved explanation where they need it. Never copy private evidence into a public record to make it easier to find.

## Core flow

**Current situation → candidate prior context → relevance test → freshness/change test → scope check → difference check → present connection → combined reasoning → lesson capture**

Retrieval and judgment are separate operations.

A record can be relevant enough to retrieve while still being too stale, too different, too narrow, or too uncertain to influence the current conclusion.

## Context-record metadata

Use these fields where useful:

| Field | Purpose |
|---|---|
| Type | principle / preference / decision / lesson / failure-pattern / successful-pattern / open-question / personal-perspective / source-fact |
| Scope | project / domain / cross-project / general |
| Subject | what the record concerns |
| Recorded date | when the information was captured |
| Last confirmed | most recent explicit validation, when applicable |
| Confidence | confirmed / probable / provisional / superseded |
| Source | recoverable supporting pointer |
| Cross-project relevance | none / possible / demonstrated |
| Superseded by | newer authoritative record |
| Retrieval boundary | broad / project-scoped / direct-relevance-only |

This metadata does not need to become a rigid database schema everywhere. It is the minimum conceptual contract for reliable retrieval.

## Relevance test

A candidate record should be surfaced only when enough of these checks pass:

1. **Subject relevance** — same subject, actor, object, or decision?
2. **Pattern relevance** — meaningfully similar mechanism or failure/success pattern?
3. **Decision relevance** — could it materially alter an option, risk, or interpretation?
4. **Freshness** — is the information current enough for the claim?
5. **Change check** — has the person, project, requirement, or environment changed?
6. **Scope check** — is the context appropriate to surface in this situation?
7. **Difference check** — what makes the earlier situation materially different?

A contextual connection is evidence to inspect, not a conclusion to inherit.

## Jeff Goldblum effect

When a later situation reveals a meaningful connection to earlier learning:

1. retrieve the earlier record;
2. state the connection;
3. explain why it may matter;
4. identify material differences;
5. test whether the earlier lesson still applies;
6. use the result as additional evidence rather than automatic precedent.

This is a **relevance bridge**.

## Personal-context guardrail

For preferences, beliefs, and behavioural observations:

Prefer:

> **Historically observed preference — last confirmed [date].**

Avoid silently presenting it as:

> **Current preference.**

Past behaviour is evidence about a person, not a definition of that person.

When a current decision materially depends on the preference, compare the historical record against present expression.

## Disagreement diagnostic

When two interpretations conflict, inspect whether the difference comes from:

- different evidence;
- different interpretation of shared evidence;
- changed circumstances;
- different definitions;
- stale context;
- different priorities;
- genuinely different judgment.

Do not assume disagreement means one party has failed.

## Presentation rule

When retrieved context materially affects an answer, make the bridge understandable:

- **Prior context** — what was learned before.
- **Why it connects** — shared subject, mechanism, or pattern.
- **What differs now** — material changes.
- **Current weight** — how strongly the old context should influence present reasoning.

Do not force this structure into low-risk conversation when the connection is obvious.

### What changes when the answer is shorter?

If I ask whether we’re finished with [Compleated Loyalty](../01-PROJECTS/COMPLEATED_LOYALTY.md#design-closure--23-december-2026), a useful short answer is “The design is finished. We haven’t checked a physical copy yet.”

If I ask why, explain what we approved and what we still need to see. If the print comes back too dark, compare the affected card with the submitted edition before changing the artwork. If I ask about another deck, take the comparison method with you. Leave the approval with the deck it belongs to.

Check the latest decision for the project and version in question. A familiar name might only be an example. If the distinction changes the action and the available evidence cannot settle it, ask which project the person means.

Give the answer and any condition that could change it. For a recommendation, explain the deciding evidence and the trade-off. For an investigation, trace the alternatives, failures and remaining uncertainty. Check that the shorter answer still leads to the same action with the same degree of confidence.

[How we tested the retrieval step](../05-RESEARCH/DECISION_RETRIEVAL.md)

## Initial pilot

The [five-case pilot](../05-RESEARCH/CONTEXT_BRIDGE_PILOT_01.md) finished on 2 October 2026. Reuse its findings below. The original test design is preserved here for comparison if a new question warrants another trial.

The plan called for 3–5 existing durable records covering the following cases.

1. one genuine cross-project Jeff Goldblum-effect connection;
2. one historical preference that must be checked for change;
3. one false or weak analogy that should be rejected;
4. one prior failure-pattern that produces a useful standing check.

For any future comparison, record why each candidate was accepted, downgraded, or rejected.

## Evaluation

Track:

- useful prior connections surfaced;
- false/forced analogies;
- stale assumptions avoided;
- user repetition prevented;
- disagreements that reveal new information;
- retrievals that were relevant but correctly given low decision weight.

## Relationship to other Morrow systems

- **Relational Context Ruleset** — why context should be used this way.
- **Context Bridge** — what prior context to retrieve and how to test it.
- **Pipeline Reconciliation** — which record is current when records conflict.
- **Consistency Protocol** — how much verification a consequential claim/action requires.
- **Source & Research Archive** — provenance and source pointers that make retrieval inspectable.


## Pilot 01 result — 2 October 2026

Five bridge cases were tested against existing durable records.

| Test | Outcome | Lesson |
|---|---|---|
| Exact-source preservation from Deck Planner → Context Bridge evaluation | **Accepted** | Reproducible learning needs recoverable source/input, not only paraphrased conclusions. |
| “One identity / many forms” historical website preference | **Downgraded / not current** | Explicit later removal supersedes the old design preference; retain it only as design history. |
| GitHub branch-protection fallback → Notion/Context Bridge mechanics | **Direct analogy rejected** | Only the abstract safety-boundary principle transfers; implementation mechanics do not. |
| Compleated Loyalty digital approval vs physical proof → contextual applicability | **Accepted** | Validation at one layer does not prove the next layer; retrieved ≠ relevant ≠ current ≠ authoritative. |
| Recent disagreement over continuity/determinism framing | **Accepted** | Disagreement exposed a definition mismatch and produced a better relational model. |

Pilot totals:
- useful bridges accepted: **3**;
- stale/historical assumption downgraded: **1**;
- direct false analogy rejected: **1**;
- forced analogies accepted: **0**;
- user repetition required: **0**.

### Pilot refinement

Add explicit Context Bridge outcomes:
- **Retrieved** — candidate surfaced for inspection.
- **Accepted** — materially relevant and sufficiently current/applicable.
- **Downgraded** — relevant history but weak/currently superseded decision weight.
- **Rejected** — analogy/context does not meaningfully apply.

Also distinguish **direct analogy** from **abstract principle transfer**. A direct analogy may be rejected while a higher-level lesson remains valid.

Metadata should be added **on use**, not through mass archive tagging.
