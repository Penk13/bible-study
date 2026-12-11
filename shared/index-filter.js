(() => {
  "use strict";

  // Live search for index pages: #filter-input filters the items of every
  // #filter-list / .filter-list. A .toc-group whose list has no match hides.
  const input = document.getElementById("filter-input");
  const lists = Array.from(document.querySelectorAll("#filter-list, .filter-list"));
  const empty = document.getElementById("no-results");
  if (!input || !lists.length || !empty) return;

  input.addEventListener("input", () => {
    const q = input.value.toLowerCase().trim();
    let shown = 0;
    for (const list of lists) {
      let listShown = 0;
      for (const item of list.children) {
        const match = item.textContent.toLowerCase().includes(q);
        item.hidden = !match;
        if (match) listShown++;
      }
      const group = list.closest(".toc-group");
      if (group) group.hidden = !listShown;
      shown += listShown;
    }
    empty.style.display = shown ? "none" : "block";
  });
})();
