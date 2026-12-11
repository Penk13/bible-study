# CWWN Page Template

Page outline for one chapter file of the *Collected Works of Watchman Nee* (Set 1). Components, Scripture list rules and writing rules are in [TEMPLATE.md](TEMPLATE.md).

Source: [bibleread.online — books by Watchman Nee and Witness Lee](https://bibleread.online/all-books-by-Watchman-Nee-and-Witness-Lee/). Volume folders and file names come from [Penk13/WebToEpub `results/`](https://github.com/Penk13/WebToEpub/tree/main/results) (`cwwn-set-1-vol-01/003-The-Christian-life-and-warfare.epub` → `cwwn-set-1-vol-01/003-The-Christian-life-and-warfare.html`).

## Page structure

```
bar             CWWN / Vol. N                             NNN
page-head       eyebrow (Vol. N · NNN) · h1 · dek · key verses (optional)
outline         Chapter outline — the chapter's own I, II, III
recap           Rapid recall — 3–5 bullets
section × 2–6   h2 · p · one component
reflect         Examine and practice — 3–5 questions, each opens to an answer
verses-stream   Scriptures in chapter order — every cited ref, in order
pager           ← Previous      Next →
```

- **Every file gets a page**, prefaces, forewords and appendices included. A short item (a one-page preface) may have one section with a single card and 3 questions, but keeps every block above except key verses.
- **Number:** the eyebrow and bar use the file number (`006`), never the book's own chapter number. When the book's own label helps (Part 2, Chapter 1), put it in the dek.
- **Key verses** are optional: many chapters have no Scripture Reading line.
- **Sections:** 2–6. Long doctrinal chapters (*The Spiritual Man*) may need more than a message; still one component per section.
- **Scriptures in Chapter Order** follows the same strict rules as Life-Study ([TEMPLATE.md › Scripture list rules](TEMPLATE.md#scripture-list-rules-verses-stream)). With no Scripture Reading line, start at the first citation. If the chapter cites no Scripture at all (e.g. 001, Witness Lee's introduction), keep the section with an empty `<ol class="verse-stream"></ol>` and the dek "This chapter cites no Scripture references directly."

## Full page

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#faf9f6" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#131313" media="(prefers-color-scheme: dark)">
  <title>{{NNN}}: {{TITLE}} — CWWN Vol. {{N}}</title>
  <link rel="stylesheet" href="../shared/styles.css">
</head>
<body>

  <header class="bar">
    <a href="../index.html">CWWN</a>
    <span class="sep">/</span>
    <a href="index.html">Vol. {{N}}</a>
    <span class="here">{{NNN}}</span>
  </header>

  <main class="page">
    <header class="page-head">
      <p class="eyebrow">Vol. {{N}} · {{NNN}}</p>
      <h1>{{TITLE}}</h1>
      <p class="dek">{{ONE OR TWO SENTENCES: THE CENTRAL BURDEN}}</p>
      <!-- optional -->
      <p class="keyverses"><span>Key verses</span>
        <button type="button" class="verse-ref" data-ref="1 Thessalonians 5:23">1 Thes. 5:23</button>
      </p>
    </header>

    <figure class="figure">
      <figcaption>Chapter outline</figcaption>
      <ol>
        <li>{{MAIN POINT I}}</li>
        <li>{{MAIN POINT II}}</li>
        <li>{{MAIN POINT III}}</li>
      </ol>
    </figure>

    <section class="recap" aria-label="Rapid recall">
      <h2>Rapid recall</h2>
      <ul>
        <li><strong>{{POINT}}:</strong> {{ONE OR TWO SENTENCES}}</li>
        <li><strong>{{POINT}}:</strong> {{ONE OR TWO SENTENCES}}</li>
        <li><strong>{{POINT}}:</strong> {{ONE OR TWO SENTENCES}}</li>
      </ul>
    </section>

    <section>
      <h2>{{SECTION TITLE}}</h2>
      <p>{{SHORT PARAGRAPH}}</p>
      <!-- one component -->
    </section>

    <section class="reflect">
      <h2>Examine and practice</h2>
      <p class="dek">Think each question through first, then open it to compare.</p>

      <div class="questions">
        <details class="q">
          <summary><span class="q-text">{{QUESTION}}</span><span class="q-hint">{{HINT}}</span></summary>
          <div class="answer">
            <p><strong>{{LABEL}}:</strong> {{INSIGHT}}</p>
            <p><strong>{{LABEL}}:</strong> {{INSIGHT}}</p>
          </div>
        </details>
      </div>
    </section>

    <section class="verses-stream" id="scriptures" aria-label="Scriptures in chapter order">
      <h2>Scriptures in Chapter Order</h2>
      <p class="dek">All verses and passages cited in the original chapter, in exact order of appearance.</p>
      <ol class="verse-stream">
        <li data-ref="1 Thessalonians 5:23"></li>
      </ol>
    </section>

    <nav class="pager" aria-label="Chapters">
      <a class="prev" href="{{PREV}}.html"><small>← Previous</small>{{PREV_NNN}} · {{PREV_TITLE}}</a>
      <a class="next" href="{{NEXT}}.html"><small>Next →</small>{{NEXT_NNN}} · {{NEXT_TITLE}}</a>
    </nav>
  </main>

  <script src="../shared/verses.js"></script>
  <script src="../shared/verse-modal.js"></script>
</body>
</html>
```

Omit `.prev` on the first chapter and `.next` on the latest one (while a volume has a single page, leave the pager out; an empty `.pager` draws a stray border). When adding a chapter, also add a `.next` link to the previous page.

## Examine and practice

3–5 per chapter, open-ended (no text boxes). Angles:

1. **Diagnose** — where am I in this? What in my daily walk shows it?
2. **Distinguish** — spirit vs. soul, life vs. work, fact vs. feeling: how do I tell them apart?
3. **Practice** — what does the chapter ask me to do, concretely?
4. **Warning** — what common pitfall does the chapter expose?

Answers: 2–3 short paragraphs, each led by a bold label.

## Volume index (`cwwn-set-1-vol-NN/index.html`)

A flat list of every chapter file (no sub-book headings), plus one source link in the page head.

```html
<header class="bar">
  <a href="../index.html">CWWN</a>
  <span class="sep">/</span>
  <a href="index.html">Vol. {{N}}</a>
</header>

<main class="page">
  <header class="page-head">
    <p class="eyebrow">Collected Works of Watchman Nee · Set 1</p>
    <h1>Vol. {{N}} · {{VOLUME TITLE}}</h1>
    <p class="dek">Review notes for each chapter of this volume. Read the chapter first on <a href="{{BIBLEREAD VOLUME URL}}">bibleread.online</a>, then use these to recall and reflect.</p>
  </header>

  <input type="search" id="filter-input" class="search" placeholder="Search chapters" aria-label="Search chapters" autocomplete="off">

  <ol class="toc" id="filter-list">
    <li><a href="002-Preface.html"><span class="toc-num">002</span><span class="toc-title">Preface</span></a></li>
  </ol>

  <p class="empty" id="no-results">No chapters match your search.</p>
</main>

<script src="../shared/index-filter.js"></script>
```

Volume titles and source URLs are listed in [PLAN-CWWN.md › Source & volumes](PLAN-CWWN.md#source--volumes).

A new volume also needs a row in the root `index.html`, inside the *Collected Works of Watchman Nee* `.toc-group`:

```html
<li><a href="cwwn-set-1-vol-01/index.html"><span class="toc-title">Vol. 1 · The Christian Life and Warfare</span><span class="toc-meta">1 chapter</span></a></li>
```
