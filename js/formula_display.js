// Both generated outlines use this script. Keep local formula anchors inside
// the portal outline and open the linked reference pages in the full window.
if (window.self !== window.top && window.name === 'portal-outline') {
  document.documentElement.classList.add('embedded-outline');
  const base = document.createElement('base');
  base.target = '_top';
  document.head.append(base);
  for (const anchor of document.querySelectorAll('a[href^="#"]')) {
    anchor.target = '_self';
  }
}

// Outlines: a click on (...) in "Proof. (...) QED." loads the page with the proof and shows its
// element #proof in place; "Proof." folds it again. Without this script, with a modifier key, from a
// local file and for a very long proof, (...) is an ordinary link to that page.
const LONG_PROOF = 500000;  // characters of the page

// Prepare a part of the fetched page at url for this page: links keep their targets, ids get a prefix.
function moveTo(part, page, url, prefix) {
  const tips = page.querySelectorAll('.sym-tips span');
  for (const anchor of part.querySelectorAll('a[href]')) {
    const href = anchor.getAttribute('href');
    if (anchor.dataset.tip) anchor.title = tips[anchor.dataset.tip]?.textContent ?? '';
    if (href.startsWith('#') && part.querySelector('#' + CSS.escape(href.slice(1)))) {
      anchor.setAttribute('href', '#' + prefix + href.slice(1));
      anchor.target = '_self';
    } else {
      anchor.href = new URL(href, url).href;
    }
  }
  for (const element of part.querySelectorAll('[id]')) element.id = prefix + element.id;
}

async function unfoldProof(link) {
  const response = await fetch(link.href);
  if (!response.ok) throw new Error(response.statusText);
  const text = await response.text();
  if (text.length > LONG_PROOF) throw new Error('long proof');
  const page = new DOMParser().parseFromString(text, 'text/html');
  const proof = page.getElementById('proof');
  if (!proof) throw new Error('no proof on the page');
  const row = link.closest('.ol-proof');
  moveTo(proof, page, response.url, row.parentElement.id + '--');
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

// Derivation pages: a name such as §12 links to its entry (#f12) in the list at the end. A click opens the
// text of the entry after the name, a second click folds it. Without this script, or with a modifier key,
// the name is an ordinary link to the entry.
document.addEventListener('click', event => {
  const link = event.target.closest?.('.derivation a[href^="#"]');
  if (!link || event.button || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  const id = link.getAttribute('href').slice(1);
  if (!/(^|--)f\d+$/.test(id)) return;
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
