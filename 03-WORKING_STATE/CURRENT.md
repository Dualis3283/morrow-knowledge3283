# Where we left off · 31 December 2026

If we give two assistants the same information, can either of them explain why we made a decision and recognise when the reason no longer applies?

That’s the question we need to test. The [strategic decision](../00-CORE/STRATEGIC_DIRECTION_2026-10-14.md) still sets the priority. Use the [task register](TASK_REGISTER.md) to pick up the work.

The [31 December retrieval check](../05-RESEARCH/DECISION_RETRIEVAL.md) recovered a missing decision when we supplied the relevant project record by hand. We still need to establish whether an assistant can find it independently and preserve it in both a brief answer and a detailed explanation.

## What earlier work can we reuse?

[Find a previous example by question](../02-KNOWLEDGE/CONTEXT_BRIDGE.md#what-have-we-seen-before). Check what changed before applying the lesson or reopening a task.

On 2 October the [Context Bridge pilot](../05-RESEARCH/CONTEXT_BRIDGE_PILOT_01.md) tested five connections. Three were accepted, one was downgraded, and one direct analogy was rejected. The old website preference had been explicitly withdrawn. The branch protection example still taught us something about safeguards even though the same mechanism wouldn’t work in another system.

When a familiar problem comes up, retrieve the original example. Check what still applies, what changed, and where the analogy breaks down. Record the outcome when you use it. The pilot is complete. The [14 October decision](../00-CORE/STRATEGIC_DIRECTION_2026-10-14.md) changed the priority of application work while preserving its value as evidence.

## What we have

The [Core specification](../00-CORE/MORROW_CORE_V1_DRAFT.md) and Bridge remain drafts. The earlier proposals [#1](https://github.com/Dualis3283/morrow-knowledge3283/pull/1), [#35](https://github.com/Dualis3283/morrow-knowledge3283/pull/35), and [#43](https://github.com/Dualis3283/morrow-knowledge3283/pull/43) closed without merging. We recovered the specification, Bridge, optional visual checks, and both evaluation versions from [the integrated candidate](https://github.com/Dualis3283/morrow-knowledge3283/tree/c2f25e6ec5144cacf5090fa5bd8484f763f221df). Keep v0.1 for reproduction and as a dependency of v0.2.

The [Claude pilot](../05-RESEARCH/CLAUDE_PILOT_CHECKPOINT_2026-11-30.md) helped identify problems with the control group. It doesn't establish whether Morrow improves results. The [v0.2 protocol](../05-RESEARCH/CORE_MATCHED_EVALUATION_PROTOCOL_V0_2.md) describes how to test that. The offline checks exercise the tooling. A controlled comparison across models remains open.

## How to check the evaluator

Start with the [offline rehearsal](../05-RESEARCH/CORE_MATCHED_EVALUATION_PROTOCOL_V0_2.md#try-the-process-offline). We found that an unknown session or a repeated identifier with extra whitespace could pass the eligibility check. We also found that a justified exemption could make a finished review appear incomplete. The regression tests cover both issues. Compare only pairs scored on the same applicable checks. Independent scoring and protocol approval remain open.

## What changed

- [#48](https://github.com/Dualis3283/morrow-knowledge3283/pull/48) retired the old Compleated Loyalty proof request. The design is closed. Physical quality remains unknown.
- [#49](https://github.com/Dualis3283/morrow-knowledge3283/pull/49) covers import recovery, checkpoint holds, and how the public preview explains progress. A recorded hold still needs an authorised decision to resume.
- [#50](https://github.com/Dualis3283/morrow-knowledge3283/pull/50) and [#51](https://github.com/Dualis3283/morrow-knowledge3283/pull/51) established the current voice and introduction. The Mythos already matches #44. It remains optional.

## Application follow-up

- [Ascension](../01-PROJECTS/WEBSITE_AND_APPS.md#ascension-preview-recovery) had missing preview data in October. Eight track records were present on both website branches on 31 December. Playback remains a separate check.
- [Deck Planner](../01-PROJECTS/WEBSITE_AND_APPS.md) had passing checks for the Shorikai/Matzalantli and Victor Room multi-face cases. Those targeted checks cannot reconstruct the complete decks. Recover the exact dated lists before testing a full deck.
- The [Compleated Loyalty handover](../01-PROJECTS/COMPLEATED_LOYALTY.md) closed the design. Compare any physical feedback with the submitted edition before reopening a specific defect. The earlier proof request stays retired.

Ask Morrow used Workers AI in protected staging at the last recorded check. Model-bound inference passed. The keyboard-only walkthrough remained open. Confirm staging still matches before testing. Earlier OpenAI billing and first inference instructions are historical. The separate public Worker has no verified deployment here.

The [HAR Inspector](HAR_INSPECTOR_CHECKPOINT_2026-11-18.md) and [land comparison](DECK_PLANNER_LAND_COMPARISON_2026-11-21.md) have release evidence. Owner feedback remains separate. Keep product work with its project.

## Earlier records

[Previous working state](https://github.com/Dualis3283/morrow-knowledge3283/blob/2115e9d02be17f5e167f5d80a8507ad53462b6ac/03-WORKING_STATE/CURRENT.md) · [Previous task list](https://github.com/Dualis3283/morrow-knowledge3283/blob/2115e9d02be17f5e167f5d80a8507ad53462b6ac/03-WORKING_STATE/TASK_REGISTER.md) · [November readiness](PUBLIC_READINESS_2026-11-30.md). These preserve the evidence and earlier instructions. Use the project-specific Notion record for operational priorities. The GitHub checkpoint preserves evidence for the scope reviewed.
