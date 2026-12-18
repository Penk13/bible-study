# Plan: Vol. 3 · The Christian (1)

- **Status:** complete
- **Collection:** cwwn
- **Target folder:** `cwwn-set-1-vol-03`
- **Template:** `TEMPLATE-CWWN.md`
- **Batch size:** 9
- **Source:** [Penk13/WebToEpub `results/cwwn-set-1-vol-03`](https://github.com/Penk13/WebToEpub/tree/main/results/cwwn-set-1-vol-03); `bibleread.online` volume page `https://bibleread.online/all-books-by-Watchman-Nee-and-Witness-Lee/book-collected-works-of-watchman-nee-the-set-1-vol-03-the-christian-1-Watchman-Nee-read-online/`

## Decisions

| Topic | Decision |
|---|---|
| Display title | `Vol. 3 · The Christian (1)` |
| Breadcrumb | `CWWN / Vol. 3` |
| Root `index.html` group | `group-cwwn` (row between Vol. 2 and Vol. 4) |
| Source fallback | WebToEpub EPUBs define filenames, order and text; `bibleread.online` link on volume index |
| Special notes | 001 is a short introduction (one-card page allowed). 002–007 are "Meditations on Genesis" series; 008–009 are "Meditations on Revelation" — put series name in dek. 009 is long (~58 KB EPUB): up to 6 sections. |

## Manifest & Progress

| # | File | Title | Status | Notes |
|---|---|---|---|---|
| 001 | `001-Introduction-to-the-Christian.html` | Introduction to *The Christian* | done | Short |
| 002 | `002-Meditations-on-Genesis-1.html` | Meditations on Genesis (1) | done | |
| 003 | `003-The-original-world-and-the-cause-of-its-desolation.html` | The Original World and the Cause of Its Desolation | done | |
| 004 | `004-The-recovery-of-the-earth-in-six-days.html` | The Recovery of the Earth in Six Days | done | |
| 005 | `005-The-creation-and-the-Christian-experience.html` | The Creation and the Christian Experience | done | |
| 006 | `006-The-creation-and-the-holy-works-of-Christ.html` | The Creation and the Holy Works of Christ | done | |
| 007 | `007-The-story-of-creation-and-the-truth-concerning-the-dispensations.html` | The Story of Creation and the Truth Concerning the Dispensations | done | |
| 008 | `008-Meditations-on-Revelation-vol-1.html` | Meditations on Revelation (Vol. 1) | done | Short; series preface |
| 009 | `009-A-synopsis-of-the-book-of-Revelation.html` | A Synopsis of the Book of Revelation | done | Long |

Status values: `pending`, `done`, `blocked`.

## Unresolved / Follow-ups

- **Verse wording (374 new keys, 539 verses):** NKJV and TB2 text was written from model knowledge, not checked against a published source. Agents flagged lowest confidence on: Ezekiel 40 (all, incl. 40:49 cubit/step counts), Leviticus 14 and 8 (TB2), Daniel 7 and 11 (TB2), 1 Kings 6 (TB2), Luke 8 and 21 (TB2), Numbers 13 (TB2 names), Colossians 1 (TB2), Job 9, Acts 1 (TB2 punctuation), 1 John 5:7-8 (TB2 brackets).
- **009:** "Exodus 21:8-11" kept as printed for the fourth commandment (likely source typo for Exodus 20:8-11). Whole-chapter splits (chs. 4-22 etc.) make the stream long (538 items).
- **003:** `Revelation 9` and Darby's "Verses 11-19" (Ezekiel 28) come from quoted authors; kept as citations.
- **005:** "between verses 1 and 2" listed once as `Genesis 1:1-2`.

## Handoff Notes

- **Completed so far:** 001–009 (all).
- **Next batch:** none; volume complete.
- **Last `python build_index.py`:** passed (2026-12-18).
