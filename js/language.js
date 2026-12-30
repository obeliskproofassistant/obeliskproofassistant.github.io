/* The language of the interface: English in the pages, German from js/language_de.js.

   The English text of a page is the key of its translation, so whoever writes a page writes English
   and nothing else. A text without a translation, or changed since it was translated, is shown in
   English. tools/interface_translations.py lists such texts. How it works: PROJECT.dev.md, "Languages".

   A text is a run of characters and inline elements between block elements. In a key the inline
   elements are numbered: "see <1>this page</1>". The elements themselves stay in the page, so a link
   keeps its address and a button its listeners; a translation moves them, but writes no HTML.
   translate="no" on an element leaves it as it is. */
(function () {
  'use strict';
  const KEY = 'opa_language';
  const BASE = document.currentScript.src;
  const ATTRIBUTES = ['title', 'aria-label', 'alt'];
  const INLINE = new Set(['A', 'ABBR', 'B', 'CODE', 'EM', 'I', 'S', 'SPAN', 'STRONG', 'SUB', 'SUP']);
  const HIDDEN = new Set(['LINK', 'META', 'SCRIPT', 'STYLE', 'NOSCRIPT', 'TEMPLATE', 'TEXTAREA', 'svg']);
  const LETTER = /\p{L}/u;

  let toGerman = null;           // Map, English to German; null until js/language_de.js is loaded
  let toEnglish = null;          // the inverse Map
  let table = null;              // the one of the two that is being applied
  let language = 'en';           // what the page shows now
  const numbers = new WeakMap(); // inline element -> its number in the English text
  const used = new Set();
  const missing = new Set();

  function wanted() {
    try { return localStorage.getItem(KEY) === 'de' ? 'de' : 'en'; } catch { return language; }
  }

  function translated(text) {
    const result = table.get(text);
    if (table === toGerman) {
      if (result !== undefined) used.add(text);
      else if (LETTER.test(text) && !toEnglish.has(text)) missing.add(text);
    }
    return result;
  }

  const isInline = element => INLINE.has(element.tagName) && [...element.children].every(isInline);
  const isFixed = element => element.getAttribute('translate') === 'no';

  function translateRun(run) {
    const texts = run.filter(node => node.nodeType === Node.TEXT_NODE);
    if (!texts.some(node => LETTER.test(node.data))) {
      run.filter(node => node.nodeType === Node.ELEMENT_NODE).forEach(walk);
      return;
    }
    const elements = new Map();
    let next = 1;
    const write = node => {
      if (node.nodeType === Node.TEXT_NODE) return node.data;
      if (node.nodeType !== Node.ELEMENT_NODE) return '';
      if (!numbers.has(node)) numbers.set(node, next);
      next += 1;
      const number = numbers.get(node);
      elements.set(number, node);
      return `<${number}>${[...node.childNodes].map(write).join('')}</${number}>`;
    };
    const source = run.map(write).join('');
    elements.forEach(translateAttributes);
    const result = translated(source.trim().replace(/\s+/g, ' '));
    if (result === undefined) return;

    // The spaces around the run separate it from what stands beside it.
    const parts = (/^\s/.test(source) ? ' ' : '') + result + (/\s$/.test(source) ? ' ' : '');
    const start = document.createComment('');
    run[0].before(start);
    texts.forEach(node => node.remove());
    const whole = document.createDocumentFragment();
    const open = [whole];
    for (const part of parts.split(/(<\/?\d+>)/)) {
      const tag = /^<(\/?)(\d+)>$/.exec(part);
      if (!tag) {
        if (part) open[open.length - 1].append(part);
      } else if (tag[1]) {
        open.pop();
      } else {
        const element = elements.get(Number(tag[2]));
        element.replaceChildren();
        open[open.length - 1].append(element);
        open.push(element);
      }
    }
    start.replaceWith(whole);
  }

  function translateAttributes(element) {
    if (isFixed(element)) return;
    for (const name of ATTRIBUTES) {
      const value = element.getAttribute(name);
      const result = value && translated(value);
      if (result) element.setAttribute(name, result);
    }
  }

  function walk(element) {
    if (isFixed(element) || HIDDEN.has(element.tagName)) return;
    translateAttributes(element);
    if (element.tagName === 'IFRAME') return;
    let run = [];
    const end = () => { if (run.length) translateRun(run); run = []; };
    for (const node of [...element.childNodes]) {
      if (node.nodeType === Node.TEXT_NODE) run.push(node);
      else if (node.nodeType !== Node.ELEMENT_NODE) continue;
      else if (isInline(node) && !isFixed(node)) run.push(node);
      else { end(); walk(node); }
    }
    end();
  }

  // Scripts of the page write English at any time ("Hide buttons", the cookie window): translate that too.
  const observer = new MutationObserver(records => {
    const places = new Set();
    for (const record of records) {
      let place = record.target.nodeType === Node.ELEMENT_NODE ? record.target : record.target.parentElement;
      while (place && INLINE.has(place.tagName)) place = place.parentElement;
      if (place && place.isConnected && !place.closest('[translate="no"], script, style')) places.add(place);
    }
    change(() => places.forEach(walk));
  });

  function change(action) {
    observer.disconnect();
    action();
    if (language === 'de') {
      observer.observe(document.documentElement, {
        subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ATTRIBUTES,
      });
    }
  }

  function show() {
    const target = wanted();
    if (target !== language) {
      if (!toGerman) { load(); return; }
      table = target === 'de' ? toGerman : toEnglish;
      change(() => {
        language = target;
        walk(document.documentElement);
        document.documentElement.lang = target;
      });
    }
    // One button is enough: a page that is shown inside the portal follows the button of the portal.
    for (const button of document.querySelectorAll('.language-switch')) {
      button.hidden = window.parent !== window;
      button.lang = language === 'de' ? 'en' : 'de';
      button.textContent = language === 'de' ? 'English' : 'Deutsch';
    }
  }

  let loading = false;
  function load() {
    if (loading) return;
    loading = true;
    const script = document.createElement('script');
    script.src = new URL('language_de.js', BASE).href;
    // Without this file the page stays English, and the next click tries again.
    script.onerror = () => { loading = false; script.remove(); };
    document.head.append(script);
  }

  window.siteLanguage = {
    /* Called by js/language_de.js. `same`: texts that are written alike in both languages. */
    german(translations, same) {
      toGerman = new Map(Object.entries(translations).concat(same.map(text => [text, text])));
      toEnglish = new Map([...toGerman].map(([english, german]) => [german, english]));
      if (document.readyState !== 'loading') show();
    },
    choose(name) {
      try { localStorage.setItem(KEY, name); } catch { /* the browser forbids storage */ }
      show();
    },
    report: () => ({ used: [...used], missing: [...missing] }),
  };

  if (wanted() === 'de') load();
  document.addEventListener('click', event => {
    if (event.target.closest?.('.language-switch')) window.siteLanguage.choose(language === 'de' ? 'en' : 'de');
  });
  document.addEventListener('DOMContentLoaded', show);
  // The other frames of the portal, and other open pages of the site, follow the choice.
  window.addEventListener('storage', event => { if (event.key === KEY) show(); });
  // Back shows the page as it was left, which may be in the other language.
  window.addEventListener('pageshow', event => { if (event.persisted) show(); });
})();
