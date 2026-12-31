// Draws a derivation of MKTD1A from its data, MKTD1A/proofs/NAME.json, written by
// set_theory_prover/program/mktd1/site/derivations.ML. The forms of the lines are described in
// set_theory_prover/program/shared/html/outline_format.md. Nothing is computed or checked here.
// Used by MKTD1A/derivation.html?name=NAME and by the outline, which opens a proof in place (js/formula_display.js).
//
// [WHY] (operator, 2026-12-27) A wrong link or colour must be impossible. So the sort of a part is never read from the
// characters of a text: in the data a string is text and is drawn as text, a number is a position in a list of the
// same file, and each sort has one function here that writes its address, its id and its colour. Text reaches the page
// only through text(), as a text node.

function element(tag, attributes, ...children) {
  const e = document.createElement(tag);
  for (const name in attributes) e.setAttribute(name, attributes[name]);
  e.append(...children);
  return e;
}
const link = (href, ...children) => element('a', { href }, ...children);
const separated = (parts, separator) => parts.flatMap((part, i) => i ? [separator, part] : [part]);

// The places of a page: the id of a place and the links to it come from the same function.
const place = { context: n => `ctx-${n}`, step: n => `step-${n}`, formula: n => `f${n}`, term: n => `t${n}`,
  conclusion: () => 'conclusion' };
// How a name of each sort is shown.
const shownName = { context: n => ['Γ', element('sub', {}, String(n))], formula: n => [`§${n}`], term: n => [`¶${n}`] };

export const pageAddress = name => `derivation.html?name=${encodeURIComponent(name)}`;
export const dataAddress = (name, page) => new URL(`proofs/${encodeURIComponent(name)}.json`, page);
export const derivationName = address => new URL(address).searchParams.get('name');

// A text is a string or a list of strings and numbers. The number k is the k-th name of the file, and -k is the same name
// where its text would need brackets; the page shows both by the name.
const text = (t, names) => typeof t === 'string' ? [document.createTextNode(t)] : t.map(piece =>
  typeof piece === 'number' ? names[Math.abs(piece) - 1].link() : document.createTextNode(piece));

function rule(step) {
  if ('alias' in step) return [link(`proofs/alias_${step.alias}.html`, step.alias)];
  // the constructor PCut_prf is the rule Cut
  const name = link(`proofs/rule_${step.rule}.html`, step.rule.slice(1, -'_prf'.length));
  return 'definition' in step ? [name, ' ', link(`definitions/${step.definition}.html`, step.definition)] : [name];
}

const premise = p => typeof p === 'number'
  ? link('#' + place.step(p), String(p))
  : link(pageAddress(p) + '#' + place.conclusion(), p);

function stepLine(step, n, last, names) {
  const number = element('span', { class: 'step-number' }, `${n} `);
  if (last) number.id = place.conclusion();
  const premises = step.premises ? [' (', ...separated(step.premises.map(premise), ', '), ')'] : [];
  const [theory, context, formula] = step.sequent.map(t => text(t, names));
  return element('div', { class: 'step', id: place.step(n) }, number, ...rule(step), ...premises, ' : ',
    element('code', {}, '(', ...theory, ',', ...context, link('symbols/turnstile-derivability.html', '⊢'), ...formula, ')'));
}

const sortOf = line => ['context', 'formula', 'term'].find(sort => sort in line);

// The names among the lines, each with its sort and its number among the names of that sort.
function namesOf(lines) {
  const count = { context: 0, formula: 0, term: 0 };
  return lines.filter(sortOf).map(line => {
    const sort = sortOf(line), n = ++count[sort], id = place[sort](n);
    return { id, shown: () => shownName[sort](n), link: () => link('#' + id, ...shownName[sort](n)) };
  });
}

// The form of the data before 28 December 2026: the names in the lists contexts and formulas, each counted on its own. The
// published files have it until the next site run; then this function goes, and the same case in tools/check_html_links.py.
function linesOfOldForm({ contexts, steps, formulas }) {
  const moved = t => typeof t === 'string' ? t : t.map(piece => typeof piece === 'number' ? contexts.length + piece : piece);
  return [...contexts.map(c => ({ context: moved(c) })),
    ...steps.map(step => {
      const [theory, context, formula] = step.sequent;
      return { ...step, sequent: [moved(theory), typeof context === 'number' ? [context] : moved(context), moved(formula)] };
    }),
    ...formulas.map(f => ({ formula: moved(f) }))];
}

// The element with the lines; its links are relative to the folder MKTD1A/.
export function drawDerivation(data) {
  const lines = data.lines ?? linesOfOldForm(data);
  const proof = element('div', { id: 'proof', class: 'derivation' });
  if (data.postulates.length) {
    proof.append(element('div', {},
      element('span', { class: 'ol-comment' }, '# unchecked postulates: ' + data.postulates.join(', '))));
  }
  const names = namesOf(lines), steps = lines.length - names.length;
  let name = 0, step = 0;
  for (const line of lines) {
    const sort = sortOf(line);
    if (sort) {
      const { id, shown } = names[name++];
      proof.append(element('div', { class: 'name', id }, ...shown(), ' = ', element('code', {}, ...text(line[sort], names))));
    } else {
      step++;
      proof.append(stepLine(line, step, step === steps, names));
    }
  }
  return proof;
}

export async function fetchDerivation(name, page) {
  const response = await fetch(dataAddress(name, page));
  if (!response.ok) throw new Error(`${name}: ${response.status} ${response.statusText}`);
  return drawDerivation(await response.json());
}

async function showPage(main) {
  const name = derivationName(location.href);
  if (!name) { main.textContent = 'The address names no derivation: derivation.html?name=NAME'; return; }
  document.title = 'Derivation of ' + name;
  try {
    main.replaceChildren(await fetchDerivation(name, location.href));
  } catch (error) {
    main.textContent = `The derivation cannot be shown (${error.message}).`;
    return;
  }
  // The lines did not exist when the browser looked for the target of the address.
  if (location.hash) location.replace(location.hash);
}

const main = document.getElementById('derivation-page');
if (main) showPage(main);
