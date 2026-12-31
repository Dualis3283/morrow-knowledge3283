# Best Practices and Learned Rules

This file distils reusable lessons from website deployment, Compleated Loyalty, MTG analysis, artifact production, connector work, and Morrow continuity work.

Use the [decision and checkpoint guide](DECISION_GUIDE.md) when evidence changes or work passes to another person.

## When records disagree

Use the [operating model](../00-CORE/OPERATING_MODEL.md#continuity-hierarchy) to decide what takes precedence. [Reconcile the affected records](PIPELINE_RECONCILIATION.md) and check what was actually saved. A connector badge alone tells us very little about whether we can read or write a particular file.

Use the [consistency protocol](../00-CORE/CONSISTENCY_PROTOCOL.md) to decide how much evidence a decision needs.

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
