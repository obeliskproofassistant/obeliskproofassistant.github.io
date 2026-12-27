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
const place = { context: n => `ctx-${n}`, step: n => `step-${n}`, formula: n => `f${n}`, conclusion: () => 'conclusion' };
const contextName = n => ['Γ', element('sub', {}, String(n))];
const formulaName = n => `§${n}`;

export const pageAddress = name => `derivation.html?name=${encodeURIComponent(name)}`;
export const dataAddress = (name, page) => new URL(`proofs/${encodeURIComponent(name)}.json`, page);
export const derivationName = address => new URL(address).searchParams.get('name');

const text = t => typeof t === 'string' ? [document.createTextNode(t)] : t.map(piece =>
  typeof piece === 'number' ? link('#' + place.formula(piece), formulaName(piece)) : document.createTextNode(piece));

function rule(step) {
  if ('alias' in step) return [link(`proofs/alias_${step.alias}.html`, step.alias)];
  // the constructor PCut_prf is the rule Cut
  const name = link(`proofs/rule_${step.rule}.html`, step.rule.slice(1, -'_prf'.length));
  return 'definition' in step ? [name, ' ' + step.definition] : [name];
}

const premise = p => typeof p === 'number'
  ? link('#' + place.step(p), String(p))
  : link(pageAddress(p) + '#' + place.conclusion(), p);

const context = c => typeof c === 'number' ? [link('#' + place.context(c), ...contextName(c))] : text(c);

function stepLine(step, n, last) {
  const number = element('span', { class: 'step-number' }, `${n} `);
  if (last) number.id = place.conclusion();
  const premises = step.premises ? [' (', ...separated(step.premises.map(premise), ', '), ')'] : [];
  const [theory, assumptions, formula] = step.sequent;
  return element('div', { class: 'step', id: place.step(n) }, number, ...rule(step), ...premises, ' : ',
    element('code', {}, '(', ...text(theory), ',', ...context(assumptions), '⊢', ...text(formula), ')'));
}

const nameLine = (id, name, value) =>
  element('div', { class: 'name', id }, ...name, ' = ', element('code', {}, ...text(value)));

// The element with the lines; its links are relative to the folder MKTD1A/.
export function drawDerivation({ postulates, contexts, steps, formulas }) {
  const proof = element('div', { id: 'proof', class: 'derivation' });
  if (postulates.length) {
    proof.append(element('div', {},
      element('span', { class: 'ol-comment' }, '# unchecked postulates: ' + postulates.join(', '))));
  }
  contexts.forEach((c, i) => proof.append(nameLine(place.context(i + 1), contextName(i + 1), c)));
  steps.forEach((s, i) => proof.append(stepLine(s, i + 1, i + 1 === steps.length)));
  formulas.forEach((f, i) => proof.append(nameLine(place.formula(i + 1), [formulaName(i + 1)], f)));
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
