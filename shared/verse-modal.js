(() => {
  "use strict";

  // 1. Reading Progress Bar Engine
  function initReadingProgress() {
    let progressBar = document.getElementById("reading-progress");
    if (!progressBar) {
      progressBar = document.createElement("div");
      progressBar.id = "reading-progress";
      progressBar.setAttribute("aria-hidden", "true");
      document.body.prepend(progressBar);
    }

    const updateProgress = () => {
      const scrollTop = window.scrollY || document.documentElement.scrollTop;
      const scrollHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      if (scrollHeight > 0) {
        const percent = Math.min(100, Math.max(0, (scrollTop / scrollHeight) * 100));
        progressBar.style.transform = `scaleX(${percent / 100})`;
      }
    };

    window.addEventListener("scroll", updateProgress, { passive: true });
    window.addEventListener("resize", updateProgress, { passive: true });
    updateProgress();
  }

  // Indonesian Book Names Map for reference conversion
  const ID_BOOK_MAP = {
    "Genesis": "Kejadian", "Exodus": "Keluaran", "Leviticus": "Imamat", "Numbers": "Bilangan", "Deuteronomy": "Ulangan",
    "Joshua": "Yosua", "Judges": "Hakim-hakim", "Ruth": "Rut", "1 Samuel": "1 Samuel", "2 Samuel": "2 Samuel",
    "1 Kings": "1 Raja-raja", "2 Kings": "2 Raja-raja", "1 Chronicles": "1 Tawarikh", "2 Chronicles": "2 Tawarikh",
    "Ezra": "Ezra", "Nehemiah": "Nehemia", "Esther": "Ester", "Job": "Ayub", "Psalm": "Mazmur", "Psalms": "Mazmur",
    "Proverbs": "Amsal", "Ecclesiastes": "Pengkhotbah", "Song of Songs": "Kidung Agung", "Song of Solomon": "Kidung Agung",
    "Isaiah": "Yesaya",
    "Jeremiah": "Yeremia", "Lamentations": "Ratapan", "Ezekiel": "Yehezkiel", "Daniel": "Daniel", "Hosea": "Hosea",
    "Joel": "Yoel", "Amos": "Amos", "Obadiah": "Obaja", "Jonah": "Yunus", "Micah": "Mikha", "Nahum": "Nahum",
    "Habakkuk": "Habakuk", "Zephaniah": "Zefanya", "Haggai": "Hagai", "Zechariah": "Zakharia", "Malachi": "Maleakhi",
    "Matthew": "Matius", "Mark": "Markus", "Luke": "Lukas", "John": "Yohanes", "Acts": "Kisah Para Rasul",
    "Romans": "Roma", "1 Corinthians": "1 Korintus", "2 Corinthians": "2 Korintus", "Galatians": "Galatia",
    "Ephesians": "Efesus", "Philippians": "Filipi", "Colossians": "Kolose", "1 Thessalonians": "1 Tesalonika",
    "2 Thessalonians": "2 Tesalonika", "1 Timothy": "1 Timotius", "2 Timothy": "2 Timotius", "Titus": "Titus",
    "Philemon": "Filemon", "Hebrews": "Ibrani", "James": "Yakobus", "1 Peter": "1 Petrus", "2 Peter": "2 Petrus",
    "1 John": "1 Yohanes", "2 John": "2 Yohanes", "3 John": "3 Yohanes", "Jude": "Yudas", "Revelation": "Wahyu"
  };

  // Longest names first so "Song of Solomon" / "Psalms" win over shorter prefixes
  const ID_BOOK_ENTRIES = Object.entries(ID_BOOK_MAP).sort((a, b) => b[0].length - a[0].length);

  function convertToIndonesianRef(refStr) {
    if (!refStr) return "";
    for (const [enBook, idBook] of ID_BOOK_ENTRIES) {
      if (refStr.startsWith(enBook + " ")) {
        return idBook + refStr.slice(enBook.length);
      }
    }
    return refStr;
  }

  // Safe DOM builders: verse and API text is always set as text, never parsed as HTML
  function el(tag, props, children) {
    const node = document.createElement(tag);
    if (props) Object.assign(node, props);
    for (const child of children || []) {
      node.append(child);
    }
    return node;
  }

  function quote(text) {
    return el("blockquote", { className: "verse-quote", textContent: `“${text}”` });
  }

  function note(text) {
    return el("p", { className: "verse-modal-note", textContent: text });
  }

  function message(prefix, ref, suffix) {
    return el("p", {}, [prefix, el("strong", { textContent: ref }), suffix]);
  }

  let currentRefKey = null;
  let currentLang = "nkjv"; // 'nkjv' | 'tb2'
  let pendingFetch = null;
  let lastTrigger = null;

  function cancelPendingFetch() {
    if (pendingFetch) {
      pendingFetch.abort();
      pendingFetch = null;
    }
  }

  // Render modal content based on active language
  function renderModalContent(refKey, lang) {
    const modal = document.getElementById("bible-verse-modal");
    if (!modal) return;

    cancelPendingFetch();

    const refElem = modal.querySelector("#verse-modal-ref");
    const bodyElem = modal.querySelector("#verse-modal-body");
    modal.querySelectorAll(".verse-tab").forEach(tab => {
      tab.setAttribute("aria-pressed", String(tab.dataset.lang === lang));
    });

    const data = window.BIBLE_VERSES_NKJV && window.BIBLE_VERSES_NKJV[refKey];

    if (lang === "tb2") {
      if (data && data.tb2) {
        refElem.textContent = data.refTB2 || convertToIndonesianRef(data.ref || refKey);
        bodyElem.replaceChildren(quote(data.tb2));
      } else if (data) {
        refElem.textContent = convertToIndonesianRef(data.ref || refKey);
        bodyElem.replaceChildren(quote(data.text), note("Terjemahan TB2 belum tersedia — menampilkan NKJV."));
      } else {
        refElem.textContent = convertToIndonesianRef(refKey);
        bodyElem.replaceChildren(note(`Terjemahan TB2 untuk ${convertToIndonesianRef(refKey)} belum tersedia.`));
      }
      return;
    }

    // NKJV mode
    if (data) {
      refElem.textContent = data.ref || refKey;
      bodyElem.replaceChildren(quote(data.text));
      return;
    }

    // Not in the offline dictionary: fall back to bible-api.com (World English Bible)
    refElem.textContent = refKey;
    bodyElem.replaceChildren(message("Loading scripture for ", refKey, "..."));

    const controller = new AbortController();
    pendingFetch = controller;
    fetch(`https://bible-api.com/${encodeURIComponent(refKey)}?translation=web`, { signal: controller.signal })
      .then(res => res.json())
      .then(apiData => {
        if (controller.signal.aborted) return;
        if (apiData && typeof apiData.text === "string" && apiData.text.trim()) {
          const name = typeof apiData.translation_name === "string" ? apiData.translation_name : "World English Bible";
          bodyElem.replaceChildren(quote(apiData.text.trim()), note(`Translation: ${name} (Fallback)`));
        } else {
          bodyElem.replaceChildren(message("Verse text for ", refKey, " not found."));
        }
      })
      .catch(err => {
        if (controller.signal.aborted || (err && err.name === "AbortError")) return;
        bodyElem.replaceChildren(message("Verse text for ", refKey, " is unavailable offline."));
      })
      .finally(() => {
        if (pendingFetch === controller) pendingFetch = null;
      });
  }

  function focusableIn(container) {
    return Array.from(container.querySelectorAll("button, [href], [tabindex]:not([tabindex='-1'])"))
      .filter(node => !node.disabled);
  }

  // 2. Create Modal / Bottom-Sheet DOM once
  function ensureModal() {
    let modal = document.getElementById("bible-verse-modal");
    if (modal) return modal;

    modal = document.createElement("div");
    modal.id = "bible-verse-modal";
    modal.className = "verse-modal-overlay";
    modal.setAttribute("role", "dialog");
    modal.setAttribute("aria-modal", "true");
    modal.setAttribute("aria-hidden", "true");
    modal.setAttribute("aria-labelledby", "verse-modal-ref");
    modal.innerHTML = `
      <div class="verse-modal-card" id="verse-modal-card">
        <div class="verse-modal-handle" aria-hidden="true"></div>
        <header class="verse-modal-header">
          <span class="verse-modal-book" id="verse-modal-ref">Scripture</span>
          <span class="verse-tabs" role="group" aria-label="Translation">
            <button type="button" class="verse-tab" data-lang="nkjv" aria-pressed="true" title="New King James Version">NKJV</button>
            <button type="button" class="verse-tab" data-lang="tb2" aria-pressed="false" title="Terjemahan Baru Edisi 2">TB2</button>
          </span>
          <button type="button" class="verse-modal-close" id="verse-modal-close-btn" aria-label="Close">✕</button>
        </header>
        <div class="verse-modal-body" id="verse-modal-body" aria-live="polite"></div>
      </div>
    `;
    document.body.appendChild(modal);

    const card = modal.querySelector("#verse-modal-card");

    // Event handlers
    const close = () => {
      if (!modal.classList.contains("is-active")) return;
      cancelPendingFetch();
      modal.classList.remove("is-active");
      modal.setAttribute("aria-hidden", "true");
      document.body.style.overflow = "";
      // Return focus to the verse button that opened the sheet
      if (lastTrigger && document.contains(lastTrigger)) lastTrigger.focus({ preventScroll: true });
      lastTrigger = null;
    };

    modal.querySelector("#verse-modal-close-btn").addEventListener("click", close);
    modal.addEventListener("click", (e) => {
      if (e.target === modal) close();
    });

    document.addEventListener("keydown", (e) => {
      if (!modal.classList.contains("is-active")) return;
      if (e.key === "Escape") {
        close();
      } else if (e.key === "Tab") {
        // Keep keyboard focus inside the dialog
        const items = focusableIn(card);
        if (!items.length) return;
        const first = items[0];
        const last = items[items.length - 1];
        const outside = !card.contains(document.activeElement);
        if (e.shiftKey && (outside || document.activeElement === first)) {
          e.preventDefault();
          last.focus();
        } else if (!e.shiftKey && (outside || document.activeElement === last)) {
          e.preventDefault();
          first.focus();
        }
      }
    });

    // Mobile Touch Swipe-Down to Dismiss
    let touchStartY = null;
    let touchDeltaY = 0;

    card.addEventListener("touchstart", (e) => {
      // Only trigger swipe-down if scrolled to the top of the card
      touchStartY = card.scrollTop <= 0 ? e.touches[0].clientY : null;
      touchDeltaY = 0;
    }, { passive: true });

    card.addEventListener("touchmove", (e) => {
      if (touchStartY !== null) {
        touchDeltaY = e.touches[0].clientY - touchStartY;
        if (touchDeltaY > 0) {
          // Dragging down: move card smoothly with thumb
          card.style.transform = `translateY(${touchDeltaY}px)`;
        }
      }
    }, { passive: true });

    card.addEventListener("touchend", () => {
      // Snap back, or dismiss when swiped down more than 80px
      card.style.transform = "";
      if (touchStartY !== null && touchDeltaY > 80) close();
      touchStartY = null;
      touchDeltaY = 0;
    }, { passive: true });

    // Translation tabs (choice is remembered while the page is open)
    modal.querySelectorAll(".verse-tab").forEach(tab => {
      tab.addEventListener("click", () => {
        if (!currentRefKey || tab.dataset.lang === currentLang) return;
        currentLang = tab.dataset.lang;
        renderModalContent(currentRefKey, currentLang);
      });
    });

    return modal;
  }

  // Show Verse Popup / Bottom-Sheet
  function showVerse(refKey, trigger) {
    const modal = ensureModal();
    lastTrigger = trigger || null;
    currentRefKey = refKey;
    renderModalContent(currentRefKey, currentLang);

    modal.classList.add("is-active");
    modal.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
    modal.querySelector("#verse-modal-close-btn").focus({ preventScroll: true });
  }

  // Delegate click for any .verse-ref
  document.addEventListener("click", (e) => {
    const target = e.target.closest(".verse-ref");
    if (target) {
      e.preventDefault();
      const ref = target.getAttribute("data-ref") || target.textContent.trim();
      showVerse(ref, target);
    }
  });

  // 3. Scriptures in Message Order (Scripture Stream)
  const STREAM_LANG_KEY = "ls-verse-stream-lang";

  function readSavedStreamLang() {
    try {
      const saved = localStorage.getItem(STREAM_LANG_KEY);
      if (saved === "nkjv" || saved === "tb2" || saved === "both") return saved;
    } catch (_) {}
    return "nkjv";
  }

  function saveStreamLang(lang) {
    try { localStorage.setItem(STREAM_LANG_KEY, lang); } catch (_) {}
  }

  function formatStreamHeading(data, refKey, lang) {
    const enRef = (data && data.ref) || refKey;
    const idRef = (data && data.refTB2) || convertToIndonesianRef(enRef);
    if (lang === "tb2") return idRef;
    if (lang === "both") return `${enRef} · ${idRef}`;
    return enRef;
  }

  function isPassageText(text) {
    return typeof text === "string" && text.includes("\n");
  }

  function makeStreamPara(text, langLabel) {
    const cls = isPassageText(text) ? "verse-stream-text is-passage" : "verse-stream-text";
    if (!langLabel) return el("p", { className: cls, textContent: text });
    const labelText = isPassageText(text) ? `${langLabel}\n` : langLabel;
    return el("p", { className: cls }, [
      el("span", { className: "verse-stream-lang", textContent: labelText }),
      text
    ]);
  }

  function getPassageMeta(data, lang) {
    if (!data) return null;
    const sampleText = lang === "tb2" && data.tb2 ? data.tb2 : data.text;
    if (!isPassageText(sampleText)) return null;
    const lines = sampleText.split("\n");
    const verseLines = lines.filter(l => /^\d+\s/.test(l)).length;
    const chapLines = lines.filter(l => /^(Chapter|Pasal)\s+\d+/.test(l)).length;
    if (chapLines > 1) return `${chapLines} ch · ${verseLines} vv`;
    if (verseLines > 0) return `${verseLines} ${verseLines === 1 ? "verse" : "verses"}`;
    return null;
  }

  function buildStreamBody(data, refKey, lang) {
    if (!data) {
      return [el("p", { className: "verse-stream-text", textContent: `Verse text for ${refKey} is unavailable.` })];
    }

    if (lang === "tb2") {
      if (data.tb2) {
        return [makeStreamPara(data.tb2)];
      }
      return [
        makeStreamPara(data.text),
        el("p", { className: "verse-modal-note", textContent: "Terjemahan TB2 belum tersedia — menampilkan NKJV." })
      ];
    }

    if (lang === "both") {
      const nodes = [makeStreamPara(data.text, "NKJV")];
      if (data.tb2) nodes.push(makeStreamPara(data.tb2, "TB2"));
      return nodes;
    }

    return [makeStreamPara(data.text)];
  }

  function initVerseStream() {
    const section = document.querySelector(".verses-stream");
    const list = section && section.querySelector(".verse-stream");
    if (!section || !list) return;

    const items = Array.from(list.querySelectorAll("li[data-ref]"));
    if (!items.length) return;

    let streamLang = readSavedStreamLang();
    if (streamLang === "nkjv" || streamLang === "tb2") {
      currentLang = streamLang;
    }

    const toolbar = el("div", { className: "verses-toolbar" }, [
      el("span", { className: "verses-count", textContent: `${items.length} ${items.length === 1 ? "reference" : "references"}` }),
      el("span", { className: "verse-tabs", role: "group" }, [
        el("button", { type: "button", className: "verse-tab", textContent: "NKJV" }),
        el("button", { type: "button", className: "verse-tab", textContent: "TB2" }),
        el("button", { type: "button", className: "verse-tab", textContent: "Both" })
      ])
    ]);
    toolbar.querySelector(".verse-tabs").setAttribute("aria-label", "Scriptures translation");

    const tabLangs = ["nkjv", "tb2", "both"];
    const tabs = Array.from(toolbar.querySelectorAll(".verse-tab"));
    tabs.forEach((tab, idx) => {
      tab.dataset.lang = tabLangs[idx];
    });
    list.before(toolbar);

    const dict = window.BIBLE_VERSES_NKJV || {};
    const itemOverrides = new Map();
    const expandedItems = new Set();

    function nextFlipLang(curLang) {
      if (streamLang === "both") {
        if (curLang === "both") return "nkjv";
        if (curLang === "nkjv") return "tb2";
        return "both";
      }
      return curLang === "nkjv" ? "tb2" : "nkjv";
    }

    function flipLabel(curLang) {
      if (streamLang === "both") {
        if (curLang === "both") return "NKJV only";
        if (curLang === "nkjv") return "TB2 only";
        return "Show Both";
      }
      return curLang === "nkjv" ? "Show TB2" : "Show NKJV";
    }

    function renderStreamItem(item, idx) {
      const refKey = item.getAttribute("data-ref") || "";
      const data = dict[refKey];
      const itemLang = itemOverrides.get(idx) || streamLang;
      const isOpen = expandedItems.has(idx);

      item.className = isOpen ? "verse-stream-item is-open" : "verse-stream-item";
      const numText = String(idx + 1).padStart(2, "0");

      const toggleOpen = () => {
        if (expandedItems.has(idx)) {
          expandedItems.delete(idx);
        } else {
          expandedItems.add(idx);
        }
        renderStreamItem(item, idx);
      };

      const toggleIcon = el("span", { className: "verse-stream-toggle", textContent: "▸" });
      toggleIcon.setAttribute("aria-hidden", "true");

      const headChildren = [
        toggleIcon,
        el("span", { className: "verse-stream-num", textContent: numText }),
        el("span", { className: "verse-stream-ref", textContent: formatStreamHeading(data, refKey, itemLang) })
      ];

      const passageMeta = getPassageMeta(data, itemLang);
      if (passageMeta) {
        headChildren.push(el("span", { className: "verse-stream-badge", textContent: passageMeta }));
      }

      if (isOpen) {
        const flipBtn = el("button", {
          type: "button",
          className: itemOverrides.has(idx) ? "verse-stream-flip is-overridden" : "verse-stream-flip",
          textContent: flipLabel(itemLang)
        });
        flipBtn.setAttribute("aria-label", `${flipLabel(itemLang)} for ${refKey}`);
        flipBtn.addEventListener("click", (e) => {
          e.stopPropagation();
          const nextLang = nextFlipLang(itemLang);
          if (nextLang === streamLang) {
            itemOverrides.delete(idx);
          } else {
            itemOverrides.set(idx, nextLang);
          }
          renderStreamItem(item, idx);
        });
        headChildren.push(flipBtn);
      }

      const head = el("div", {
        className: "verse-stream-head",
        tabIndex: 0
      }, headChildren);
      head.setAttribute("role", "button");
      head.setAttribute("aria-expanded", String(isOpen));
      head.addEventListener("click", toggleOpen);
      head.addEventListener("keydown", (e) => {
        if (e.target.closest(".verse-stream-flip")) return;
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          toggleOpen();
        }
      });

      const body = el("div", { className: "verse-stream-body" }, buildStreamBody(data, refKey, itemLang));
      item.replaceChildren(head, body);
    }

    function renderStream() {
      tabs.forEach(tab => {
        tab.setAttribute("aria-pressed", String(tab.dataset.lang === streamLang));
      });
      items.forEach((item, idx) => renderStreamItem(item, idx));
    }

    function getAnchorItem() {
      const toolbarBottom = toolbar.getBoundingClientRect().bottom;
      for (const item of items) {
        const rect = item.getBoundingClientRect();
        if (rect.bottom > toolbarBottom + 6) {
          return { item, offsetTop: rect.top };
        }
      }
      return null;
    }

    tabs.forEach(tab => {
      tab.addEventListener("click", () => {
        const nextLang = tab.dataset.lang;
        if (!nextLang || nextLang === streamLang) return;
        const anchor = getAnchorItem();
        streamLang = nextLang;
        itemOverrides.clear();
        saveStreamLang(streamLang);
        if (streamLang === "nkjv" || streamLang === "tb2") {
          currentLang = streamLang;
        }
        renderStream();
        if (anchor) {
          const delta = anchor.item.getBoundingClientRect().top - anchor.offsetTop;
          if (Math.abs(delta) > 1) {
            window.scrollBy(0, delta);
          }
        }
      });
    });

    renderStream();
  }

  // Initialize reading progress & verse stream on DOM load
  function initPage() {
    initReadingProgress();
    initVerseStream();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initPage);
  } else {
    initPage();
  }
})();
