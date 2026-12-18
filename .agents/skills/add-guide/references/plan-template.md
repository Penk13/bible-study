# Plan Template (`plans/<slug>.md`)

Use this structure when creating a new plan file in `plans/<slug>.md`. Keep it self-contained so any agent resuming later needs only this file and `TEMPLATE*.md`.

```markdown
# Plan: {{DISPLAY TITLE}}

- **Status:** pending-approval | in-progress | complete
- **Collection:** life-study | cwwn
- **Target folder:** `{{SLUG}}`
- **Template:** `TEMPLATE-LIFE-STUDY.md` | `TEMPLATE-CWWN.md`
- **Batch size:** {{10 (or total count if <= 15)}}
- **Source:** {{WebToEpub `results/<slug>` URL/path, `bibleread.online` URL, or local path}}

## Decisions

| Topic | Decision |
|---|---|
| Display title | {{e.g. `Genesis` or `Vol. 2 · The Word of the Cross`}} |
| Breadcrumb | {{e.g. `Life-Study / Genesis` or `CWWN / Vol. 2`}} |
| Root `index.html` group | {{`group-life-study` or `group-cwwn`}} |
| Source fallback | {{Primary source + fallback notes}} |
| Special notes | {{Front matter, part/chapter labels in dek, quirks}} |

## Manifest & Progress

| # | File | Title | Status | Notes |
|---|---|---|---|---|
| 001 | `001-Example-Title.html` | Example Title | pending | |

Status values: `pending`, `done`, `blocked`.

## Unresolved / Follow-ups

- None yet. (List any unverified NKJV/TB2 verse keys or missing source chapters here.)

## Handoff Notes

- **Completed so far:** None (plan awaiting approval).
- **Next batch:** `001–010`
- **Last `python build_index.py`:** Not run yet.
```
