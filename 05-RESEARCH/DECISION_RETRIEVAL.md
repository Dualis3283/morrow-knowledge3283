# Can we find the decision as well as the lesson?

31 December 2026 · Exploratory document review

We found the warning about physical proofs three times. We missed the decision to close the design three times too. Someone relying on those results could ask for work we had already finished.

The [October pilot](CONTEXT_BRIDGE_PILOT_01.md) explained why a digital approval cannot establish print quality. The [23 December decision](../01-PROJECTS/COMPLEATED_LOYALTY.md#design-closure--23-december-2026) explained what to do next. The design was closed. Physical feedback would warrant comparing the affected card with the submitted edition.

## What we checked

We searched the same 11 document paths at three revisions. Each question returned up to three passages of 600 UTF-16 units, starting every 400 units. We ranked by distinct matching terms, breaking ties in file and passage order. We read the source records separately to judge whether the retrieved text supported the decision and its limits. A missing condition counted as partial.

| Revision | Complete after one passage | Complete after three |
| --- | --- | --- |
| [Original](https://github.com/Dualis3283/morrow-knowledge3283/tree/2115e9d02be17f5e167f5d80a8507ad53462b6ac) | 5/12 | 9/12 |
| [Condensed](https://github.com/Dualis3283/morrow-knowledge3283/tree/afc718a5f874971a19d7096cf52c6d2bc5f5604b) | 6/12 | 10/12 |
| [Restored](https://github.com/Dualis3283/morrow-knowledge3283/tree/0b58a146db1f2e5ec5b4fdcc3db18fcab1e8e40f) | 7/12 | 11/12 |

The first 12 questions in the script were scored manually. The condensed register made the workflow selection rule easier to find. The restored index helped with measuring hidden controls and distinguishing safety checks from model calls. We kept Ascension and Deck Lab separate because the sampled records differed across revisions.

## Repeat the second check

From the repository root with Node.js and the restored commit in local Git history, run `node 05-RESEARCH/decision_retrieval.cjs`. The [script](decision_retrieval.cjs) reads the pinned files without changing the checkout. It exercises the second comparison only.

For a named project we retained the first two passages and replaced the third with evidence selected by hand. This recovered the missing decision in question 10. The other eleven original results stayed unchanged. Across 11 overlapping named questions, expected phrases appeared in seven sets before selection and all eleven afterwards. The two counts measure different things. A phrase match can coexist with contradictory evidence.

An early attempt carried approval from one deck to another. The replay has no memory of the previous question. For questions 16 and 17 it separately tries a confirmed project. Question 16 still misses the decision without that information. Questions 25 and 26 can return unrelated material even when the script assigns no project. A title in a comparison can also mislead the matcher.

We knew the records when writing the questions and selecting the passages. This exercise cannot establish independent retrieval, model performance, reduced repetition or token savings. The script is a historical test fixture. It does not choose which project should govern a live answer.

## What to test next

A qualitative review of selected July–December conversations suggested a further question. Can a short answer preserve the same decision, uncertainty and conditions for action as a detailed explanation? See the [worked example](../02-KNOWLEDGE/CONTEXT_BRIDGE.md#what-changes-when-the-answer-is-shorter).

1. Privately reconstruct one question per month. Freeze what was available when it was asked. Keep later corrections for reviewers and flag any missing history.
2. Agree on the answer key, exclusions and scoring before generating answers. Check intent, evidence, scope, repeated requests, reopened work, independent judgement, justified extrapolation, agreement between lengths and actual token use.
3. If feasible, expand to ten questions per month. Compare essential task information alone, relevant history added, and history with an explicit check for the latest applicable decision at that date. Request a brief and an expanded answer under each condition. That would give 360 responses across 60 questions per model.

This is a proposal. No live trials ran. Resolve the [existing evaluation prerequisites](../03-WORKING_STATE/TASK_REGISTER.md) before running it. Core remains a draft.
