/* Category switch. The Markdown stays plain; these conventions decide what belongs to a category:
 *   heading with a colored square       the whole section   (🟦 programs, 🟩 markup, 🟧 query, 🟪 data)
 *   heading with ⚖️                       comparison section, needs two or more categories
 *   paragraph, list item, table row that starts with squares
 *   table column whose header starts with a square
 *   code block, by its language; adjacent blocks in different languages are placed side by side,
 *   and an "output" or "error" block belongs to the code block before it.
 * tools/dokuwiki-category.py applies the same rules for the DokuWiki export.
 * The choice is kept in localStorage and can be linked: ?show=query,data */
(() => {
  const CATS = ["programs", "markup", "query", "data"];
  const LANGUAGE = {
    python: ["programs", "Python"], java: ["programs", "Java"], javascript: ["programs", "JavaScript"],
    bash: ["programs", "Bash"], julia: ["programs", "Julia"], prolog: ["programs", "Prolog"],
    html: ["markup", "HTML"], markdown: ["markup", "Markdown"], xml: ["markup", "XML"], latex: ["markup", "LaTeX"],
    sql: ["query", "SQL"], sparql: ["query", "SPARQL"], cypher: ["query", "Cypher"],
    json: ["data", "JSON"], yaml: ["data", "YAML"], toml: ["data", "TOML"], csv: ["data", "CSV"], turtle: ["data", "Turtle"],
  };
  const RESULT = { output: "Result", error: "Error message" };
  const DATA_FORMAT = new Set(["json", "yaml", "toml", "csv", "turtle"]);
  const SQUARE = { "🟦": "programs", "🟩": "markup", "🟧": "query", "🟪": "data" };
  const main = document.querySelector("main");
  const KEY = "formal-languages-categories";
  const tag = (el, langs) => { el.dataset.langs = langs.join(" "); };
  const squares = text => [...text].filter(ch => SQUARE[ch]).map(ch => SQUARE[ch]);
  const leading = text => { const m = text.trim().match(/^[🟦🟩🟧🟪]+/u); return m ? squares(m[0]) : []; };

  /* 1. sections: tag every element below a marked heading */
  const kids = [...main.children];
  const stack = [];
  for (const el of kids) {
    const h = /^H([1-6])$/.exec(el.tagName);
    if (h) {
      const level = +h[1];
      while (stack.length && stack.at(-1).level >= level) stack.pop();
      const langs = el.textContent.includes("⚖") ? ["compare"] : squares(el.textContent);
      if (langs.length) stack.push({ level, langs });
    }
    if (stack.length) tag(el, stack.at(-1).langs);
    else if (el.tagName === "P" && leading(el.textContent).length) tag(el, leading(el.textContent));
  }
  main.querySelectorAll("li, tbody tr").forEach(el => {
    const l = leading((el.cells ? el.cells[0] : el).textContent);
    if (l.length && !el.dataset.langs) tag(el, l);
  });

  /* 2. table columns */
  main.querySelectorAll("table").forEach(t => {
    [...(t.tHead?.rows[0]?.cells ?? [])].forEach((th, i) => {
      const l = leading(th.textContent);
      if (l.length) for (const row of t.rows) if (row.cells[i]) tag(row.cells[i], l);
    });
    const w = document.createElement("div");
    w.className = "table-wrap";
    if (t.dataset.langs) tag(w, t.dataset.langs.split(" "));
    t.replaceWith(w); w.append(t);
  });

  /* 3. code blocks: collect runs of adjacent blocks */
  const lang = el => {
    const c = el?.matches?.(".highlight, pre:not(.mermaid)") && el.querySelector("code[data-lang], code[class*=language-]");
    return c ? c.dataset.lang || c.className.replace(/.*language-(\S+).*/, "$1") : null;
  };
  let el = main.firstElementChild;
  while (el) {
    if (!LANGUAGE[lang(el)]) { el = el.nextElementSibling; continue; }
    const grid = document.createElement("div");
    grid.className = "sbs";
    if (el.dataset.langs) tag(grid, el.dataset.langs.split(" "));
    el.before(grid);
    let card, seen = new Set(), next = grid.nextElementSibling;
    while (next && (LANGUAGE[lang(next)] || (card && RESULT[lang(next)]))) {
      const l = lang(next), block = next;
      next = next.nextElementSibling;
      delete block.dataset.langs;
      if (RESULT[l]) {
        const r = document.createElement("div");
        r.className = "result " + l;
        r.dataset.caption = l === "output" && DATA_FORMAT.has(card.dataset.langName) ? "Parsed" : RESULT[l];
        r.append(block); card.append(r);
        continue;
      }
      if (seen.has(l)) { next = block; break; }      /* same language again: a new example */
      seen.add(l);
      card = document.createElement("div");
      card.className = "example"; card.dataset.langName = l; card.dataset.cat = LANGUAGE[l][0]; tag(card, [LANGUAGE[l][0]]);
      const cap = document.createElement("div");
      cap.className = "cap"; cap.textContent = LANGUAGE[l][1];
      const b = document.createElement("button");
      b.type = "button"; b.textContent = "Copy";
      const text = block.querySelector("code").textContent;
      b.onclick = () => navigator.clipboard.writeText(text).then(() => { b.textContent = "Copied"; setTimeout(() => { b.textContent = "Copy"; }, 1500); });
      cap.append(b); card.append(cap, block); grid.append(card);
    }
    el = next;
  }

  /* 4. a note in place of a hidden comparison section */
  main.querySelectorAll('h2[data-langs="compare"]').forEach(h => {
    const p = document.createElement("p");
    p.className = "note"; p.dataset.compareNote = "";
    p.append(`“${h.textContent.replace(/[⚖️]/gu, "").trim()}” compares categories and is hidden while you read only one. `);
    const b = document.createElement("button");
    b.type = "button"; b.textContent = "Show it";
    b.onclick = () => { forceCompare = true; apply(); };
    p.append(b); h.before(p);
  });

  /* 5. contents of this chapter below its entry in the navigation */
  const active = document.querySelector("nav.chapters a.active");
  if (active) {
    const ol = document.createElement("ol");
    ol.className = "toc";
    main.querySelectorAll("h2[id]").forEach(h => {
      const li = document.createElement("li"), a = document.createElement("a");
      a.href = "#" + h.id; a.textContent = h.textContent; li.append(a); ol.append(li);
      if (h.dataset.langs) tag(li, h.dataset.langs.split(" "));
    });
    active.after(ol);
  }

  /* 6. state */
  const boxes = Object.fromEntries(CATS.map(l => [l, document.querySelector(`.switch input[value=${l}]`)]));
  let forceCompare = false;
  const fromUrl = new URLSearchParams(location.search).get("show");
  let stored = null;
  try { stored = localStorage.getItem(KEY); } catch { /* storage blocked */ }
  let chosen = (fromUrl ?? stored ?? "").toLowerCase().split(",").filter(l => CATS.includes(l));
  if (!chosen.length) chosen = [...CATS];

  function apply() {
    CATS.forEach(l => { boxes[l].checked = chosen.includes(l); boxes[l].disabled = chosen.length === 1 && chosen[0] === l; });
    const compare = chosen.length > 1 || forceCompare;
    document.querySelectorAll("[data-langs]").forEach(e => {
      const l = e.dataset.langs.split(" ");
      e.hidden = !(l.includes("compare") ? compare : l.some(x => chosen.includes(x)));
    });
    document.querySelectorAll("[data-compare-note]").forEach(p => { p.hidden = compare; });
    main.querySelectorAll(".sbs").forEach(g => {
      const n = [...g.children].filter(c => !c.hidden).length;
      g.classList.toggle("single", n === 1);
      if (n === 0) g.hidden = true;
    });
    window.renderMermaid?.();
  }
  document.querySelector(".switch").addEventListener("change", () => {
    chosen = CATS.filter(l => boxes[l].checked);
    forceCompare = false;
    try { localStorage.setItem(KEY, chosen.join(",")); } catch { /* storage blocked */ }
    /* keep the reader's place: remember the first visible heading */
    const anchor = [...main.querySelectorAll("h1, h2, h3")].find(h => !h.hidden && h.getBoundingClientRect().bottom > 60);
    const top = anchor?.getBoundingClientRect().top;
    apply();
    if (anchor && !anchor.hidden) window.scrollBy(0, anchor.getBoundingClientRect().top - top);
  });
  if (fromUrl) try { localStorage.setItem(KEY, chosen.join(",")); } catch { /* storage blocked */ }
  apply();
  if (location.hash) document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView();
})();

/* Cypher highlighting: the highlighter built into Hugo does not know the language.
 * Uses the same CSS classes as chroma.css. */
(() => {
  const KW = "MATCH|OPTIONAL|WHERE|RETURN|WITH|CREATE|MERGE|SET|REMOVE|DELETE|DETACH|ON|UNWIND|AS|ORDER|BY|DESC|ASC|LIMIT|SKIP|OFFSET|DISTINCT|AND|OR|NOT|XOR|IN|IS|NULL|CASE|WHEN|THEN|ELSE|END|CALL|YIELD|EXISTS|COUNT|COLLECT|FOREACH|LOAD|CSV|HEADERS|FROM|CONSTRAINT|INDEX|FULLTEXT|VECTOR|FOR|EACH|REQUIRE|UNIQUE|IF|DROP|SHOW|PROFILE|EXPLAIN|USING|OPTIONS|STARTS|ENDS|CONTAINS|TRANSACTIONS|OF|ROWS|SHORTEST|ALL|UNION|USE|LET|NEXT|CYPHER|DATABASE|DATABASES|DATA|COMPOSITE|ALIAS|TRUE|FALSE";
  const TOKEN = new RegExp(`(\\/\\/[^\\n]*)|('(?:[^'\\\\]|\\\\.)*'|"(?:[^"\\\\]|\\\\.)*")|(:[A-Z]\\w*)|\\b(\\d+(?:\\.\\d+)?)\\b|(\\$\\w+)|\\b(${KW})\\b`, "g");
  const CLASS = [null, "c1", "s1", "nc", "mi", "nv", "k"];
  document.querySelectorAll("code[data-lang=cypher], code.language-cypher").forEach(code => {
    if (code.querySelector("span[class]")) return;
    const text = code.textContent, out = document.createDocumentFragment();
    let last = 0;
    for (const m of text.matchAll(TOKEN)) {
      const s = document.createElement("span");
      s.className = CLASS[m.findIndex((g, i) => i > 0 && g !== undefined)];
      s.textContent = m[0];
      out.append(text.slice(last, m.index), s);
      last = m.index + m[0].length;
    }
    out.append(text.slice(last));
    code.replaceChildren(out);
    code.closest("pre").classList.add("chroma");
  });
})();
