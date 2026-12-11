# Life-Study Page Template

Page outline for one message of the *Life-Study of the Bible* by Witness Lee. Components, Scripture list rules and writing rules are in [TEMPLATE.md](TEMPLATE.md).

## Page structure

```
bar           Life-Study / Book                         006
page-head     eyebrow · h1 · dek · key verses
outline       Message outline — the message's own I, II, III
recap         Rapid recall — 3–5 bullets
section × 2–4 h2 · p · one component
reflect       3–5 questions, each opens to an answer
verses-stream Scriptures in original message order — every cited ref, in order
pager         ← Previous      Next →
```

Every section above is required on every message page, `verses-stream` included (rules: [TEMPLATE.md › Scripture list rules](TEMPLATE.md#scripture-list-rules-verses-stream)).

- **Message outline:** the main points of the message in its own order, taken from its headings (I, II, III). If the message has no headings, list its main movements in order. 3–7 short items; no sub-points. Pages written before this rule (Exodus, Romans, Hebrews) have no outline and are left as they are.

## Full page

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#faf9f6" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#131313" media="(prefers-color-scheme: dark)">
  <title>Message {{NNN}}: {{TITLE}} — Life-Study of {{BOOK}}</title>
  <link rel="stylesheet" href="../shared/styles.css">
</head>
<body>

  <header class="bar">
    <a href="../index.html">Life-Study</a>
    <span class="sep">/</span>
    <a href="index.html">{{BOOK}}</a>
    <span class="here">{{NNN}}</span>
  </header>

  <main class="page">
    <header class="page-head">
      <p class="eyebrow">{{BOOK}} · Message {{N}}</p>
      <h1>{{TITLE}}</h1>
      <p class="dek">{{ONE OR TWO SENTENCES: THE CENTRAL REVELATION}}</p>
      <p class="keyverses"><span>Key verses</span>
        <button type="button" class="verse-ref" data-ref="Hebrews 2:3">Heb. 2:3</button>
        <button type="button" class="verse-ref" data-ref="Hebrews 2:10">Heb. 2:10</button>
      </p>
    </header>

    <figure class="figure">
      <figcaption>Message outline</figcaption>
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
      <h2>Reflect</h2>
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

    <section class="verses-stream" id="scriptures" aria-label="Scriptures in message order">
      <h2>Scriptures in Message Order</h2>
      <p class="dek">All verses and passages cited in the original message, in exact order of appearance.</p>
      <ol class="verse-stream">
        <li data-ref="Hebrews 2:3"></li>
      </ol>
    </section>

    <nav class="pager" aria-label="Messages">
      <a class="prev" href="{{PREV}}.html"><small>← Previous</small>{{PREV_NNN}} · {{PREV_TITLE}}</a>
      <a class="next" href="{{NEXT}}.html"><small>Next →</small>{{NEXT_NNN}} · {{NEXT_TITLE}}</a>
    </nav>
  </main>

  <script src="../shared/verses.js"></script>
  <script src="../shared/verse-modal.js"></script>
</body>
</html>
```

Omit `.prev` on the first message and `.next` on the latest one. When adding a message, also add a `.next` link to the previous page.

## Reflection questions

3–5 per message, open-ended (no text boxes). Good angles:

1. **Definition** — what is this truth intrinsically, beyond religious tradition?
2. **Contrast** — how does the type/law/prophet compare with Christ/the Son/the Spirit?
3. **Deviation** — how can good practices become an empty shell without Christ?
4. **Experience** — what does it mean today to turn to the spirit and touch Christ as ___?

Answers: 2–3 short paragraphs, each led by a bold label.

## Index entries

Each book folder lists its messages in `#filter-list` (searchable via `shared/index-filter.js`). Every message file must be listed (the build checks).

```html
<li><a href="006-So-Great-a-Salvation.html"><span class="toc-num">006</span><span class="toc-title">So Great a Salvation</span></a></li>
```

A new book also needs an entry in the root `index.html`:

Add it inside the *Life-Study of the Bible* `.toc-group`:

```html
<li><a href="life-study-of-romans/index.html"><span class="toc-title">Romans</span><span class="toc-meta">2 messages</span></a></li>
```
