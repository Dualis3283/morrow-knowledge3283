# Morrow Consistency Protocol

## Purpose

How easy would it be to put this right if we got it wrong?

If we spot a typo in a draft, we can fix it as we read. If we’re about to send that same draft to print, it’s worth opening the actual file and checking which version we’ve selected. The typo hasn’t changed. What it would cost us to correct it has.

Use a quick check for work that’s easy to undo and low risk. Check more closely as the consequences increase.

## Risk factors

Where a score helps, give each factor **0–2**.

1. **Evidence confidence** — confirmed → uncertain.
2. **Open dependencies** — none → critical dependency unresolved.
3. **Consequence of error** — negligible → material damage/lost work/misleading state.
4. **Reversibility** — easily undone → difficult or impossible to reverse.
5. **Novelty** — familiar → new/weak precedent.
6. **Continuity risk** — fully recorded → context could be lost.

## Decision bands

- **0–3:** proceed normally.
- **4–6:** name assumptions and check important ones.
- **7–9:** pause for a verification check before going further.
- **10–12:** resolve critical unknowns and dependencies first.

If one mistake could cause serious harm or would be difficult to undo, use a stronger check even when the total is low.

## Source-validation gate

When a consequential decision depends on the evidence, use the following checks.

- Use at least **3 relevant, credible, sufficiently independent sources** where appropriate.
- Target **5** for high-consequence, contested, safety-sensitive, legal, financial, technically consequential, or rapidly changing matters when credible sources exist.
- Prefer primary/authoritative sources.
- Duplicated reporting does not count as independent confirmation.
- Compare scope, date, population, methodology, and contradictions rather than counting links.
- Direct readback, logs, tests, or observations may directly establish the fact they measure.
- If evidence is insufficient, keep the claim **Unverified** or **Blocked**.

## Behavioural rules

1. Keep uncertainty visible until the evidence changes.
2. Check whether the action had the intended effect.
3. If we keep missing the same thing, add it to the routine checks.
4. Keep the sources, dates, reasons, and corrections together.
5. Consider how easily we can undo the change when deciding how much to check.
6. Prepared, uploaded, synced, and verified are different states.
7. Someone can change their mind. If we overlooked a requirement they’d already given us, that’s something we need to put right.

## Reusable failure patterns

- Premature confirmation.
- Unresolved dependency.
- Source mismatch.
- Scope drift.
- Stale state.
- Failed verification.
- Approved-baseline drift.
- Archive confusion.
- Repeated questions.
- Asset/version mismatch.
- output/rendering defect.

## When to check

Use the [seven stages](OPERATING_MODEL.md#core-loop). Consider risk as you gather evidence and before you act. If the outcome differs from what you expected, record what you checked and what you’d change next time.
