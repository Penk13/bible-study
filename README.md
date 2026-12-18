# BibleStudy — Ministry Review Guides

A visual, concise review companion for the ministry of Witness Lee and Watchman Nee (source: [bibleread.online](https://bibleread.online/all-books-by-Watchman-Nee-and-Witness-Lee/)):

- **Life-Study of the Bible** by Witness Lee — one page per message.
- **Collected Works of Watchman Nee (CWWN), Set 1** — one page per chapter file.

**Live site:** https://bible-study.penk13.workers.dev

## Canonical Naming Standard

All book and volume folders and page file names strictly follow the structure from:
[https://github.com/Penk13/WebToEpub/tree/main/results](https://github.com/Penk13/WebToEpub/tree/main/results)

- **Folder:** Matches the folder name under `results/` (e.g. `life-study-of-romans`, `cwwn-set-1-vol-01`).
- **Page name:** Matches the `.epub` filename, replacing `.epub` with `.html` (e.g. `001-A-Foreword.epub` → `001-A-Foreword.html`).

## Design

- **Reading first, mobile first:** one centered column, serif body text, light and dark themes that follow the device, safe-area insets and 44px touch targets.
- **Review, not transcript:** a rapid-recall summary, a few short sections, then 3–5 reflection questions that open to model answers.
- **One template per collection:** `TEMPLATE.md` holds the shared components and rules; `TEMPLATE-LIFE-STUDY.md` and `TEMPLATE-CWWN.md` hold each collection's page outline.
- **Small component set:** cards (with a `pair` variant for type → reality), a numbered flow, tables, callouts and questions.
- **Tappable Scripture:** every cited verse opens a bottom sheet with NKJV and Indonesian TB2 text from `shared/verses.js`.
- **Plain HTML & CSS:** no frameworks, no build-time templating, no runtime dependencies.

## Structure

```text
BibleStudy/
├── TEMPLATE.md                       # Shared authoring guide: components, Scripture rules, writing rules
├── TEMPLATE-LIFE-STUDY.md            # Life-Study message page outline + boilerplate
├── TEMPLATE-CWWN.md                  # CWWN chapter page outline + boilerplate
├── PLAN-CWWN.md                      # Plan and decisions for adding CWWN
├── README.md
├── build_index.py                    # Validates the site and builds dist/ for Cloudflare
├── wrangler.jsonc                    # Cloudflare Worker static assets configuration
├── _headers                          # Security headers (CSP) served by Cloudflare
├── index.html                        # Library portal: books grouped by collection, one search
├── shared/                           # Shared assets (no code repetition)
│   ├── styles.css                    # Design system (all components)
│   ├── verses.js                     # Scripture dictionary for all books (NKJV + TB2)
│   ├── verse-modal.js                # Verse bottom sheet + reading progress
│   └── index-filter.js               # Live search for index pages (one or more lists)
├── life-study-of-exodus/             # Matches Penk13/WebToEpub results/life-study-of-exodus
│   ├── index.html                    # Searchable message directory
│   └── 001-…html – 070-…html         # One page per message
├── life-study-of-deuteronomy/        # 001–030
├── life-study-of-romans/             # 001–069
├── life-study-of-hebrews/            # 001–069
└── cwwn-set-1-vol-NN/                # CWWN volumes, added as chapters are written
```

## Site & Deployment

Static site deployed as a Cloudflare Worker with static assets. **Auto-deploys on every push to `main`** — Cloudflare runs the build and publishes `dist/`; no manual deploy needed.

- `build_index.py` builds the site into `dist/` (gitignored), packaging all book and volume guides and shared styles while excluding markdown authoring notes (`TEMPLATE*.md`, `PLAN-CWWN.md`, `README.md`) and internal repository files. It is the Cloudflare build command; run it locally to check the build:

  ```sh
  python build_index.py
  ```

- Before building, `build_index.py` validates the site and aborts if a message page is missing from its book index, a book or volume is missing from the root index, a relative link is broken, or a `data-ref` verse is missing from (or defined twice in) `shared/verses.js`.
- `_headers` sets the Content-Security-Policy and other security headers. Scripts load only from the site itself; `connect-src` allows only `https://bible-api.com` (online fallback for verses missing from `verses.js`).
- `wrangler.jsonc` configures the Cloudflare Worker to serve `./dist`.
- Manual deploy (only if auto-deploy is unavailable):

  ```sh
  python build_index.py
  npx wrangler deploy
  ```
