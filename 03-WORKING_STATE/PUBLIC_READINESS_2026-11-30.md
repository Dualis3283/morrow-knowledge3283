> Historical checkpoint. Follow [the current register](TASK_REGISTER.md) for outstanding work.

# Public readiness and external-model pilot — 30 November 2026

**Classification:** public-safe checkpoint and proposed remediation; not Core ratification or independent certification.

## Evidence and findings
- Main baseline: [214973a](https://github.com/Dualis3283/morrow-knowledge3283/commit/214973a099acb3b85d0b1990e0520958148d10c0), 21 November. October pipeline audit remains a dated snapshot, not evidence that the whole repository stopped changing.
- GitHub metadata readback: secret scanning and push protection enabled; protected main requires privacy and verify-layer; default Actions token read-only; Actions cannot approve PR reviews. Workflow-level overrides and history-wide secret exposure remain unreviewed.
- Repository description and seven topics updated; Cloudflare blocker tracked in [issue #40](https://github.com/Dualis3283/morrow-knowledge3283/issues/40). Deployment remains unverified.
- Core [RFC #1](https://github.com/Dualis3283/morrow-knowledge3283/pull/1) remains open/draft; the specification and sixteen cases can be read on its proposal branch. The historical 24/24 Bridge synthetic tests were not rerun here. Phase 6 remains 19/20 and unfrozen.

## External model pilot
The owner supplied a Claude response (reported Sonnet 5.5, 30 November). It distinguished tool acceptance from authorisation, staging from production, and a failed operation from later conflicting production observation; it preserved chronology, disclosed limited repository access, and corrected prior assumptions about debug signing and source duplication. It explicitly acknowledged prior repository exposure and combined baseline/intervention/follow-up runs. This is uncontrolled qualitative evidence, not a formal MC pass or evidence of causal improvement. Raw response remains with the owner; no private data exported.

Protocol proposals: distinguish execution, tool acceptance, human authorisation, destination observation and verification as separate fields; define independence by method, source, timestamp, relationship to executing system and criteria; isolate baseline/intervention runs and sequential evidence; label uncalibrated confidence as subjective. Use existing candidate harness and fixture IDs; freeze grading before trials. No normative change ratified.

## PR triage (metadata/body review only)
| PR | Proposed disposition |
| --- | --- |
| #1 | Keep draft; normative review, licensing and actual matched model trials required. |
| #8 | Review privacy checkpoint and historical metadata exposure separately; no automatic merge. |
| #9 | Review candidate evidence gate semantics and CI. |
| #10 | Review heuristic simulator limitations and CI; not a rules-complete result. |
| #30 | Review upkeep regressions, CI and release gate. |
| #31 | Retain until integrated harness #35 verified. |
| #33 | Retain until MVR/Bridge integration #35 verified. |
| #35 | Priority integration review; compare pinned heads and combined CI, then consider promotion to proposal branch. |
| #36 | Review naming changes and companion website dependency. |
| #38 | Review evidence-learning note and reproducible acceptance case. |

No PR closed or merged based on metadata alone. No licensing, history rewrite, binary removal or runtime change authorised by this checkpoint. Check release asset provenance and migration separately. Notion remains operational task authority; no Notion synchronisation claimed.
