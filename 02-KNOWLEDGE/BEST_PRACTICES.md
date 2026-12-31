# Best Practices and Learned Rules

This file distils reusable lessons from website deployment, Compleated Loyalty, MTG analysis, artifact production, connector work, and Morrow continuity work.

Use the [decision and checkpoint guide](DECISION_GUIDE.md) when evidence changes or work passes to another person.

## If this is the only page you have

Before asking someone to repeat themselves, recover the latest relevant record. A summary can leave out the very detail that matters. Check the original whenever the answer depends on exact wording, an input, or a date.

For a handover, leave enough to answer these questions.

- Which project and date are we talking about? What was the person trying to achieve?
- What did we try, in what order, and where did it fail? What did we rule out and why?
- What did we agree, what did it replace, and what was only suggested?
- Where is the last verified version? Which checks passed and what did they actually establish?
- What’s blocked, what’s still unknown, and who can decide whether to resume?
- What remains to do, if anything? What change would make an earlier option worth reconsidering?

When the work changes Morrow, keep the reusable finding in Git. Link the evidence and the next open question from the working state. Record what you tested, what failed and how someone else can repeat the check. Keep private conversations and raw responses outside the public repository. If the decision changed, identify the earlier instruction it replaces. A [short handover](CONTEXT_BRIDGE.md#what-changes-when-the-answer-is-shorter) should still tell the next person when to leave completed work alone.

For example, the [five-case Context Bridge pilot](../05-RESEARCH/CONTEXT_BRIDGE_PILOT_01.md) is complete. Three connections were accepted, one was downgraded, and one direct analogy was rejected. In that last case the safety principle still applied. The implementation didn’t transfer. Reuse that distinction when comparing projects.

If a problem looks familiar, [check the earlier experience](CONTEXT_BRIDGE.md#what-have-we-seen-before). Keep new evidence with the project that produced it and link back to it from related work.

## When records disagree

Use the [operating model](../00-CORE/OPERATING_MODEL.md#continuity-hierarchy) to decide what takes precedence. [Reconcile the affected records](PIPELINE_RECONCILIATION.md) and check what was actually saved. A connector badge alone tells us very little about whether we can read or write a particular file.

Use the [consistency protocol](../00-CORE/CONSISTENCY_PROTOCOL.md) to decide how much evidence a decision needs.

Read the project-specific record first. Compare it with the current instruction and direct evidence. A newer Git commit can describe an older event. Keep dated decisions in the decision log and record which connector operation actually worked. Treat archived instructions as history unless someone explicitly reopens them.

Before closing a checkpoint, ask which earlier instructions it supersedes. Reconcile the affected project, working state, and task records. Read back the saved result where possible. If a check fails or is rate-limited, say what remains unverified. Keep prepared, saved, uploaded, synced, and verified distinct. Only the person can confirm their acceptance.

## Scope control

- Solve the requested delta without widening architecture or design language unnecessarily.
- If a local edit begins requiring routing/system changes, reassess before deploying.
- Separate remediation from redesign.
- Separate a new revision from unfinished work on an already-complete checkpoint.

## Source discipline

- Prove an option belongs to the allowed source set before comparing it.
- Dynamic facts require freshness checks.
- Primary/authoritative sources are preferred.
- Do not silently convert an inference into a confirmed fact.
- Record sources that materially support consequential decisions.

## Artifact production

- Generate/assemble is not the same as production-ready.
- Render the final output and visually inspect it.
- Separate authoritative data/mechanics from visual/generated layers.
- For print, digital approval and physical proof are separate gates.
- Keep printer/cutter/stock behaviour as its own production state.

## Website/deployment

- Freeze the current production baseline before change.
- Maintain rollback points.
- Use preview/preflight to catch missing assets.
- Smoke-test representative routes after deployment.
- Check public HTML/render, not only deployment status.
- Preserve source-of-truth files instead of relying on response-time transformations where possible.

## MTG

- Collection-only means recommendations must be demonstrably in the supplied collection.
- One physical copy should not be allocated to multiple decks unless explicitly changed.
- Exact dated deck lists matter because builds drift.
- Validate card mechanics rather than inferring from name/archetype reputation.
- Multi-type cards must be counted/analysed correctly.
- Commander/theme recommendations should respect the user's stated purpose, not just generic power.

## Creative work

- Preserve accepted voice and strongest material.
- Do not restart a locked creative direction merely because another style is possible.
- Use the work itself as evidence of capability.
- Public presentation should reveal enough to create interest without requiring total personal disclosure.
- A coherent narrative is often stronger than a complete catalogue.

## Related research

[What still holds after a correction?](../05-RESEARCH/CHECKPOINT_DECISIONS_2026-12-24.md) offers a proposed worksheet and review cases for disputed decisions.

## Housekeeping

- One canonical record per active concern.
- Historical checkpoints may remain, but their “next action” is not automatically current.
- Duplicate completion tickets should point to the canonical closure record.
- Stale “current baseline” claims should be moved into archive/history once externally superseded.
- Do not delete useful failure evidence merely because the problem is fixed.
