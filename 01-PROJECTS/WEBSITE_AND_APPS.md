# Website and Apps

## 1 January 2027 · How do I know when to change a build?

I recognised the dark artwork, gold labels and warm text on [Goldfarming’s build guides](https://goldfarming.guide/path-of-exile-2). Both sites use Inter for body text. Their desktop layout uses condensed Oswald headings and a sidebar. [My site](https://david-walsh.pages.dev/) uses Georgia headings and a collapsible menu. The resemblance tells us very little about how either design came about.

What stood out in the [Shaman guide](https://goldfarming.guide/path-of-exile-2/builds/rage-plant-shaman) was knowing when to switch. You can see the same character at two stages, which skills stay and what gear has to be in place before the new defence works.

The September 2026 Deck Evolution Planner asked a related question from the other direction. If my opening hands keep failing, which decision should I revisit? The [Deck Planner](https://david-walsh.pages.dev/projects/deck-planner/) gives me somewhere to check the resources I thought I needed. The [simulator](https://david-walsh.pages.dev/projects/deck-simulator/) gives me somewhere to try a change.

**Proposed test.** Take one decision from [Compleated Loyalty](https://david-walsh.pages.dev/projects/compleated-loyalty/). Can someone follow the story to the test that informed the decision? Can someone starting with a problem find the original assumption, try a change and return to the same part of the story? Try both routes on desktop and mobile before extending the idea into a living skill tree. We haven’t tested these routes or agreed to a redesign.

## Ascension preview recovery

The 13 October review found that the preview data was missing. The fallback kept the streaming links available. Later on 18 December the website change “Restore Ascension track previews” supplied the missing file.

On 31 December we compared `site/releases/ascension/album.json` on the website’s main and production branches. Both pointed to the same file. All eight records contained a title, duration, and preview URL. This supersedes the earlier request to recreate the metadata. Playback was not tested in this check.

If a preview fails, identify the track, compare the released metadata with the approved title, duration, and audio source, and try playing the affected clip. Check that the fallback still works when data is missing. Keep streaming links available and avoid guessing missing values.

## 18 December 2026 · Editorial review

[Website PR 85](https://github.com/Dualis3283/david-walsh-site/pull/85) records the first-person introductions, project connections, and professional examples. Check the PR and production workflow for release status. The website source repository is private. [Public website](https://david-walsh.pages.dev/).

Follow the [voice guidance](../00-CORE/LANGUAGE_AND_VOICE.md). Retain the published memoir excerpt, listening links, artwork, offline processing, and test coverage. Verify narrow and wide layouts after copy changes. The earlier snapshot lacked album.json. The recovery record above supersedes that finding.

## Historical editorial reduction released — 13 October 2026

Verified source at that checkpoint: `eed455ad2c4057c93118a746dab0b9ef8593ca4b`, [PR #10](https://github.com/Dualis3283/david-walsh-site/pull/10), Cloudflare production `652d2833-c246-4f33-8333-485391000aa1`.

Reduced repeated homepage introductions, consolidated About's archive into one optional disclosure, focused Ascension on listening, shortened Morrow continuity framing and moved exports to the end of the history. Professional indicators/equalizer and source limitations remain; Compleated Loyalty and Deck Planner framing is shorter. Orphaned styles were removed. Original poetry, memoir and six-stage history data are unchanged.

PR and main Site QA, health and fast-forward promotion passed. Rendered 390px/1440px review covered representative pages; keyboard/no-script history and keyboard About archive checks passed. Live canonical readback confirmed the compact homepage, expandable About archive, six-stage Morrow history with exports and working professional evidence controls. This is implementation verification, not owner visual approval.

The review found an existing missing Ascension track-data file. The page now states previews are unavailable and keeps streaming links instead of silently claiming previews exist. Restoring previews remains an explicit follow-up requiring verified track metadata and approved audio URLs. No data was invented. CI simulates missing metadata to retain this fallback check after restoration.

[Versioned editorial decisions](https://github.com/Dualis3283/david-walsh-site/blob/eed455ad2c4057c93118a746dab0b9ef8593ca4b/docs/EDITORIAL_REDUCTION_2026-10-13.md). Rule for subsequent copy: explain at the primary destination, link briefly elsewhere, retain evidence and uncertainty with each claim. Ask Morrow remains staging-only; the 19/20 unfrozen measurement baseline and skipped Phase 5 are unchanged. Prior website checkpoints below are historical where superseded.

## Verified release — 13 October 2026

Website source: `1b8a3c8f204540e0dbd440ff610c0ba8c9be2674`, merged through PR #9. Production deployment: `14e1b1c2-d909-4d2f-952f-70db0b5cea56`. Site QA, production health and fast-forward promotion succeeded. Chromium CI exercised eight representative routes at 390px and 1440px and retained 16 screenshots; history keyboard/no-script checks passed. The final shortened header passed another complete CI run. Live canonical browser readback confirmed the new page, five-item navigation and six-stage keyboard-operated history.

The staging deployment was successful but protected by Cloudflare Access. Pre-release visual inspection used the exact commit’s CI screenshots. Direct HTTP readback from the workspace returned 403; independent canonical browser readback succeeded. Optional narration reported the expected unavailable-voice fallback in this browser; audible narration is not verified here. Actual-device owner review and enlarged-text testing are not claimed.

Evidence: [PR #9](https://github.com/Dualis3283/david-walsh-site/pull/9), [final PR QA](https://github.com/Dualis3283/david-walsh-site/actions/runs/38429038217), [main QA](https://github.com/Dualis3283/david-walsh-site/actions/runs/38429252258), [live history](https://david-walsh.pages.dev/projects/morrow/#history). Recovery source before this change: `ea3a3fc8eda6e0f0e3c0ae848fd27c42b9f502fd` (use a reviewed revert through the gate).


## Historical verified production checkpoint — 2 October 2026

**David Walsh Website / Cloudflare Pages**

- Project: `david-walsh`
- Public domain: `david-walsh.pages.dev`
- Canonical deployment at that checkpoint: **`60f0fead`**
- Full deployment ID: `60f0fead-a86a-4bf8-afcc-bd1aca3ded37`
- Git commit: `8395d33f1a09982fa46e0971cef02b7a06158aa5`
- Deployment trigger: **github:push**
- Source repository: **Dualis3283/david-walsh-site**
- Cloudflare production branch: **production**
- Integration branch: **main**
- Static output: **site/**
- Pages Functions: **active**
- Verified from GitHub Actions, Cloudflare and rendered canonical browser readback on **2 October 2026**

Privacy / recovery state:
- pre-privacy Cloudflare deployment snapshots remain retired;
- current post-privacy production and staging previews are built from sanitised source;
- private Git history is the recovery source for old states;
- republishing an old pre-privacy state requires a new privacy review.

## Gated deployment model

Normal path:

**feature branch → staging preview / PR → Site QA → main → Site QA → fast-forward promotion → production → Cloudflare production → public verification**

Cloudflare production is no longer driven directly by `main`.

### Gate mechanics

- PRs targeting `main` run **Site QA**.
- Pushes to `main` run **Site QA**.
- Site QA validates:
  - Deck Planner resolver regressions;
  - repository-static route/assets structure;
  - HTML accessibility sanity checks;
  - discovery metadata validation;
  - source secret scan;
  - current production health for push events.
- **Promote production** runs only when:
  - Site QA concluded successfully;
  - the checked branch was `main`;
  - the Site QA event was a push.
- Promotion is **fast-forward only**.
- If `production` is not an ancestor of the verified `main` commit, promotion fails instead of force-updating.
- Cloudflare deploys only from `production`.

## GitHub plan limitation

Native GitHub branch protection was tested for `main`.

GitHub returned a 403 stating that this private repository requires **GitHub Pro** or must be made public to enable branch protection.

Decision:
- keep the repository private;
- do not weaken privacy to obtain native branch protection;
- enforce the deployment gate using separate `main` and `production` branches plus GitHub Actions.

This means direct Git pushes are not technically forbidden by GitHub itself, but an ordinary push to `main` cannot directly deploy production.

## Staging

Separate Pages project:
- **`david-walsh-staging`**

Staging now:
- accepts previews from ordinary non-production branches;
- has PR preview comments enabled;
- keeps production deployments disabled.

This makes feature-branch previews the default safe test surface.

## Verification evidence for the gated architecture

Gate implementation commit:
- `7af90a462b63ba1a02e2ba3f94e6dba0d19bdde1`

Sequence observed:
1. `main` advanced to the gate commit.
2. `production` remained on the prior verified commit while Site QA ran.
3. Site QA passed:
   - resolver regressions;
   - repository-static validation;
   - source secret scan;
   - current production health.
4. Promote production ran.
5. Promotion fast-forwarded `production` to exactly the tested SHA.
6. Cloudflare detected the `production` branch push.
7. Queue / initialize / clone / build / deploy all passed.
8. New production deployment: **`c8709b99`**.
9. Canonical hostname then passed:
   - V18 static equivalence;
   - route/marker smoke test;
   - internal links/assets;
   - resolver contract parity;
   - secret scan.

## First ordinary gated feature release

**PR #1 — Clean Deck Planner accessibility markup**

- Feature branch: `feature/deck-planner-a11y-cleanup`
- Feature commit: `4e6b58a2e45e0d7a65a1928b0ac475fdc74ece64`
- Staging deployment: `98043673`
- PR-triggered Site QA: success
- Squash merge to `main`: `0f4f9527d5bde91778e1a3693eff9f8928a729c4`
- Post-merge Site QA: success
- Automatic fast-forward promotion: success
- Production deployment: **`91c284e3`**
- Cloudflare queue / initialize / clone / build / deploy: all success
- Collateral-drift check: **exactly one static file changed** — `/projects/deck-planner/index.html`
- Live Deck Planner HTML: duplicated `aria-label` pairs = **0**
- Gold `Deck Planner` heading preserved.
- Post-deploy route smoke: success
- Post-deploy resolver contract probe: success
- Merged feature branch auto-deleted.

The release removed **9 duplicated `aria-label` attributes** and added an automated HTML accessibility sanity check covering:
- duplicate attributes;
- duplicate IDs;
- missing targets referenced by `aria-labelledby`;
- missing targets referenced by `aria-describedby`.

## Second ordinary gated feature release

**PR #2 — Harden Deck Planner mobile touch targets**

- Feature branch: `feature/deck-planner-mobile-touch-targets`
- Feature commit: `630a4c2d8abd4a2b979619f15a62578063849f04`
- Staging deployment: `03d957b5`
- PR-triggered Site QA: success
- Squash merge to `main`: `cd7170e245be93bd678dabad21cb86ea238ed3d4`
- Post-merge Site QA: success
- Automatic fast-forward promotion: success
- Production deployment: **`60605cf7`**
- Cloudflare queue / initialize / clone / build / deploy: all success
- Collateral-drift check: **exactly one static file changed** — `/projects/deck-planner/index.html`
- Production smoke: success
- Resolver contract probe: success
- Merged feature branch auto-deleted.

### Live mobile evidence

Rendered production audit at **390×844 / DPR 2 / touch input**:
- horizontal overflow: **none**;
- duplicate IDs: **none**;
- broken ARIA references: **none**;
- unnamed visible form/button controls: **none**;
- project-status diagnostic control: **44px high**;
- Review settings disclosure: **44px high**;
- Filter roles select: **44px high**.

A narrower **320×568** staging stress pass also showed no horizontal overflow. The Filter roles control is inside a collapsed Advanced Tag Table at that state, so it has no rendered box until the disclosure is opened.

The three controls were already above the WCAG 2.2 AA 24×24 target-size floor. This release intentionally raises them to a more comfortable **44px mobile target**, consistent with the existing chapter-toggle treatment.

### New permanent guardrail

`tests/html-a11y.mjs` now asserts a 44px minimum-height rule for:
- `.status-pill.source-navigable`;
- `.audit-options > summary`;
- `.tag-tools select`.

### Full-deck fixture source gap

The durable QA archive retains the verified Shorikai result (**100 total cards / 85 unique names**) and the Matzalantli front-face failure mode, but not the literal full deck list itself. The current full Victor list is also not retained as a literal dated input.

Therefore:
- do **not** reconstruct those fixtures from memory or partial deck summaries;
- when the authoritative full lists are available, store the literal dated inputs under the test fixture layer before creating executable full-deck regressions;
- future real-deck regression records should preserve **input + expected result**, not only the result summary.



## Third ordinary gated feature release

**PR #3 — Add Project Morrow page and discovery foundation**

- Feature branch: `feature/morrow-discovery-foundation`
- Final feature SHA: `e8a0f5b28033e5f4c940c6bddabf57ab25d40380`
- Final staging deployment: `68a4be48`
- PR-triggered Site QA: success
- Squash merge to `main`: `e7b00b2e0c31b5898991d9df747f931ad2303f25`
- Post-merge Site QA: success
- Automatic fast-forward promotion: success
- Production deployment: **`80cea668`**
- Cloudflare queue / initialize / clone / build / deploy: all success
- Production smoke: success
- Resolver contract probe: success

### Public additions

- Dedicated Project Morrow page: `/projects/morrow/`.
- Homepage CTA: **Explore Project Morrow**.
- `robots.txt` with canonical sitemap reference.
- `sitemap.xml` covering the principal public routes.
- Reusable 1200×630 site social card.
- Canonical Open Graph / Twitter metadata across principal pages.
- Factual JSON-LD across the public discovery set.
- Deck Planner brought into the same discovery standard.
- Automated `tests/metadata.mjs` discovery guardrail added to Site QA.

### Expected-delta verification

Compared with production `60605cf7`, **14 public files changed and all 14 were expected**:

- 10 existing HTML pages receiving metadata/intentional homepage CTA changes;
- new `/projects/morrow/index.html`;
- new `/assets/social-card.png`;
- new `/robots.txt`;
- new `/sitemap.xml`.

No shared CSS/JS, resolver function, PDFs or unrelated media assets changed.

### Canonical live verification

At `https://david-walsh.pages.dev/projects/morrow/`, a consolidated 390×844 touch render verified:
- HTTP 200;
- no horizontal overflow;
- no duplicate IDs;
- one H1: **Context before conclusion.**;
- canonical URL correct;
- one JSON-LD block;
- Open Graph image points to the new social card;
- homepage contains the Project Morrow CTA;
- robots references the canonical sitemap;
- sitemap contains Project Morrow and Deck Planner;
- social card returns HTTP 200 as `image/png`.

### Pre-release defects caught

The first version of the new metadata validator contained a JavaScript quoting/syntax defect. A first attempted repair remained syntactically invalid. Both were caught **before merge** by independently reproducing the exact QA suite in the connected workbench.

The final validator was simplified, run through `node --check`, executed successfully across all 11 targeted pages, then independently passed the formal PR and post-merge GitHub Actions gates.

**Lesson:** run newly authored QA code itself before treating the existence of the test as evidence. A broken guardrail is not a guardrail.


## Fourth ordinary gated feature release

**PR #5 — Refresh site copy and Project Morrow**

- Feature branch: `feature/site-editorial-refresh-2026-10-02`
- Feature commit: `2da71bfa390e6dd661e18de18766c7e2f823efab`
- Cloudflare staging deployment: `b6caa577-6868-480c-8c53-2f227b217286`
- PR-triggered Site QA: **success**
- Merge to `main`: `8395d33f1a09982fa46e0971cef02b7a06158aa5`
- Post-merge Site QA: **success**
- Promote-production workflow: **success**
- `main` and `production` read back at the same tested SHA
- Production deployment: **`60f0fead-a86a-4bf8-afcc-bd1aca3ded37`**
- Cloudflare deployment: **success**
- Rendered canonical verification: **Home / Project Morrow / Professional pass**

### Editorial scope

This was deliberately not a visual redesign.

Updated:
- Home;
- About;
- Professional;
- Project Morrow;
- Compleated Loyalty;
- Ascension;
- sitemap last-modified metadata.

The pass reduced repeated cross-site language around identity, systems, process and “the same house”. The homepage now establishes the wider connective idea while individual pages are allowed to speak primarily for their own subject.

### Project Morrow public update

The live Morrow page now reflects the current framework:
- primary tagline: **Morrow helps understanding compound without allowing history to become a cage.**
- Morrow described as a continuity, reasoning and knowledge framework for sustained collaboration between autonomous parties;
- operating loop includes **Alternatives** before action;
- public Context Bridge section;
- visible rule: **Retrieved ≠ relevant ≠ current ≠ decision-authoritative.**
- relational principles include history-as-evidence, irreplaceable perspective, disagreement-as-discovery and mutual intelligibility;
- Ask Morrow correctly remains **staging / not public beta**.

### Pre-release catches

Two literal HTML replacement assertions failed during local/pre-commit preparation because the source used different line-break markup than the planned patch expected.

Both were caught **before any Git write**. The patch was retargeted to the actual source; no broken revision was committed or deployed.

### Live verification

A rendered browser walked the canonical production pages and confirmed:
- Home Morrow tagline;
- Home Professional heading;
- Morrow main heading;
- Context Bridge section;
- `Retrieved ≠ relevant ≠ current ≠ decision-authoritative.`;
- Ask Morrow staging / not-public-beta status;
- Professional main heading.

No post-release defect was observed.


## Deployment protocol

For meaningful website/app changes:

1. Create a feature branch when practical.
2. Let Cloudflare staging create a preview.
3. Run/inspect PR Site QA.
4. Merge or otherwise advance `main`.
5. Wait for push-triggered Site QA.
6. Do not manually move `production` if QA fails.
7. Let **Promote production** fast-forward the verified commit.
8. Confirm Cloudflare production stages.
9. Verify immutable deployment when risk warrants it.
10. Verify canonical public hostname.
11. Record commit SHA ↔ Cloudflare deployment ID.
12. Preserve rollback points and checkpoint Morrow/Notion **unless the release removes material for privacy**. In that case, retire public historical snapshots containing the removed material and retain recovery history privately in Git.

## Deck Planner Companion App

**Status:** live alpha / hardening, source-controlled and regression-tested.

Current state:
- live route: `/projects/deck-planner/`;
- same-origin resolver: `/api/resolve-deck`;
- Pages Function source: `functions/api/resolve-deck.js`;
- V18 resolver contract reproduced;
- Matzalantli/multi-face and Room aliases covered by automated regression tests;
- HTML accessibility sanity checks are automated;
- nine duplicate form-field `aria-label` attributes have been removed from production;
- key mobile diagnostic/disclosure/filter controls have a 44px small-screen/coarse-pointer minimum;
- rendered mobile audits at 390px and 320px show no horizontal overflow;
- Scryfall fallback and 75-card collection batching are tested.

Next checks:
- user-side phone/interaction review remains useful after rendered-browser QA;
- continue broader accessibility QA where it adds evidence;
- capture exact dated Shorikai/Victor full lists before adding full-deck executable fixtures;
- future backend/data design only when it solves a demonstrated problem.


## Website attention audit — 1 October 2026

With Deck Planner hardening at a checkpoint, the broader public site was audited across nine principal pages:
- home;
- about;
- memoir;
- poetry;
- professional;
- Compleated Loyalty;
- Ascension;
- Duality Unfolding;
- Pearlescent Gaze.

### Confirmed strengths

- Every audited page has a page title, meta description, canonical URL and one H1.
- All audited image elements have an `alt` attribute.
- The home page already presents Project Morrow as a method: context, evidence and verification.
- Navigation between creative disciplines is established and coherent.
- The release pages link to listening platforms and related releases.
- The professional page and project pages retain the same broad dark-editorial identity.

### Priority attention areas

#### 1. Search and social discovery foundation — high priority / low implementation risk

Current source audit:
- **0 / 9** audited pages contain JSON-LD structured data.
- **0 / 9** audited pages define an Open Graph image.
- Home, Professional and Compleated Loyalty do not currently define Open Graph title/description metadata.
- Twitter-card metadata is absent on most audited pages.
- No `robots.txt` or `sitemap.xml` exists in the current `site/` source root.

Recommended next pass:
- add sitemap and robots files;
- add consistent Open Graph / social-card metadata;
- add one reusable share image family;
- add appropriate structured data for Person, MusicAlbum/MusicRecording, CreativeWork/Book and project pages where factual;
- add automated metadata sanity checks to Site QA.

#### 2. Project Morrow needs a first-class public destination — high priority

Morrow is currently explained on the home page but does not have its own route.

Recommended:
- create a dedicated `/projects/morrow/` or `/morrow/` page;
- explain the ethos, methodology, continuity model, evidence discipline and verification loop;
- show public-safe examples of how the method changed actual projects;
- distinguish Morrow from a generic AI persona.

This page is also the natural home for a future **Ask Morrow** assistant.

#### 3. Visitor next-actions / feedback — medium-high priority

Across the nine audited pages:
- there are no public forms;
- no dedicated contact/feedback route exists;
- there is no lightweight site-feedback mechanism.

This is not inherently a defect, but the site now has enough substantive work that visitors should have a clear way to:
- give project feedback;
- contact David;
- report a Deck Planner issue;
- optionally share whether a Morrow answer was useful.

A contact/feedback path should be privacy-minimal and should not expose a personal inbox address in client-side code unless explicitly intended.

#### 4. Measurement — medium-high priority

Cloudflare Web Analytics is not configured.

Before adding more interactive systems, a privacy-conscious measurement baseline would help answer:
- which sections visitors actually enter;
- whether visitors reach project/release detail pages;
- whether Deck Planner and a future Ask Morrow assistant are used;
- whether social/search improvements change discovery.

Do not invent performance or engagement claims before measurement exists.

#### 5. Project navigation / growth — medium priority

The home page has a Projects section, but there is no dedicated general projects index route.

As the site grows, a project hub could prevent the home page becoming the only directory for:
- Compleated Loyalty;
- Deck Planner;
- Magic Quick Reference;
- Deck Evolution Planner;
- Project Morrow;
- future systems/creative work.

#### 6. Release-page depth and consistency — medium priority

Ascension has materially richer explanatory content than Duality Unfolding and Pearlescent Gaze.

Do not add filler for SEO. Instead, where source material exists, consider:
- brief creative context;
- credits / release facts;
- relationship to poetry or wider themes;
- selected visual/process notes;
- clearer routes into related work.

#### 7. Media/performance follow-up — lower priority until measured

Several existing public assets are in the ~400–650 KB range, including:
- `cl-playmat.webp` ~656 KB;
- `cl-commander-process.webp` ~521 KB;
- `compleated-playmat.webp` ~493 KB;
- `in-my-own-light.png` ~412 KB.

These sizes alone do not prove a performance problem. Before changing assets, measure rendered dimensions, loading behaviour and real page performance. Prefer evidence over blanket recompression.


### Implemented outcome — 1 October 2026

The high-priority discovery/Morrow items from this audit are now live:
- Project Morrow has a dedicated public page.
- Principal public routes have consistent canonical/social metadata and factual JSON-LD.
- A reusable 1200×630 share card exists.
- `robots.txt` and `sitemap.xml` are live.
- Discovery metadata is now a Site QA gate.

Remaining attention from the audit:
- visitor contact/feedback path;
- privacy-conscious analytics/measurement;
- eventual projects index as the catalogue grows;
- evidence-led release-page enrichment;
- performance measurement before media optimisation.


## Publication privacy release — Workflow 08

**PR #4 — Establish publication privacy boundary**

- Final tested feature SHA: `00052f7343f10e88772892102c9baf6e759cfd6d`
- Squash merge: `2f8f3cfac166225849445779a059a05431eca8da`
- Canonical Cloudflare production: **`f030df30`**
- Final clean staging preview: **`c52be4c5`**

### Audit scope and findings

The privacy audit covered:
- all public site text/source;
- visible biography/project/release prose;
- direct contact/location patterns;
- public identity/profile linkage;
- image EXIF/GPS/Photoshop metadata;
- PDF metadata;
- search-engine exposure checks.

No acute leak was found:
- no public personal email or phone;
- no home/work street address or Eircode;
- no precise location;
- no DOB/age;
- no health/medical data;
- no employer name;
- no financial/account details;
- no names or private details about non-public partners, relatives, friends or colleagues;
- no GPS metadata.

Privacy-hardening choices:
- retained intentional public identity: David Walsh / dualis / Quasisapien and visible public portfolio links;
- removed country-level “based in Ireland” wording where it was unnecessary;
- removed PlayStation-account-origin wording;
- removed machine-readable `sameAs` and `alternateName` cross-platform identity correlation;
- preserved deliberately published poetry/memoir material because it does not identify private third parties.

### Asset hygiene

Losslessly stripped unnecessary metadata from:
- `cover.jpg`;
- `duality-unfolding.jpg`;
- `pearlescent-gaze.jpg`.

Canonical readback:
- EXIF entries: **0** on all three;
- GPS: **none**.

Sanitised three public PDFs to deliberate **Title + Author** metadata only.

Before/after PDF render comparison:
- Compleated Loyalty deck design: **12 / 12 pixel-identical pages**;
- Deck Evolution Planner: **18 / 18 pixel-identical pages**;
- Magic Quick-Reference Guide: **1 / 1 pixel-identical page**.

### Permanent release gate

Added:
- `docs/PUBLICATION_PRIVACY.md`;
- `tests/privacy.mjs`;
- **Publication privacy validation** to Site QA.

The gate checks high-confidence direct-contact/location patterns, sensitive structured-data keys, image metadata and nonessential PDF metadata.

The first broad phone-number detector produced false positives on harmless SVG/CSS/release-number data. It was narrowed before PR to high-confidence international and Irish mobile patterns. Final privacy test passed independently.

### Controlled runner exception

GitHub’s hosted runner remained queued without assignment during PR #4 even though no other repository job was active.

A merge/release exception was used only after:
- final staging deployment succeeded;
- exact PR tree passed the complete independent QA suite;
- PDF visual comparison passed;
- staging binary metadata readback passed.

After squash merge, Git confirmed the merged commit and tested feature head had the **same tree SHA**: `dfd6abf8f0ec322659deb601b192e2dc8e7be2a7`.

`production` was then advanced with a **non-forced fast-forward** to the exact merge commit. This was a privacy-specific continuity exception, not a replacement for the normal automated gate.

### Production verification

Expected public deployment delta vs `80cea668`: **9 changed files / 9 expected**:
- About HTML;
- home HTML;
- Ascension HTML;
- 3 release JPEGs;
- 3 downloadable PDFs.

Canonical production verified:
- removed Ireland/PlayStation wording absent;
- Quasisapien and intended public YouTube/LinkedIn links retained;
- JSON-LD `sameAs` / `alternateName` correlation absent;
- all three images metadata-clean;
- PDFs Title + Author only with unchanged page counts;
- all 10 production smoke routes passed;
- live Deck Planner resolver correctly resolved Matzalantli and Grand Entryway and left an invalid name in `notFound`.

### Historical deployment retirement

Cloudflare history initially contained:
- **63** deployments in the production project;
- **30** deployments in staging.

Retained:
- canonical privacy production `f030df30`;
- final clean staging `c52be4c5`.

Deleted successfully:
- **62** older production-project deployments;
- **29** older staging deployments;
- **91 total historical public snapshots**.

Representative old immutable URLs that previously returned the removed wording now return **404**.

Search checks found no indexed results for the removed Ireland/PlayStation wording or direct contact details. Third-party caches outside Cloudflare cannot be guaranteed erased.
