// Both generated outlines use this script. Keep local formula anchors inside
// the portal outline and open the linked reference pages in the full window.
if (window.self !== window.top && window.name === 'portal-outline') {
  document.documentElement.classList.add('embedded-outline');
  const base = document.createElement('base');
  base.target = '_top';
  document.head.append(base);
  // The other parts of a big outline are shown in the same frame, and a reload shows the same part (outlines/index.html).
  for (const anchor of document.querySelectorAll('a[href^="#"], a[href^="outline.html"], a[href^="outline-"]')) {
    anchor.target = '_self';
  }
  if (document.querySelector('.outline-parts')) {
    try { sessionStorage.setItem('opa_part_' + document.body.dataset.theory, location.pathname.split('/').pop()); }
    catch { /* the browser forbids storage: a reload shows the first part */ }
  }
}

// The ASCII form of a formula stands on the page as text. The elements of its Unicode form carry their ASCII forms, so a copy
// of that form with these texts is the ASCII form with its links (in set_theory_prover/program:
// mktd3/site/formula_signs.ML, mktd1/site/mktd1_tree_printer.ML).
function linkAscii(slot, page) {
  const copy = page.getElementById(slot.dataset.signs).cloneNode(true);
  for (const element of copy.querySelectorAll('[data-ascii]')) element.textContent = element.dataset.ascii;
  if (copy.textContent !== slot.textContent) return console.error('the ASCII form differs from its signs', slot);  // the text stays
  for (const element of copy.querySelectorAll('[id]')) element.id += '-ascii';
  for (const link of copy.querySelectorAll('a[href^="#"]')) link.setAttribute('href', link.getAttribute('href') + '-ascii');
  slot.replaceChildren(...copy.childNodes);
}
for (const slot of document.querySelectorAll('[data-signs]')) linkAscii(slot, document);

// Pages of single entries and symbols: a button for each kind of row that css/formula_display.css hides. A button stands on
// the page only when the page has such rows. The browser keeps the choice for the other pages.
function rowSwitch(label, name, rows) {
  if (!document.querySelector(rows)) return [];
  const key = 'opa_' + name.replace('-', '_');
  const button = document.createElement('button');
  button.type = 'button';
  const show = on => {
    document.documentElement.classList.toggle(name, on);
    button.textContent = `${label}: ${on ? 'on' : 'off'}`;
    button.setAttribute('aria-pressed', on);
  };
  let kept = null;
  try { kept = localStorage.getItem(key); } catch { /* the browser forbids storage: the choice holds for this page */ }
  show(kept === 'on');
  button.addEventListener('click', () => {
    const on = !document.documentElement.classList.contains(name);
    show(on);
    try { localStorage.setItem(key, on ? 'on' : 'off'); } catch { /* as above */ }
  });
  return [button];
}
const switches = [
  ...rowSwitch('Show ASCII', 'show-ascii', '.entries-section .formula-ansii'),
  ...rowSwitch('Show sorts', 'show-sorts', '.entries-section .metalevel-badge[title*="sort of each written symbol"]'),
];
if (switches.length) {
  const bar = document.createElement('div');
  bar.className = 'row-switches';
  bar.append(...switches);
  document.querySelector('.entries-section').before(bar);
}

// A big outline in parts: a click beside the open list of the parts closes it.
document.addEventListener('click', event => {
  const list = document.querySelector('.outline-parts details[open]');
  if (list && !list.contains(event.target)) list.open = false;
});

// Outlines: a click on (...) in "Proof. (...) QED." loads the page with the proof and shows its
// element #proof in place; "Proof." folds it again. Without this script, with a modifier key, from a
// local file and for a very long proof, (...) is an ordinary link to that page.
const LONG_PROOF = 500000;  // characters of the page
const LONG_PROOF_TEXT = 200000;  // characters of a derivation, which has no tags in its data
// In a downloaded outline this script stands in the file and has no address.
const DERIVATION_SCRIPT = new URL('derivation.js', document.currentScript.src || 'https://obeliskproofassistant.github.io/js/').href;

// Prepare a part of the fetched page at url for this page: links keep their targets, ids get a prefix.
function moveTo(part, page, url, prefix) {
  const tips = page.querySelectorAll('.sym-tips span');
  for (const anchor of part.querySelectorAll('a[href]')) {
    const href = anchor.getAttribute('href');
    if (anchor.dataset.tip) anchor.title = tips[anchor.dataset.tip]?.title ?? '';
    if (href.startsWith('#') && part.querySelector('#' + CSS.escape(href.slice(1)))) {
      anchor.setAttribute('href', '#' + prefix + href.slice(1));
      anchor.target = '_self';
    } else {
      anchor.href = new URL(href, url).href;
    }
  }
  for (const element of part.querySelectorAll('[id]')) element.id = prefix + element.id;
}

// The element with the proof that the page at address shows, the page or part of it that holds its tooltips, and the
// address that its links are relative to. A derivation of MKTD1A is drawn from its data (js/derivation.js). In the outline of a
// library the proof is a range of lines of a theory file: address ends with the first one, and last is the id of the last one.
async function loadProof(address, last) {
  const derivation = await import(DERIVATION_SCRIPT);
  const name = derivation.derivationName(address);
  if (name) {
    const proof = await derivation.fetchDerivation(name, address);
    if (proof.textContent.length > LONG_PROOF_TEXT) throw new Error('long proof');
    return [proof, proof, address];
  }
  const load = async address => {
    const response = await fetch(address);
    if (!response.ok) throw new Error(response.statusText);
    const text = await response.text();
    if (!last && text.length > LONG_PROOF) throw new Error('long proof');
    return [new DOMParser().parseFromString(text, 'text/html'), response.url];
  };
  let [page, url] = await load(address);
  // A long theory file has several pages, NAME.html, NAME-2.html, ...; the first one lists the first line of each, and a proof is on one page.
  const starts = last && page.getElementById('line-parts');
  const part = starts ? JSON.parse(starts.textContent).filter(line => line <= Number(last.slice(1))).length : 1;
  if (part > 1) [page, url] = await load(address.replace(/\.html(?=#|$)/, `-${part}.html`));
  const proof = last ? linesOf(page, new URL(address).hash.slice(1), last) : page.getElementById('proof');
  if (!proof) throw new Error('no proof on the page');
  return [proof, page, url];
}

// The lines of a theory file (tools/view_obt.py) from the one with the id first to the one with the id last, without their numbers.
function linesOf(page, first, last) {
  const part = page.createElement('div');
  part.className = 'obt';
  for (let line = page.getElementById(first); line?.id; line = line.nextElementSibling) {
    const copy = line.cloneNode(true);
    copy.removeAttribute('id');
    copy.querySelector('.line')?.remove();
    if (copy.textContent.length + part.textContent.length > LONG_PROOF_TEXT) throw new Error('long proof');
    part.append(copy, '\n');
    if (line.id === last) return part;
  }
  return null;
}

async function unfoldProof(link) {
  const [proof, page, url] = await loadProof(link.href, link.dataset.last);
  const row = link.closest('.ol-proof');
  moveTo(proof, page, url, row.parentElement.id + '--');
  proof.removeAttribute('id');
  const body = document.createElement('div');
  body.className = 'ol-proof-body';
  body.append(document.importNode(proof, true));
  const fold = document.createElement('button');
  fold.type = 'button';
  fold.textContent = 'Proof.';
  fold.title = 'Fold the proof';
  const open = document.createElement('span');
  open.className = 'ol-proof';
  open.append(fold, body, 'QED.\n');
  fold.addEventListener('click', () => { open.replaceWith(row); link.focus(); });
  row.replaceWith(open);
  fold.focus();
}

document.addEventListener('click', event => {
  const link = event.target.closest?.('a.ol-dots');
  if (!link || link.dataset.page || event.button || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  if (link.dataset.loading) return;
  link.dataset.loading = 'yes';
  unfoldProof(link).catch(() => {
    link.dataset.page = 'yes';
    link.click();
  }).finally(() => { delete link.dataset.loading; });
});

// Outlines: a copied statement is one line, `Def name (formula)`. The page writes the formula on a line of its
// own that starts with spaces; such a line is joined to the line before it.
document.addEventListener('copy', event => {
  const selection = window.getSelection();
  const node = selection.rangeCount ? selection.getRangeAt(0).commonAncestorContainer : null;
  const element = node?.nodeType === Node.TEXT_NODE ? node.parentElement : node;
  if (!element?.closest?.('.outline') && !element?.querySelector?.('.outline')) return;
  const text = selection.toString();
  const lines = text.replace(/[ \t]*\r?\n[ \t]+(?=\S)/g, ' ');
  if (lines === text) return;
  event.clipboardData.setData('text/plain', lines);
  event.preventDefault();
});

// Derivation pages: a name such as §12 or ¶3 links to its line (#f12, #t3). A click opens the
// text of that line after the name, a second click folds it. Without this script, or with a modifier key,
// the name is an ordinary link to the line.
document.addEventListener('click', event => {
  const link = event.target.closest?.('.derivation a[href^="#"]');
  if (!link || event.button || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  const id = link.getAttribute('href').slice(1);
  if (!/(^|--)[ft]\d+$/.test(id)) return;
  const text = document.getElementById(id)?.querySelector('code');
  if (!text) return;
  event.preventDefault();
  if (link.nextElementSibling?.dataset.formula === id) {
    link.nextElementSibling.remove();
    link.setAttribute('aria-expanded', 'false');
    return;
  }
  const open = document.createElement('span');
  open.className = 'formula-open';
  open.dataset.formula = id;
  for (const node of text.childNodes) {
    if (!node.classList?.contains('formula-open')) open.append(node.cloneNode(true));
  }
  link.after(open);
  link.setAttribute('aria-expanded', 'true');
});

// Comments in an outline are green and the formulas in them are not (css/obelisk_pages.css, .formula). The comments of theory files are
// plain text, so their formulas are found here. A piece between spaces belongs to a formula if it has a sign, a digit, the form
// f(x), or is a name of a theory, such as isSet or by_cases, or a single letter; "a" and "A" only where they are no article.
const SIGN = /^([-+*/=<>≤≥≠∈∉⊆∩∪→⟶↔⟷∧∨¬⋅×·↦∘≡]+=?|:=|c=)$/;
function belongsToFormula(pieces, i) {
  const piece = pieces[i] ?? '', next = pieces[i + 1] ?? '', before = pieces[i - 1] ?? '';
  const bare = piece.replace(/^["'(\[{]+|[".,;:)\]}]+$/g, '');
  if (SIGN.test(piece)) return !(piece === '-' && before === '#');     // a line of a list
  if (!bare || /^https?:|\.(obt|ML|mktd\d)$|^\d{4}$|^\p{Lu}{3,}\d?$/u.test(bare)) return false;
  // the number of a theorem in a book: Proposition 7.2.2 (e)
  if (/^\d+(\.\d+){2,}$/.test(bare) || /^\(\w\)/.test(piece) && /^\d+(\.\d+)+$/.test(before) || /^\([ivx]+\)/.test(piece) && /^\d+$/.test(before)) return false;
  if (/^\d+(\.\d+)*(\([ivx]+\))?$/.test(piece.replace(/[.,:;]+$/, '')) && /^(Sections?|Chapters?|Propositions?|Theorems?|Lemmas?|Examples?|Definitions?|Corollary|Remark)$/.test(before)) return false;
  if (/^\p{Lu}\.$/u.test(piece) && /^\p{Lu}\p{Ll}{2}/u.test(next) && !/^(The|For|Example|Counterexample)/.test(next)) return false;     // C. Bär
  if (bare === 'a' || bare === 'A' || bare === 'I') {
    return SIGN.test(before) || /\|$|^(each|every|all|sets?|class|tree|terms?|formulas?|sentence|axiom|theory)$/.test(before) || SIGN.test(next) || i === pieces.length - 1 || /[,.;:)]$/.test(piece) ||
      /^(is|are|and|or|gives?|has|have|in|of|on|to|with|as|for|if|where|when|then|from|by|at|that|into|itself|belongs?|proves?|holds?|says)$/.test(next) || bare === 'A' && !/^#$|[.:!?]$/.test(before);
  }
  if (/^(\p{Lu}{2}|Bot|omega)$/u.test(bare) && /^(=|\+|∈|⟶|-->)$/.test(next)) return true;     // PA + Con(PA)
  return /^\p{L}['′₀-₋ₐ-ₜᵢⱼ]*$/u.test(bare) || /[=<>^_+*|∈∉⊆∩∪∀∃λΠΣ⋅≤≥≠∅𝒫ω¬∧∨⟶⟷⋀⋁⊥⊤⟨⟩⋃]|[\p{L})]\[/u.test(bare) || /\d/.test(bare) && !/\p{L}{4,}-/u.test(bare) ||
    /^-?[\p{L}\d]*\(.+/u.test(bare) || /^-\p{L}$/u.test(bare) || /^\p{Ll}+\p{Lu}/u.test(bare) || /^(sin|cos|exp|log|inv|sqrt|max|min)$/.test(bare);
}
// [text, is a formula] for the parts of a comment. A formula ends before a comma or a full stop, but not before the comma in f(x, y) or <x, y>.
function formulaParts(text) {
  const pieces = text.split(' '), parts = [];
  const add = (piece, formula) => {
    if (!piece) return;
    const last = parts.at(-1);
    if (last?.[1] === formula) last[0] += piece; else parts.push([piece, formula]);
  };
  let depth = 0, wasFormula = false;
  pieces.forEach((piece, i) => {
    const formula = belongsToFormula(pieces, i);
    const inside = formula && wasFormula;
    if (i) add(' ', inside && parts.at(-1)[1]);
    wasFormula = formula;
    if (!formula) { depth = 0; return add(piece, false); }
    const [, quote, body, end] = piece.match(/^((?:"|'(?![01]*'b))?)(.*?)([".,;:]*)$/s);
    depth += (body.match(/[([{⟨]|<(?=[\p{L}\d(])/gu) ?? []).length - (body.match(/[)\]}⟩]|(?<=[\p{L}\d)])>/gu) ?? []).length;
    add(quote, false);
    add(body, true);
    add(end, end === ',' && depth > 0 && belongsToFormula(pieces, i + 1));
  });
  return parts;
}
for (const comment of document.querySelectorAll('.ol-comment')) {
  if (comment.querySelector('.formula')) continue;     // the generator has marked them
  // The whole text decides what is a formula, also where some of its signs are links and cut it into several nodes.
  const marks = formulaParts(comment.textContent).flatMap(([text, formula]) => Array(text.length).fill(formula));
  const texts = document.createTreeWalker(comment, NodeFilter.SHOW_TEXT), nodes = [];
  while (texts.nextNode()) nodes.push(texts.currentNode);
  let at = 0;
  for (const node of nodes) {
    const start = at, text = node.data;
    at += text.length;
    if (node.parentElement.closest('a')) continue;
    const parts = [];
    [...text].reduce((k, sign) => {
      const formula = marks[start + k];
      if (parts.at(-1)?.[1] === formula) parts.at(-1)[0] += sign; else parts.push([sign, formula]);
      return k + sign.length;
    }, 0);
    node.replaceWith(...parts.map(([text, formula]) => {
      if (!formula) return text;
      const span = document.createElement('span');
      span.className = 'formula';
      span.textContent = text;
      return span;
    }));
  }
}

// Statements of MKTD3 and of the libraries over it: each sign gets a class for its role, and css/formula_display.css has the colours.
// MKTD1A has its colours from its own printer (set_theory_prover/program/shared/libs/colors.ML).
const COLOURED = ['MKTD3', 'Analysis', 'FunctionalAnalysis', 'DifferentialGeometry', 'Thesis', 'MKTDS', 'SelectorProofs'];
// The class theories among them write predicates and connectives with signs of their own, and every variable is a link.
const CLASS_THEORIES = ['MKTDS', 'SelectorProofs'];
// [text, role] for the signs of a formula in a comment, "" for what has no colour of its own, such as a bracket or a number.
function commentSigns(text) {
  return text.split(/('[01]+'b|"[^"\s]+"|\p{L}[\p{L}\d_]*['′₀-₋ₐ-ₜᵢⱼ]*|[^\p{L}\d\s])/u).filter(part => part).map(part => [part,
    /^('[01]|")/.test(part) && part.length > 1 ? 'literal' : /^\p{L}['′₀-₋ₐ-ₜᵢⱼ]*$/u.test(part) && part !== 'ω' ? 'variable' :
    /^\p{L}/u.test(part) || /^[∅⋃ω𝒫+*·⋅]$/u.test(part) ? signRole('', part, true) : /^[\d\s"'.;/]/.test(part) ? '' : signRole('', part, true).replace('function', 'mark')]);
}
const ofClasses = CLASS_THEORIES.includes(document.body?.dataset.theory);
// The role of a sign that is a link: href is the link and text the sign.
function signRole(href, text, ofClasses = false) {
  if (href.startsWith('#term-binding-')) return 'variable';
  if (ofClasses) {
    if (href.endsWith('#metavariable')) return 'variable';
    if (href.endsWith('#code-of-a-name')) return 'literal';
    if (/#(NotFree|FreeFor|Distinct|side-condition|theorem-scheme)$/.test(href)) return 'relation';
    if (/^[|/⊢]$/.test(text)) return 'mark';
    if (/^[¬∧∨⋀⋁⟶⟷⊥]$/.test(text)) return 'connective';
    if (text === '∃!' || text === 'set') return 'binder';
    if (/^\p{Ll}+\p{Lu}/u.test(text)) return 'type';     // a predicate: isSet, hasNumerals; functions are written like code_var
  }
  if (href.endsWith('#judgement') || /^[()[\]{}⟨⟩:,]$/.test(text)) return 'mark';
  if (/^[ΠΣλ∀∃→×]$/.test(text)) return 'binder';
  if (/^[=≠<>≤≥≼≺∈∉⊆⊂↔]$/.test(text)) return 'relation';
  return /^(\p{Lu}[\p{L}\d]|[𝟘𝟙]$)/u.test(text) ? 'type' : 'function';     // Prop, NormedSpace; but V, norm
}
// [text, is a variable] for the parts of a text without links. All names of the theory are links, so another name is a variable.
function variableParts(text) {
  return text.split(/(\p{L}[\p{L}\d_]*['′]*)/u).map((part, i) => [part, i % 2 === 1 && !/^(type|where)$/.test(part)]).filter(([part]) => part);
}
for (const statements of COLOURED.includes(document.body?.dataset.theory) ? document.querySelectorAll('.outline') : []) {
  // the parts with colours of their own: comments, names, numbers, kinds, headings, proofs and blocks of a theory file
  const other = '.ol-num, .ol-kind, .ol-name, .ol-head, .ol-side, .ol-comment, .ol-proof, .obt';
  for (const link of statements.querySelectorAll('a.sym-link')) {
    // the formulas in the comments of a class theory have links too, and the same colours
    if (!link.closest(other) || ofClasses && link.closest('.ol-comment')) {
      // in a comment "set" and "side condition" are words, as green as the others
      const word = link.closest('.ol-comment') && /^(set|theorem scheme|side condition.*|C holds|without C)$/.test(link.textContent);
      link.classList.add('sign-' + (word ? 'word' : signRole(link.getAttribute('href'), link.textContent, ofClasses)));
    }
  }
  for (const place of statements.querySelectorAll('[id^="term-binding-"]')) {
    if (!place.closest(other)) place.classList.add('sign-variable');
  }
  // The formulas in comments have no links on their variables; they get the colours of the statements (Morty, 2026-12-31).
  for (const formula of ofClasses ? statements.querySelectorAll('.ol-comment .formula') : []) {
    formula.replaceChildren(...commentSigns(formula.textContent).map(([text, role]) => {
      if (!role) return text;
      const span = document.createElement('span');
      span.className = 'sign-' + role;
      span.textContent = text;
      return span;
    }));
  }
  if (ofClasses) continue;     // what is no link there is a word, such as "from" and "infer"
  const texts = document.createTreeWalker(statements, NodeFilter.SHOW_TEXT), found = [];
  while (texts.nextNode()) {
    const node = texts.currentNode;
    if (/\p{L}/u.test(node.data) && !node.parentElement.closest(other + ', a, .sign-variable')) found.push(node);
  }
  for (const node of found) {
    node.replaceWith(...variableParts(node.data).map(([text, variable]) => {
      if (!variable) return text;
      const span = document.createElement('span');
      span.className = 'sign-variable';
      span.textContent = text;
      return span;
    }));
  }
}
