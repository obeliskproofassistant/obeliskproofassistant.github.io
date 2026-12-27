// The part of the DOM that js/derivation.js uses, for tests in Node. outerHTML is written as a browser writes it.
const escapeText = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
class TextNode {
  constructor(data) { this.data = String(data); }
  get outerHTML() { return escapeText(this.data); }
  get textContent() { return this.data; }
}
class ElementNode {
  constructor(tag) { this.tag = tag; this.attributes = new Map(); this.children = []; }
  setAttribute(name, value) { this.attributes.set(name, String(value)); }
  set id(value) { this.setAttribute('id', value); }
  append(...nodes) { for (const n of nodes) this.children.push(typeof n === 'object' ? n : new TextNode(n)); }
  get outerHTML() {
    const attributes = [...this.attributes].map(([k, v]) => ` ${k}="${v.replace(/&/g, '&amp;').replace(/"/g, '&quot;')}"`);
    return `<${this.tag}${attributes.join('')}>${this.children.map(c => c.outerHTML).join('')}</${this.tag}>`;
  }
  get textContent() { return this.children.map(c => c.textContent).join(''); }
}
globalThis.document = {
  createElement: tag => new ElementNode(tag),
  createTextNode: data => new TextNode(data),
  getElementById: () => null,
};
