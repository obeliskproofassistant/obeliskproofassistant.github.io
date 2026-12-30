// The part of the DOM that js/derivation.js and linkAscii of js/formula_display.js use, for tests in Node. outerHTML is
// written as a browser writes it.
const escapeText = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
class TextNode {
  constructor(data) { this.data = String(data); }
  get outerHTML() { return escapeText(this.data); }
  get textContent() { return this.data; }
  cloneNode() { return new TextNode(this.data); }
}
// The selectors in use: [name], tag[name^="start"] and .class.
function matcher(selector) {
  if (selector.startsWith('.')) return e => (e.getAttribute('class') ?? '').split(' ').includes(selector.slice(1));
  const [, tag, name, start] = /^(\w*)\[([\w-]+)(?:\^="([^"]*)")?\]$/.exec(selector);
  return e => (!tag || e.tag === tag) && e.attributes.has(name) && e.attributes.get(name).startsWith(start ?? '');
}
class ElementNode {
  constructor(tag) { this.tag = tag; this.attributes = new Map(); this.children = []; }
  setAttribute(name, value) { this.attributes.set(name, String(value)); }
  getAttribute(name) { return this.attributes.get(name) ?? null; }
  set id(value) { this.setAttribute('id', value); }
  get id() { return this.getAttribute('id') ?? ''; }
  get dataset() { return new Proxy({}, { get: (_, name) => this.attributes.get('data-' + name) }); }
  get childNodes() { return this.children; }
  replaceChildren(...nodes) { this.children = []; this.append(...nodes); }
  cloneNode() {
    const copy = new ElementNode(this.tag);
    copy.attributes = new Map(this.attributes);
    copy.append(...this.children.map(c => c.cloneNode()));
    return copy;
  }
  querySelectorAll(selector) {
    const matches = matcher(selector);
    return this.children.filter(c => c instanceof ElementNode)
      .flatMap(c => [...(matches(c) ? [c] : []), ...c.querySelectorAll(selector)]);
  }
  append(...nodes) { for (const n of nodes) this.children.push(typeof n === 'object' ? n : new TextNode(n)); }
  get outerHTML() {
    const attributes = [...this.attributes].map(([k, v]) => ` ${k}="${v.replace(/&/g, '&amp;').replace(/"/g, '&quot;')}"`);
    return `<${this.tag}${attributes.join('')}>${this.children.map(c => c.outerHTML).join('')}</${this.tag}>`;
  }
  get textContent() { return this.children.map(c => c.textContent).join(''); }
  set textContent(text) { this.replaceChildren(text); }
}
globalThis.document = {
  createElement: tag => new ElementNode(tag),
  createTextNode: data => new TextNode(data),
  getElementById: () => null,
};
