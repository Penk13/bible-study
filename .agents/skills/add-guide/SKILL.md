---
name: add-guide
disable-model-invocation: true
description: Create or resume BibleStudy review guide pages (Life-Study or CWWN) with a plan-first handoff file.
---

# Add Study Guide Pages

Create or continue review guide pages in `BibleStudy` while keeping every batch resumable across agents via `plans/<slug>.md`.

## Step 1: Resolve target and check plan state

1. Parse the user's argument into `<collection>`, canonical `<slug>`, and optional `<range>` (e.g. `cwwn vol 2` → `cwwn-set-1-vol-02`; `life studies genesis 1-10` → `life-study-of-genesis`, range `001–010`). Check existing root folders, `PLAN-CWWN.md`, and `plans/` to match existing naming.
2. Check whether `plans/<slug>.md` exists:
   - **Missing plan (Plan-First Gate):** Run **Step 2**, then stop and present the plan to the user for approval before writing any HTML.
   - **Existing plan:** Read `plans/<slug>.md`, select the next `pending` batch (the requested `<range>`, or up to the plan's `Batch size`), and continue straight to **Step 3**.

**Done when:** The canonical `<slug>`, branch (plan creation vs. batch execution), and target batch range are known.

## Step 2: Create `plans/<slug>.md` (only when no plan exists)

1. Gather canonical folder/file names and source text in fallback order:
   1. User-provided files, paths, or URLs.
   2. `Penk13/WebToEpub` `results/<slug>/` (GitHub or local path if provided; `.epub` filenames define exact `<NNN>-<Title>.html` filenames and order).
   3. `bibleread.online` book or volume page.
   If neither WebToEpub nor `bibleread.online` is reachable and no local source was supplied, stop and ask the user for the source before finalizing the manifest.
2. Read [`references/plan-template.md`](references/plan-template.md) and write `plans/<slug>.md`:
   - Set **Batch size** to `10` by default, or the full item count when `<= 15`.
   - Populate the complete **Manifest & Progress** table with every item set to `pending`.
   - Set **Status** to `pending-approval`.
3. Present a concise summary of `plans/<slug>.md` (folder, template, item count, source, first batch) and ask the user to confirm before creating HTML pages.

**Done when:** `plans/<slug>.md` exists with a full manifest and zero HTML files have been modified.

## Step 3: Load repo templates and prepare the book folder

1. Read `TEMPLATE.md` and the collection template (`TEMPLATE-LIFE-STUDY.md` or `TEMPLATE-CWWN.md`). Follow every component, writing, and `verses-stream` rule directly from those files.
2. If `<slug>/` does not exist yet:
   - Create `<slug>/index.html` matching existing collection conventions (see `TEMPLATE-CWWN.md` or `life-study-of-deuteronomy/index.html`).
   - Add the new `<slug>/index.html` row to the matching `.toc-group` in root `index.html`.
3. Extract the original text and exact citation sequence for every item in the active batch from the plan's source.

**Done when:** Templates are loaded, `<slug>/index.html` and root `index.html` have the book entry, and batch source text is ready.

## Step 4: Update `shared/verses.js` (NKJV + TB2)

1. Collect every Scripture reference cited in the batch (both inline `.verse-ref` buttons and `verses-stream` `<li data-ref="...">`), normalized per `TEMPLATE.md` (single chapter max, hyphenated ranges, full English book names, exact order including repeats).
2. Search `shared/verses.js` for each key first so existing entries stay untouched and unique.
3. For each missing key, look up and verify exact **NKJV** (`text`) and Indonesian **TB2** (`tb2`) wording from reliable Bible sources, then insert in Bible order under the book's `// --- Book ---` comment.
4. When either NKJV or TB2 wording cannot be verified from a source, record the reference under `## Unresolved / Follow-ups` in `plans/<slug>.md` and report it instead of guessing wording from memory.

**Done when:** Every `data-ref` used in the batch exists once in `shared/verses.js` (or is explicitly flagged as unresolved).

## Step 5: Write batch HTML and wire navigation

1. Write each `<slug>/<NNN>-<Title>.html` in the batch conforming to `TEMPLATE.md` and the collection template.
2. Update `<nav class="pager">` links:
   - Add `.next` to the immediately preceding page (if one exists) and link `.prev`/`.next` across all pages in the batch.
   - Omit `.prev` on `001` and `.next` on the latest page (omit `.pager` entirely while a folder has only one page).
3. Add each new page to `#filter-list` in `<slug>/index.html` and update the total count (`N messages` / `N chapters`) in root `index.html`.

**Done when:** Every page in the batch, book `index.html`, root `index.html`, and adjacent pagers are updated.

## Step 6: Verify build and update plan handoff

1. Run `python build_index.py` from the repository root and resolve every error until it exits `0`.
2. Update `plans/<slug>.md`:
   - Set **Status** to `in-progress` (or `complete` when every manifest row is `done`).
   - Update each batch row's `Status` to `done` (or `blocked` with a note).
   - Refresh `## Handoff Notes` with the last completed item, next pending batch, and latest `python build_index.py` result.
3. Leave git staging and committing to the user. Report changed files, any unresolved/blocked items, remaining work, and a suggested commit message (e.g. `feat: add <Book> NNN-NNN study guides`).

**Done when:** `python build_index.py` passes cleanly, `plans/<slug>.md` reflects the exact current state, and the handoff summary is reported.
