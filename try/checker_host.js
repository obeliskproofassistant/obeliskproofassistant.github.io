/* program/browser/checker_host.js: runs the checker of MKTD1A that MLton has compiled to WebAssembly (tools/browser_checker.py), in a
   web page and, when the page is made, in Node. It gives the program its input, its output and, in Node, the files of the library.
   It decides nothing about a proof: each answer is the text that program/mktd1/theories/mktd1_session.ML prints.

   [WHY] Our own few functions of the interface WASI instead of node:wasi: Node 22 crashes in path_open when the memory is large, and a
   page needs them anyway. */
"use strict";

const BAD_DESCRIPTOR = 8, NOT_FOUND = 44;
const REGULAR_FILE = 4, CHARACTER_DEVICE = 2, DIRECTORY = 3;

class CheckerHost {
  /* module: a WebAssembly.Module; files: path -> Uint8Array, what the program may open */
  constructor(module, files = new Map()) {
    this.files = files;
    this.input = new Uint8Array(0);
    this.output = [];
    this.open = new Map([[0, {}], [1, {}], [2, {}], [3, { folder: true }]]);
    this.instance = new WebAssembly.Instance(module, { wasi_snapshot_preview1: this.functions() });
  }

  get bytes() { return new Uint8Array(this.instance.exports.memory.buffer); }
  get view() { return new DataView(this.instance.exports.memory.buffer); }

  /* the library is read: every file, each proof checked; then the memory can be kept */
  load() {
    this.instance.exports._initialize();
    this.instance.exports.load();
    return this.bytes.slice();
  }

  /* continues with a memory that load() has given, as packed() writes it: no file is needed any more */
  restore(pack) {
    const head = new DataView(pack.buffer, pack.byteOffset), pages = head.getUint32(0, true), count = head.getUint32(4, true);
    const memory = this.instance.exports.memory;
    this.bytes.fill(0);                                    // what a new instance begins with
    if (memory.buffer.byteLength < pages * 65536) memory.grow(pages - memory.buffer.byteLength / 65536);
    let from = 8 + 8 * count;
    for (let i = 0; i < count; i++) {
      const to = head.getUint32(8 + 8 * i, true), length = head.getUint32(12 + 8 * i, true);
      this.bytes.set(pack.subarray(from, from + length), to);
      from += length;
    }
    return this;
  }

  /* one request of mktd1_session.ML; gives the lines of the answer, each as [KEYWORD, field, ...] */
  ask(text) {
    this.input = new TextEncoder().encode(asStringOfSml(text) + "\n");
    this.output = [];
    this.instance.exports.answer();
    const lines = this.printed().split("\n");
    if (!lines.includes("END")) throw new Error("the checker gave no complete answer");
    return lines.slice(0, lines.indexOf("END")).filter((l) => /^[A-Z]+( |$)/.test(l)).map((l) => {
      const space = l.indexOf(" ");
      return space < 0 ? [l] : [l.slice(0, space), ...fromStringOfSml(l.slice(space + 1)).split("\t")];
    });
  }

  printed() {
    const all = new Uint8Array(this.output.reduce((n, b) => n + b.length, 0));
    let at = 0;
    for (const b of this.output) { all.set(b, at); at += b.length; }
    return new TextDecoder().decode(all);
  }

  functions() {
    const host = this;
    const answer = (f) => (...a) => f(host.view, ...a) || 0;
    const write8 = (view, at, n) => view.setBigUint64(at, BigInt(n), true);
    const pieces = (view, list, count) => Array.from({ length: count }, (_, i) =>
      [view.getUint32(list + 8 * i, true), view.getUint32(list + 8 * i + 4, true)]);
    const path = (at, n) => new TextDecoder().decode(host.bytes.subarray(at, at + n));
    const typeOf = (file) => file.folder ? DIRECTORY : file.data ? REGULAR_FILE : CHARACTER_DEVICE;
    return {
      environ_sizes_get: answer((v, count, size) => { v.setUint32(count, 0, true); v.setUint32(size, 0, true); }),
      environ_get: answer(() => 0),
      clock_time_get: answer((v, id, precision, at) => write8(v, at, Math.round(Date.now() * 1e6))),
      fd_prestat_get: answer((v, fd, at) => {
        if (fd !== 3) return BAD_DESCRIPTOR;
        v.setUint32(at, 0, true); v.setUint32(at + 4, 1, true);
      }),
      fd_prestat_dir_name: answer((v, fd, at) => { host.bytes[at] = 47; }),       // the folder "/"
      fd_fdstat_get: answer((v, fd, at) => {
        const file = host.open.get(fd);
        if (!file) return BAD_DESCRIPTOR;
        host.bytes.fill(0, at, at + 24);
        v.setUint8(at, typeOf(file)); write8(v, at + 8, 0xffffffffffn); write8(v, at + 16, 0xffffffffffn);
      }),
      fd_fdstat_set_flags: answer(() => 0),
      fd_filestat_get: answer((v, fd, at) => {
        const file = host.open.get(fd);
        if (!file) return BAD_DESCRIPTOR;
        host.bytes.fill(0, at, at + 64);
        v.setUint8(at + 16, typeOf(file)); write8(v, at + 32, file.data ? file.data.length : 0);
      }),
      path_open: answer((v, folder, follow, at, n, oflags, rights, inherited, flags, result) => {
        const name = path(at, n), create = oflags & 1;
        if (!host.files.has(name) && !create) return NOT_FOUND;
        const file = { name, data: create ? new Uint8Array(0) : host.files.get(name), position: 0 };
        let fd = 4;
        while (host.open.has(fd)) fd++;
        host.open.set(fd, file);
        v.setUint32(result, fd, true);
      }),
      path_unlink_file: answer(() => 0),
      fd_close: answer((v, fd) => (host.open.delete(fd) ? 0 : BAD_DESCRIPTOR)),
      fd_seek: answer((v, fd, offset, whence, at) => {
        const file = host.open.get(fd);
        if (!file || !file.data) return 70;                                           // no place in a stream
        file.position = Number(offset) + [0, file.position, file.data.length][whence];
        write8(v, at, file.position);
      }),
      fd_read: answer((v, fd, list, count, at) => {
        const file = host.open.get(fd);
        if (!file) return BAD_DESCRIPTOR;
        let read = 0;
        for (const [to, n] of pieces(v, list, count)) {
          const part = fd === 0 ? host.input.subarray(0, n) : file.data.subarray(file.position, file.position + n);
          host.bytes.set(part, to);
          if (fd === 0) host.input = host.input.subarray(part.length); else file.position += part.length;
          read += part.length;
        }
        v.setUint32(at, read, true);
      }),
      fd_write: answer((v, fd, list, count, at) => {
        if (!host.open.has(fd)) return BAD_DESCRIPTOR;
        let written = 0;
        for (const [from, n] of pieces(v, list, count)) {
          if (fd === 1 || fd === 2) host.output.push(host.bytes.slice(from, from + n));
          written += n;                                       // what goes to another file is an example of errorhandling.ML, and is dropped
        }
        v.setUint32(at, written, true);
      }),
      proc_exit: (code) => { throw new Error(`the checker has ended (${code}): ${host.printed().slice(-300)}`); },
    };
  }
}

/* A memory without its zeros: the number of its pages and of its pieces, where each piece stands and how long it is, and the pieces.
   [WHY] Of several hundred megabytes that the library has needed, four are in use afterwards. */
function packed(memory) {
  const block = 4096, pieces = [];
  for (let at = 0; at < memory.length; at += block) {
    if (!memory.subarray(at, at + block).some((b) => b !== 0)) continue;
    const last = pieces[pieces.length - 1];
    if (last && last[0] + last[1] === at) last[1] += block; else pieces.push([at, block]);
  }
  const out = new Uint8Array(8 + 8 * pieces.length + pieces.reduce((n, p) => n + p[1], 0)), head = new DataView(out.buffer);
  head.setUint32(0, memory.length / 65536, true);
  head.setUint32(4, pieces.length, true);
  let to = 8 + 8 * pieces.length;
  pieces.forEach(([at, length], i) => {
    head.setUint32(8 + 8 * i, at, true);
    head.setUint32(12 + 8 * i, length, true);
    out.set(memory.subarray(at, at + length), to);
    to += length;
  });
  return out;
}

/* as String.toString of Standard ML writes a text, and back */
function asStringOfSml(text) {
  let out = "";
  for (const b of new TextEncoder().encode(text))
    out += b === 34 ? '\\"' : b === 92 ? "\\\\" : b >= 32 && b < 127 ? String.fromCharCode(b) : "\\" + String(b).padStart(3, "0");
  return out;
}

function fromStringOfSml(text) {
  const bytes = [], named = { a: 7, b: 8, t: 9, n: 10, v: 11, f: 12, r: 13 };
  for (let i = 0; i < text.length; i++) {
    if (text[i] !== "\\") bytes.push(...(text.charCodeAt(i) < 128 ? [text.charCodeAt(i)] : new TextEncoder().encode(text[i])));
    else if (/\d/.test(text[i + 1])) { bytes.push(Number(text.slice(i + 1, i + 4))); i += 3; }
    else if (text[i + 1] === "^") { bytes.push(text.charCodeAt(i + 2) - 64); i += 2; }
    else { bytes.push(named[text[i + 1]] ?? text.charCodeAt(i + 1)); i++; }
  }
  return new TextDecoder().decode(new Uint8Array(bytes));
}

if (typeof module !== "undefined") module.exports = { CheckerHost, packed, asStringOfSml, fromStringOfSml };
