# Morrow Knowledge

**Morrow helps understanding compound without allowing history to become a cage.**

Morrow is an evidence-led framework for reasoning, knowledge continuity, verification and human–AI collaboration. It helps transform observations into understanding, decisions and verifiable action across models, platforms and tools.

This repository contains the public-safe, versioned methodology, reference implementations and evidence for Project Morrow. Development is active; universal compatibility is an engineering aim and worldwide adoption an aspiration, not an established result.

## Why keep the reasoning?

Imagine reopening a project six months later. You can see what changed, but why did you choose that approach? Which alternatives failed, and would you make the same choice today?

Start with the [ethos](00-CORE/MORROW_ETHOS.md), [language and voice](00-CORE/LANGUAGE_AND_VOICE.md), or [Mythos candidate](00-CORE/MORROW_MYTHOS.md). The [website record](01-PROJECTS/WEBSITE_AND_APPS.md) connects these ideas to the work.

## Start here

- [Decision and checkpoint guide](02-KNOWLEDGE/DECISION_GUIDE.md) for choosing a direction, testing recovery, and handling corrections.
- [Core v1 candidate specification (unratified draft)](https://github.com/Dualis3283/morrow-knowledge3283/blob/proposal/morrow-core-v1-spec/00-CORE/MORROW_CORE_V1_DRAFT.md)
- [Candidate conformance cases](https://github.com/Dualis3283/morrow-knowledge3283/blob/proposal/morrow-core-v1-spec/05-RESEARCH/CORE_V1_CONFORMANCE_CASES.md)
- [RFC 0001 review](https://github.com/Dualis3283/morrow-knowledge3283/pull/1)
- [Current Working State](03-WORKING_STATE/CURRENT.md) and [30 November public readiness checkpoint](03-WORKING_STATE/PUBLIC_READINESS_2026-11-30.md)
- [Contributing](CONTRIBUTING.md) and [security reporting](SECURITY.md)

**Verification boundary:** Core v1 and Bridge remain draft; the October record reports 24/24 synthetic Bridge tests and staged readback, not live model conformance. The public Cloudflare Worker is a source candidate, not an established live release; follow [issue #40](https://github.com/Dualis3283/morrow-knowledge3283/issues/40). Existing initiatives support the owner-approved [strategic direction](00-CORE/STRATEGIC_DIRECTION_2026-10-14.md).

## Canonical structure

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

The numbered directories above are the canonical knowledge structure. `apps/`, `cloudflare/`, and `scripts/` contain supporting implementations and tooling; `.github/` contains repository automation. Compleated Loyalty is an intentional project name.

## Status language

Morrow distinguishes these states:

**planned → attempted → accepted → active → independently verified → user confirmed**

And for persistent work:

**prepared ≠ saved ≠ uploaded ≠ synced ≠ verified**

A tool reporting success is not enough when the destination can be checked independently.

## Housekeeping rule

The repository is curated rather than being a transcript dump.

- **CORE** contains durable principles.
- **PROJECTS** contains deliverables, constraints, and project-specific state.
- **KNOWLEDGE** contains reusable findings and best practices.
- **WORKING_STATE** contains the latest operational snapshot and task register.
- **DECISIONS** preserves dated choices, alternatives, and reversal criteria.
- **RESEARCH** contains provisional or measurement-oriented work.
- **SOURCES** points back to authoritative records.
- **ARCHIVE** retains superseded states, duplicate records, and historical baselines without allowing them to masquerade as current state.

## Public-safety boundary

This repository is public. Sensitive personal history, private files, unpublished source material, credentials, private identifiers, and protected source content do **not** belong here. Public-safe summaries may point back to private authoritative records in Notion or other controlled storage when continuity requires it.

The [Contextual Exposure Assessment candidate](00-CORE/CONTEXTUAL_EXPOSURE_ASSESSMENT.md) supplements the publication privacy standard with review of combined information exposure.

## Checkpoints and ongoing work

See [Current Working State](03-WORKING_STATE/CURRENT.md) and [Task Register](03-WORKING_STATE/TASK_REGISTER.md).

The [30 November 2026 public readiness checkpoint](03-WORKING_STATE/PUBLIC_READINESS_2026-11-30.md) records the scope reviewed on that date. The detailed pipeline audit of **19 October 2026** and consolidation of 2 October 2026 are historical snapshots. See [pipeline audit](05-RESEARCH/MORROW_PIPELINE_AUDIT_2026-10-19.md).


### Ask Morrow staging
- `01-PROJECTS/ASK_MORROW_PHASE1C_STATUS.md` — current staging prototype evidence and remaining evaluation gate.


### Ask Morrow Workers AI
- `01-PROJECTS/ASK_MORROW_WORKERS_AI_CHECKPOINT.md` — free-provider evaluation, cost evidence, response-gate results and remaining system/UX gate.


## Magic: The Gathering Deck Lab

[Deck Lab](apps/deck-lab/) is an Android and browser deck-testing prototype. [Download the experimental debug APK (not a release-signed build)](apps/deck-lab/downloads/morrow-deck-lab-debug.apk), [get the source and instructions](apps/deck-lab/downloads/source.zip), or [view the playmat preview](apps/deck-lab/downloads/playmat-preview.png).

It uses Scryfall card data and a bounded, seeded scripted opponent; complex effects and Commander rules require manual handling. See [instructions and validation](apps/deck-lab/README.md) before interpreting results.
