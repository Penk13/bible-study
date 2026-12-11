# Plan: Add Collected Works of Watchman Nee (CWWN)

The site grows from a Life-Study-only site into a home for several collections. CWWN (Set 1) is the second collection.

Status: vols 1, 4 and 5 complete; next: vol 2, 3, 12–14. Source confirmed (see [Source & volumes](#source--volumes)).

## Decisions

| # | Topic | Decision |
|---|-------|----------|
| Q1 | Site identity | Umbrella name **"Ministry Review Guides"**. Keep the Worker name and URL `bible-study`. |
| Q2 | Root portal | **Grouped sections** on one page with one search box. Switch to a collection landing page if CWWN grows past ~15 volumes. |
| Q3 | URLs and folders | **Flat**, matching WebToEpub `results/`: `cwwn-set-1-vol-01/001-Preface.html`. Existing URLs stay the same and `build_index.py` needs no changes. |
| Q4 | Page template | **Separate CWWN template**. |
| Q5 | Volume display name | **"Vol. 1 · Title"**, confirmed from `Penk13/WebToEpub` `results/`. Breadcrumb `CWWN / Vol. 1`. |
| Q6 | Front matter | **Every file gets a page** (prefaces, appendices). Short items get a one-card page. |
| Q7 | Template files | `TEMPLATE.md` becomes the shared guide. Add `TEMPLATE-LIFE-STUDY.md` and `TEMPLATE-CWWN.md` for the page outlines. |
| Q8 | CWWN page outline | **Outline-led** (see [CWWN page outline](#cwwn-page-outline)). |
| Q9 | Scripture list | **Same strict rules** as Life-Study: keep repeats, split lists, one chapter per row. |
| Q10 | Number shown | **File number** (`Vol. 12 · 006`). The book's own part and chapter labels can go in the dek. |
| Q11 | Sub-books in a volume | **Flat list**, like Life-Study. |
| Q12 | Visual accent | **Same look** for both collections. |
| Q13 | Reflection angles | **CWWN set**: Diagnose, Distinguish, Practice, Warning. |
| Q14 | Reflection heading | **"Examine and practice"**. |
| Q15 | Source credit | Credit [bibleread.online](https://bibleread.online/all-books-by-Watchman-Nee-and-Witness-Lee/) at root and volume level, one source link on each volume index (using `Penk13/WebToEpub` `results/` when `bibleread.online` cannot be opened). |
| Q16 | First content | Set up the structure, then **vol 1** chapter by chapter. |
| Q17 | Commits | **Two commits on `main`**: refactor first, then CWWN content. |
| Q18 | Collection blurbs | "Life-Study of the Bible · Witness Lee" and "Collected Works of Watchman Nee · Set 1". Counts on each row. |

## Structure

```text
BibleStudy/
├── index.html                     # Grouped: Life-Study + CWWN, one search box
├── TEMPLATE.md                    # Shared: components, verses.js, writing rules
├── TEMPLATE-LIFE-STUDY.md         # Life-Study page outline (unchanged)
├── TEMPLATE-CWWN.md               # CWWN page outline
├── shared/
│   └── index-filter.js            # Filters several lists, hides empty group headings
├── life-study-of-exodus/          # Unchanged
├── life-study-of-romans/          # Unchanged
├── life-study-of-hebrews/         # Unchanged
└── cwwn-set-1-vol-01/             # Matches WebToEpub results/cwwn-set-1-vol-01
    ├── index.html                 # Flat chapter list + source link
    └── 001-A-short-introduction-in-memory-of-Brother-Watchman-Nee.html
```

WebToEpub has these CWWN volumes so far: vol 01, 02, 03, 12, 13, 14.

## Root portal (grouped sections)

```text
Ministry Review Guides
[ Search books ]

Life-Study of the Bible · Witness Lee
  Exodus                                    50 messages
  Romans                                    69 messages
  Hebrews                                   69 messages

Collected Works of Watchman Nee · Set 1
  Vol. 1 · The Christian Life and Warfare    23 chapters
```

`index-filter.js` currently filters only one `#filter-list`. Change it to filter every list on the page and hide a group heading when none of its items match.

## CWWN page outline

```text
bar               CWWN / Vol. N                            NNN
page-head         eyebrow (Vol. N · NNN) · h1 · dek · key verses (optional)
outline           Chapter outline (I, II, III)
recap             Rapid recall, 3–5 bullets
section × 2–6     h2 · p · one component
reflect           "Examine and practice", 3–5 questions
verses-stream     Scriptures in chapter order (same strict rules)
pager             ← Previous      Next →
```

Reflection angles:

1. **Diagnose**: where am I in this?
2. **Distinguish**: spirit vs soul, life vs work, and similar pairs.
3. **Practice**: what to do.
4. **Warning**: a common pitfall.

Differences from Life-Study:

- Key verses are optional, because many chapters have no Scripture Reading line.
- New chapter-outline block. If it needs a new class, add it to `shared/styles.css` and document it in `TEMPLATE.md`.
- Up to 6 sections, for long doctrinal chapters.
- The Scripture list is titled "Scriptures in Chapter Order". Without a Scripture Reading line, it starts at the first citation.

## Rollout

### Commit 1: refactor (no CWWN content)

1. Rename the site to "Ministry Review Guides": root `<title>`, eyebrow and dek, the `shared/styles.css` header comment, README.
2. Change the root `index.html` to grouped sections (Life-Study group only for now, or with the CWWN heading ready).
3. Update `shared/index-filter.js` to filter several lists and hide empty groups.
4. Split `TEMPLATE.md` into the shared guide, `TEMPLATE-LIFE-STUDY.md` and `TEMPLATE-CWWN.md`.
5. Update the README: new name, structure, both collections, and the out-of-date Exodus and Romans entries.
6. Check:
   - Life-Study pages look unchanged.
   - Root search works.
   - `python build_index.py` passes.

### Commit 2: first CWWN content

1. Add `cwwn-set-1-vol-01/index.html` (flat list, source link).
2. Add chapter 001 using `TEMPLATE-CWWN.md`.
3. Add any new verses to `shared/verses.js`.
4. Add the vol 1 row to the root CWWN group.
5. Check:
   - `python build_index.py` passes.
   - The page works on mobile and desktop, in light and dark themes.

Then continue vol 1 chapter by chapter.

## Source & volumes

- **Source:** [bibleread.online](https://bibleread.online/all-books-by-Watchman-Nee-and-Witness-Lee/) (Watchman Nee and Witness Lee books section).
- **Fallback / local mirror:** [Penk13/WebToEpub `results/`](https://github.com/Penk13/WebToEpub/tree/main/results). `bibleread.online` returned HTTP 500 / timed out when checked, so the volume titles, counts, and URLs below are confirmed from `Penk13/WebToEpub` (`README.md`, `cwwn_vol_1.py`, `cwwn_vol_12_14.py`, `tests/test_naming_and_build.py`, and the EPUB OPF metadata under `results/`).

| Folder | Display title | Files | Source URL (`bibleread.online`) |
|---|---|---|---|
| `cwwn-set-1-vol-01` | Vol. 1 · The Christian Life and Warfare | 23 | `https://bibleread.online/all-books-by-Watchman-Nee-and-Witness-Lee/book-collected-works-of-watchman-nee-the-set-1-vol-01-the-christian-life-and-warfare-Watchman-Nee-read-online/` |
| `cwwn-set-1-vol-02` | Vol. 2 · The Word of the Cross | 11 | `https://bibleread.online/all-books-by-Watchman-Nee-and-Witness-Lee/book-collected-works-of-watchman-nee-the-set-1-vol-02-the-word-of-the-cross-Watchman-Nee-read-online/` |
| `cwwn-set-1-vol-03` | Vol. 3 · The Christian (1) | 9 | `https://bibleread.online/all-books-by-Watchman-Nee-and-Witness-Lee/book-collected-works-of-watchman-nee-the-set-1-vol-03-the-christian-1-Watchman-Nee-read-online/` |
| `cwwn-set-1-vol-04` | Vol. 4 · The Christian (2) | 5 | `https://bibleread.online/all-books-by-Watchman-Nee-and-Witness-Lee/book-collected-works-of-watchman-nee-the-set-1-vol-04-the-christian-2-Watchman-Nee-read-online/` (pattern from vol 3; unverified, site returned 500) |
| `cwwn-set-1-vol-05` | Vol. 5 · The Christian (3) | 4 | `https://bibleread.online/all-books-by-Watchman-Nee-and-Witness-Lee/book-collected-works-of-watchman-nee-the-set-1-vol-05-the-christian-3-Watchman-Nee-read-online/` (pattern; unverified, site returned 500) |
| `cwwn-set-1-vol-12` | Vol. 12 · The Spiritual Man (1) | 15 | `https://bibleread.online/all-books-by-Watchman-Nee-and-Witness-Lee/book-collected-works-of-watchman-nee-the-set-1-vol-12-the-spiritual-man-1-Watchman-Nee-read-online/` |
| `cwwn-set-1-vol-13` | Vol. 13 · The Spiritual Man (2) | 16 | Verify when `bibleread.online` is reachable (EPUBs in `results/cwwn-set-1-vol-13`) |
| `cwwn-set-1-vol-14` | Vol. 14 · The Spiritual Man (3) | 12 | Verify when `bibleread.online` is reachable (EPUBs in `results/cwwn-set-1-vol-14`) |
