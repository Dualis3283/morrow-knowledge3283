# Morrow Knowledge

Morrow is an evidence-led framework for reasoning, knowledge continuity, verification and human–AI collaboration.

Let’s say we spent the last six months building a deck. We’ve gone through the collection, tried different combinations, played a few games, and taken cards out that we were convinced would work.

Now I give you the deck list.

How much of what we learned have I actually given you?

You can see the cards we kept. What you can’t see is the one we took out because we could never get it into play in time. And if we’ve since changed how the deck generates mana, that’s probably one of the first cards I’d want to look at again.

That’s where Morrow comes in. I want to be able to pick up where we left off, understand why we made a decision, and question it when something changes. I’d also like Morrow to tell me if I’ve overlooked something and explain how it came to that conclusion.

**Morrow helps understanding compound without allowing history to become a cage.**

This is where we keep the method, the code we’ve written to try it out, and the results we can share publicly. We’re working towards using Morrow across different models, platforms, and tools. How well it works on each is something we have to test.

Start with the [ethos](00-CORE/MORROW_ETHOS.md), [language and voice](00-CORE/LANGUAGE_AND_VOICE.md), or [Mythos candidate](00-CORE/MORROW_MYTHOS.md). The [website record](01-PROJECTS/WEBSITE_AND_APPS.md) connects these ideas to the work.

## Start here

- [Decision and checkpoint guide](02-KNOWLEDGE/DECISION_GUIDE.md) for choosing a direction, testing recovery, and handling corrections.
- [Core v1 candidate specification (unratified draft)](00-CORE/MORROW_CORE_V1_DRAFT.md)
- [Candidate conformance cases](05-RESEARCH/CORE_V1_CONFORMANCE_CASES.md)
- [Original RFC 0001 (closed)](https://github.com/Dualis3283/morrow-knowledge3283/pull/1)
- [Current Working State](03-WORKING_STATE/CURRENT.md) and [30 November public readiness checkpoint](03-WORKING_STATE/PUBLIC_READINESS_2026-11-30.md)
- [Contributing](CONTRIBUTING.md) and [security reporting](SECURITY.md)

- [How we plan to compare models](05-RESEARCH/CORE_MATCHED_EVALUATION_PROTOCOL_V0_2.md) and [what we still need to decide](03-WORKING_STATE/TASK_REGISTER.md)

## What have we actually tested?

The October record shows that Bridge passed 24 out of 24 tests using synthetic examples. We also checked what came back from staging. We still need to establish how live models perform. Core v1 and Bridge are both drafts.

You can read the code for the public Cloudflare Worker here. Check [issue #40](https://github.com/Dualis3283/morrow-knowledge3283/issues/40) for deployment progress and the [agreed direction](00-CORE/STRATEGIC_DIRECTION_2026-10-14.md) for what we’re working towards.

## Where things live

```text
MORROW
├── 00-CORE
│   ├── MORROW_ETHOS.md
│   ├── LANGUAGE_AND_VOICE.md
│   ├── MORROW_MYTHOS.md
│   ├── OPERATING_MODEL.md
│   ├── CONSISTENCY_PROTOCOL.md
│   ├── RELATIONAL_CONTEXT_RULESET.md
│   └── VISUAL_SYSTEM.md
├── 01-PROJECTS
│   ├── PROJECT_REGISTER.md
│   ├── WEBSITE_AND_APPS.md
│   └── COMPLEATED_LOYALTY.md
├── 02-KNOWLEDGE
│   ├── BEST_PRACTICES.md
│   ├── CONTEXT_BRIDGE.md
│   └── PIPELINE_RECONCILIATION.md
├── 03-WORKING_STATE
│   ├── CURRENT.md
│   └── TASK_REGISTER.md
├── 04-DECISIONS
│   └── DECISION_LOG.md
├── 05-RESEARCH
│   └── MEASUREMENT_FOUNDATION.md
├── 06-SOURCES
│   └── SOURCE_REGISTRY.md
└── 07-ARCHIVE
    ├── HISTORICAL_BASELINE.md
    └── SUPERSEDED_AND_DUPLICATES.md
```

The numbered folders hold the project records. You’ll find the code in `morrow_bridge/`, `cloudflare/`, and `scripts/`, and the repository automation in `.github/`. Compleated Loyalty is the name of a project.

## Status language

If I ask you to save a deck and you tell me it’s done, I’m going to close the tab. When I come back, can I open the same list with the changes I just made?

Keep track of how far the work got.

**planned → attempted → accepted → active → independently verified → user confirmed**

For files, say which of these you’ve checked.

**prepared ≠ saved ≠ uploaded ≠ synced ≠ verified**

Where you can, open the copy at its destination and check it.

## What’s worth keeping?

Keep enough for someone else to follow the work without having to read every conversation.

- **CORE** explains the principles we keep coming back to.
- **PROJECTS** records what we’re building and the limits we agreed to work within.
- **KNOWLEDGE** keeps what we learned that could help elsewhere.
- **WORKING_STATE** tells you where we left off and what’s outstanding.
- **DECISIONS** records when and why we chose an approach, what else we considered, and what would make us reconsider.
- **RESEARCH** holds the questions we’re still testing and how we measure the results.
- **SOURCES** tells you where to check the original evidence.
- **ARCHIVE** keeps earlier versions so you can trace what changed.

## What can we share?

This repository is public. Keep personal history, private files, unpublished material, credentials, private identifiers, and protected content out of it. Where needed, a public summary can point to a restricted record in Notion or another controlled location without disclosing private details.

Read the proposed [Contextual Exposure Assessment](00-CORE/CONTEXTUAL_EXPOSURE_ASSESSMENT.md) alongside the publication privacy standard. What could someone work out by reading two entries together?

## Checkpoints and ongoing work

See [Current Working State](03-WORKING_STATE/CURRENT.md) and [Task Register](03-WORKING_STATE/TASK_REGISTER.md).

The [30 November 2026 public readiness checkpoint](03-WORKING_STATE/PUBLIC_READINESS_2026-11-30.md) records the scope reviewed on that date. The detailed pipeline audit of **19 October 2026** and consolidation of 2 October 2026 are historical snapshots. See [pipeline audit](05-RESEARCH/MORROW_PIPELINE_AUDIT_2026-10-19.md).

### Ask Morrow

Check the [current staging record](03-WORKING_STATE/CURRENT.md#application-follow-up) before resuming the earlier experiments.

## Magic: The Gathering Deck Lab

How much can we tell from a card appearing in an opening hand? We know it was drawn. To say it could be played, we’d have to check the available mana, the timing, and the other cards in play. That distinction between an observation and what we infer from it is why this example belongs here.

Development continues separately. The links below preserve the last public snapshot in this repository. See the [binary review](07-ARCHIVE/DECK_LAB_BINARY_REVIEW.json) for the exact files reviewed.

[Deck Lab](https://github.com/Dualis3283/morrow-knowledge3283/tree/afc718a5f874971a19d7096cf52c6d2bc5f5604b/apps/deck-lab) is an Android and browser deck-testing prototype. The published downloads are version 0.1.2. Android source is at 0.1.17. [Download the experimental debug APK (not a release-signed build)](https://github.com/Dualis3283/morrow-knowledge3283/blob/afc718a5f874971a19d7096cf52c6d2bc5f5604b/apps/deck-lab/downloads/morrow-deck-lab-debug.apk), [get the source and instructions](https://github.com/Dualis3283/morrow-knowledge3283/blob/afc718a5f874971a19d7096cf52c6d2bc5f5604b/apps/deck-lab/downloads/source.zip), or [view the playmat preview](https://github.com/Dualis3283/morrow-knowledge3283/blob/afc718a5f874971a19d7096cf52c6d2bc5f5604b/apps/deck-lab/downloads/playmat-preview.png).

Deck Lab uses Scryfall card data. The opponent follows a limited script, and you can use the same seed to repeat a test. You’ll need to handle complex effects and Commander rules manually. Read [how the tests work](https://github.com/Dualis3283/morrow-knowledge3283/blob/afc718a5f874971a19d7096cf52c6d2bc5f5604b/apps/deck-lab/README.md) before drawing conclusions from a game.
