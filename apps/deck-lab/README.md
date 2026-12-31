# Morrow Deck Lab

[Browse the public source snapshot](https://github.com/Dualis3283/morrow-knowledge3283/tree/e5a7acb45345e920440db51299acfc4c01087b58/apps/deck-lab) · [Build and test instructions](https://github.com/Dualis3283/morrow-knowledge3283/blob/e5a7acb45345e920440db51299acfc4c01087b58/apps/deck-lab/README.md) · [Release history](https://github.com/Dualis3283/morrow-knowledge3283/tree/e5a7acb45345e920440db51299acfc4c01087b58/apps/deck-lab/docs)

Development continues separately. The Android configuration in this snapshot is 0.1.17. The published downloads below are from 0.1.2. Later fixes in the source may be absent from that build.

[Debug APK](downloads/morrow-deck-lab-debug.apk) · [Source ZIP](downloads/source.zip) · [Playmat preview](downloads/playmat-preview.png) · [Checksums](downloads/SHA256SUMS.txt)

## Saving an import

If I can play a deck immediately, does that mean it’ll be there tomorrow?

A storage write could fail and the import screen would still say the deck was saved. The later success message replaced the warning. [The fix](https://github.com/Dualis3283/morrow-knowledge3283/pull/49) keeps the deck playable, tells the player to copy the list before closing the tab, and lets them retry with the same deck ID.

When testing a save, force a write failure and check the last message the person sees. Retry, reopen the saved data, and check that only one copy exists. The [automated test](https://github.com/Dualis3283/morrow-knowledge3283/blob/e5a7acb45345e920440db51299acfc4c01087b58/apps/deck-lab/tests/import-storage.test.mjs) covers the failure and retry. A real device walkthrough is a separate check.

## When two results look the same

Two tokens can look alike even when only one was created by a token creation effect. Applying the same multiplier to both gives the wrong result. The [0.1.17 notes](https://github.com/Dualis3283/morrow-knowledge3283/blob/e5a7acb45345e920440db51299acfc4c01087b58/apps/deck-lab/docs/RELEASE_0.1.17.md) explain the distinction and what still needs manual handling.

The same question comes up in [Morrow’s other projects](../../02-KNOWLEDGE/CONTEXT_BRIDGE.md#what-have-we-seen-before). What produced the result we’re looking at?

The [original binary review](https://github.com/Dualis3283/morrow-knowledge3283/blob/e5a7acb45345e920440db51299acfc4c01087b58/06-SOURCES/DECK_LAB_BINARY_REVIEW.json) covers the five inspected assets. The [current review record](../../06-SOURCES/DECK_LAB_BINARY_REVIEW.json) covers the three binaries still distributed here.
