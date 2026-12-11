# Review Page Authoring Guide

How to write review pages for every collection on the site (*Life-Study of the Bible*, *Collected Works of Watchman Nee*). Pages are plain HTML using a small set of components from `shared/styles.css`. No inline styles, no inline scripts (the CSP blocks them).

## Principles

- **Review, not transcript.** Written for after reading the real message or chapter: the vital lines, not every point.
- **Short.** A recap bullet is one or two sentences. A section is a heading, a short paragraph, and at most one or two components.
- **One component per idea.** Pick the component that matches the shape of the idea (see below); plain paragraphs are fine too.
- **Every verse is tappable.** Cite Scripture with a `.verse-ref` button; the text comes from `shared/verses.js` (NKJV + Indonesian TB2).
- **Mobile first.** Everything is designed for a phone; desktop just gets more room. Light and dark themes follow the device.

## Naming

Folder and file names match [Penk13/WebToEpub `results/`](https://github.com/Penk13/WebToEpub/tree/main/results):

- Book folder = the folder under `results/` (`life-study-of-hebrews`, `cwwn-set-1-vol-01`).
- Page file = the `.epub` name with `.html` (`003-The-Son.epub` → `003-The-Son.html`).

## Page templates

Each collection has its own page outline, full-page boilerplate and reflection angles:

- [TEMPLATE-LIFE-STUDY.md](TEMPLATE-LIFE-STUDY.md) — *Life-Study of the Bible* (Witness Lee), one page per message.
- [TEMPLATE-CWWN.md](TEMPLATE-CWWN.md) — *Collected Works of Watchman Nee*, one page per chapter file (prefaces and appendices included).

Everything in this file (components, Scripture rules, writing rules) applies to both.

## Scripture list rules (`verses-stream`)

Both collections end each page with an ordered list of every Scripture cited in the original text (Life-Study: *Scriptures in Message Order*; CWWN: *Scriptures in Chapter Order*).

Required. One `<li data-ref>` per Scripture citation in the original bibleread.online text, top to bottom, the Scripture Reading line first when there is one (otherwise start at the first citation):

- Keep repeats: cited twice → listed twice.
- Resolve bare refs to full ones: `(1:7)` in Romans → `Romans 1:7`; "verse 13" → current chapter.
- Split lists: `Rom. 5:17, 21; 8:2` → `Romans 5:17`, `Romans 5:21`, `Romans 8:2`.
- Whole chapter cited ("Romans 8", "chapter 8") → `Romans 8`.
- One chapter per row at most. Split multi-chapter refs: `Romans 5-8` → `Romans 5`, `Romans 6`, `Romans 7`, `Romans 8`; `Romans 5:12-6:23` → `Romans 5:12-21`, `Romans 6`.
- Hyphen in `data-ref` (`Romans 8:2-6`); every key must exist in `shared/verses.js`.

## Components

### Cards — contrasts, sets of 2–4 items

Use for law vs. grace, three aspects, items of furniture. Add `key` to the card that is the point (usually the positive or New Testament side). Label, icon and list are optional.

```html
<div class="cards">
  <div class="card">
    <span class="card-label">Old Covenant</span>
    <h4>Standing Daily</h4>
    <p>The priests never sat down; the work was never finished.</p>
  </div>
  <div class="card key">
    <span class="card-label">New Covenant</span>
    <h4>Sat Down Forever</h4>
    <p>One sacrifice, finished (<button type="button" class="verse-ref" data-ref="Hebrews 10:12">Heb. 10:12</button>).</p>
  </div>
</div>
```

```html
<div class="card">
  <span class="card-icon" aria-hidden="true">💡</span>
  <h4>Light</h4>
  <p>Dispels inward darkness.</p>
</div>
```

### Pair — type → reality, before → after

Same as cards, plus `pair`: exactly two cards joined by an arrow (↓ on phones, → on wider screens).

```html
<div class="cards pair">
  <div class="card">
    <span class="card-icon" aria-hidden="true">🐑</span>
    <h4>The Passover Lamb</h4>
    <p>Slain and eaten in Egypt.</p>
  </div>
  <div class="card key">
    <span class="card-icon" aria-hidden="true">✝️</span>
    <h4>Christ Our Passover</h4>
    <p>The Lamb of God (<button type="button" class="verse-ref" data-ref="John 1:29">John 1:29</button>).</p>
  </div>
</div>
```

### Flow — journeys, stages, progressions

A numbered timeline inside a figure. Each step: a title, an optional `shift` (from → to), and an optional `via` line (what causes the move). Don't number the titles; the dots do it.

```html
<figure class="figure">
  <figcaption>The Three Stages of Salvation</figcaption>
  <ol class="flow">
    <li>
      <h4>Out of Egypt <button type="button" class="verse-ref" data-ref="Hebrews 1:3">Heb. 1:3</button></h4>
      <p class="shift"><span>Slavery in Egypt</span><span class="arrow" aria-hidden="true">→</span><span>Initial Salvation</span></p>
      <p class="via"><strong>Passover &amp; Red Sea</strong> — Purification of sins</p>
    </li>
  </ol>
  <p class="callout">Optional one-line motto.</p>
</figure>
```

A figure can also hold a plain `<ol>`/`<ul>` (e.g. the outline of a book).

### Table — cross-references and surveys

Use when there are 3+ attributes per row. Wrap for horizontal scroll on phones; mark the key row with `class="key"`.

```html
<div class="table-wrap">
  <table>
    <thead>
      <tr><th>Covenant</th><th>Characteristic</th><th>Reality</th></tr>
    </thead>
    <tbody>
      <tr><td><strong>Old</strong></td><td>Letters on stone</td><td>A shadow</td></tr>
      <tr class="key"><td><strong>New</strong></td><td>Law of life in the heart</td><td>Christ Himself</td></tr>
    </tbody>
  </table>
</div>
```

### Callout — a note or summary

```html
<aside class="callout">
  <h3>The Extract of Romans</h3>
  <p>“The just shall have life and live by faith.”</p>
</aside>
```

## Scripture (`shared/verses.js`)

One dictionary serves every book. Before adding a verse, search the file: it may already be there. Keep entries in Bible order under their book's `// --- Book ---` comment. Every `data-ref` must exist in it, and each key may appear only once (the build fails otherwise). Use full book names in `data-ref` (`Hebrews 2:3`), abbreviations in the visible label (`Heb. 2:3`). Only add verses a page actually cites. `text` is NKJV without surrounding quote marks (the sheet adds them).

```javascript
window.BIBLE_VERSES_NKJV = {
  "Romans 8:2": {
    ref: "Romans 8:2",
    refTB2: "Roma 8:2",
    version: "NKJV",
    text: "For the law of the Spirit of life in Christ Jesus has made me free from the law of sin and death.",
    tb2: "Sebab hukum Roh yang memberi hidup telah membebaskan engkau dalam Kristus Yesus dari hukum dosa dan kematian."
  }
};
```

## Indexes

Each book or volume folder lists its pages in `#filter-list` (searchable via `shared/index-filter.js`). Every page file must be listed (the build checks).

```html
<li><a href="006-So-Great-a-Salvation.html"><span class="toc-num">006</span><span class="toc-title">So Great a Salvation</span></a></li>
```

The root `index.html` groups books by collection. Each group is a `.toc-group` with a `.toc-group-head` and an `<ol class="toc filter-list">`; the search hides a group when none of its rows match. Every book folder must be linked from the root (the build checks). See the collection template for the exact entry.

## Writing rules

- HTML, not Markdown: `<em>metochoi</em>`, never `*metochoi*`.
- Escape `&` as `&amp;` in text.
- No `style="…"` attributes and no new classes; if a page needs something new, add it to `shared/styles.css` and document it here.
