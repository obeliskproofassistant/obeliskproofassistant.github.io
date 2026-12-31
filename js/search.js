/* The search field of the front page (about.html): names, titles, sentences "in plain words" and formulas of all entries.

   There is no server and no list of its own: the browser reads the lists that the site publishes anyway,
   generated/theory_db.json (MKTD1A) and generated/*_library.json, when the reader first uses the field.
   tests/test_search.py checks that every result leads to an existing page. */
(function () {
  'use strict';
  const BASE = new URL('..', document.currentScript.src);
  // MKTD1A first, then the other systems of the project, then the systems written for comparison
  const SYSTEMS = ['MKTD1A', 'MKTD3', 'MKTD2', 'MKTD1B', 'MKTDS', 'NBGT', 'BASE', 'ZFCT', 'HoTT', 'DIHoTT', 'AnTT', 'HiObTT',
    'CuAgda', 'SimplexTT', 'ROCQ', 'LEAN3', 'LEAN4', 'ISABELLE', 'Metamath'];
  const KINDS = { Axm: 'Axiom', AxmSch: 'Axiom scheme', Pst: 'Postulate', Def: 'Definition', Thm: 'Theorem', ThmSch: 'Theorem scheme',
    Rul: 'Rule', Symb: 'Symbol', Derived: 'Theorem', Definitional: 'Definition', Axiomatic: 'Axiom', TypeDeclaration: 'Type declaration', 'Inference Rule': 'Rule' };
  const FOLDERS = { Axiom: 'axioms', 'Axiom scheme': 'axioms', Definition: 'definitions', Theorem: 'theorems', 'Theorem scheme': 'theorem_schemes',
    'Type declaration': 'types' };
  // the axioms of pure logic have a folder of their own in BASE and NBGT
  const LOGIC = new Set(['weakening', 'frege', 'double_negation', 'instantiation', 'quantified_implication', 'refl', 'leibniz']);
  const SHOWN = 10;

  /* Without accents and letter case; an underscore separates words. */
  const plain = text => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/_/g, ' ');

  function address(system, kind, name) {
    if (system === 'MKTD1A') {
      return FOLDERS[kind] ? `MKTD1A/${FOLDERS[kind]}/${name}.html` : `MKTD1A/entries.html#${name}`;
    }
    if (!FOLDERS[kind]) return `${system}/outline.html#${name}`;
    const folder = kind === 'Axiom' && LOGIC.has(name) && (system === 'BASE' || system === 'NBGT') ? 'logic' : FOLDERS[kind];
    return `${system}/${folder}/${name}.html`;
  }

  function entry(system, record) {
    const kind = KINDS[record.kind] || record.kind;
    const title = record.title && record.title !== record.name ? record.title : '';
    const words = record.plain_words || '';
    const rules = (record.rules || []).map(rule => `${rule.name || ''} ${rule.statement || ''}`).join('; ');   // of a type declaration
    const formula = record.formula_unicode || record.statement || record.statement_unicode || rules;
    return { system, kind, name: record.name, title, words, formula, url: address(system, kind, record.name),
      heading: plain(`${record.name} ${title}`), text: plain(`${words} ${formula}`) };
  }

  async function read(system) {
    const response = await fetch(new URL(system === 'MKTD1A' ? 'generated/theory_db.json' : `generated/${system}_library.json`, BASE));
    if (!response.ok) throw new Error(`${system}: ${response.status}`);
    const list = await response.json();
    return (list.entries || list.records || list.theorems).map(record => entry(system, record));
  }

  let lists = null;
  function load() {
    // a system whose list cannot be read is left out, and the next search tries again
    lists = lists || Promise.allSettled(SYSTEMS.map(read)).then(results => {
      const found = results.flatMap(result => result.status === 'fulfilled' ? result.value : []);
      const left = SYSTEMS.filter((_, i) => results[i].status === 'rejected');
      if (left.length) lists = null;
      return { found, left };
    });
    return lists;
  }

  /* 0: every word begins a word of the name or title, 1: every word is in the name or title, 2: every word is somewhere;
     null: a word is missing. */
  function rank(item, words) {
    if (words.every(word => ` ${item.heading}`.includes(` ${word}`))) return 0;
    if (words.every(word => item.heading.includes(word))) return 1;
    return words.every(word => item.heading.includes(word) || item.text.includes(word)) ? 2 : null;
  }

  function search(entries, query) {
    const words = plain(query).split(/\s+/).filter(Boolean);
    if (!words.length) return [];
    return entries.map((item, place) => ({ item, place, rank: rank(item, words) })).filter(found => found.rank !== null)
      // [WHY] The kind of the match counts before the system: a theorem named "Cantor" in MKTD3 is a better answer than a
      // formula of MKTD1A that contains the letters. Among equal matches MKTD1A is first, and short names come before long ones.
      .sort((a, b) => a.rank - b.rank || SYSTEMS.indexOf(a.item.system) - SYSTEMS.indexOf(b.item.system)
        || a.item.heading.length - b.item.heading.length || a.place - b.place)
      .map(found => found.item);
  }

  window.siteSearch = { load, search };   // for the tests

  function element(tag, text, fixed) {
    const made = document.createElement(tag);
    made.textContent = text;
    if (fixed) made.setAttribute('translate', 'no');
    return made;
  }

  function row(item) {
    const line = document.createElement('li');
    const link = element('a', item.title || item.name, true);
    link.href = new URL(item.url, BASE).href;
    link.target = '_top';
    link.className = 'obk-link';
    const about = document.createElement('div');
    about.className = 'search-about';
    about.append(element('span', `${item.system}, ${item.kind}`, true));
    line.append(link, about);
    const statement = item.words || item.formula;
    if (statement) {
      const shown = element('div', statement, true);
      shown.className = 'search-statement';
      line.append(shown);
    }
    return line;
  }

  function start() {
    const form = document.getElementById('site-search');
    if (!form) return;
    const field = form.querySelector('input');
    const state = document.getElementById('search-state');
    const results = document.getElementById('search-results');
    const more = document.getElementById('search-more');
    let shown = SHOWN;
    let last = 0;

    async function answer() {
      const mine = ++last;
      const query = field.value.trim();
      if (query.length < 2) { results.replaceChildren(); state.textContent = ''; more.hidden = true; return; }
      if (!results.childElementCount) state.textContent = 'Reading the lists of entries …';
      const { found, left } = await load();
      if (mine !== last) return;   // the reader has typed on
      const hits = search(found, query);
      results.replaceChildren(...hits.slice(0, shown).map(row));
      more.hidden = hits.length <= shown;
      if (left.length === SYSTEMS.length) state.textContent = 'The lists of entries cannot be read now.';
      else if (!hits.length) state.textContent = 'Nothing found. Try another word, or only its beginning.';
      else state.replaceChildren('Entries found: ', element('span', String(hits.length), true));
    }

    let waiting = 0;
    field.addEventListener('focus', load, { once: true });
    field.addEventListener('input', () => { shown = SHOWN; clearTimeout(waiting); waiting = setTimeout(answer, 150); });
    form.addEventListener('submit', event => { event.preventDefault(); answer(); });
    more.addEventListener('click', () => { shown += 2 * SHOWN; answer(); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
