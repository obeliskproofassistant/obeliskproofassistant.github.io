/* try/proof_text.js: what the page try/ knows about a text in the language of MKTD1A: its steps, its signs and the wording of a refusal.
   It judges no proof: each verdict is an answer of the checker (checker_host.js). Also used by tests/test_try_page.py in Node.
   Made by hand. checker.wasm, library.bin.gz, checker_host.js and checker.json come from set_theory_prover/tools/browser_checker.py.

   [WHY] The steps are found as tools/mktd1_session.py of set_theory_prover finds them, which says more about it. */
"use strict";

/* ---- signs: `signs` is that of checker.json, sign -> ASCII form ---- */

function inAscii(text, signs) {
  for (const [sign, word] of Object.entries(signs)) text = text.replaceAll(sign, ` ${word} `);
  return text.split(/\s+/).filter(Boolean).join(" ").replaceAll("( ", "(").replaceAll(" )", ")");
}

/* the same text with its lines and its comments, as a file for ./obelisk check */
function asFile(text, signs) {
  const all = new RegExp(`(\\S?)(${Object.keys(signs).join("|")})(?=(\\S?))`, "g");
  let out = text, before;
  do {                                                      // two signs side by side need a second round
    before = out;
    out = out.replace(all, (_, left, sign, right) =>
      left + (left && !"([{".includes(left) ? " " : "") + signs[sign] + (right && !")]},;".includes(right) ? " " : ""));
  } while (out !== before);
  return /^\s*(#.*\s+)*theory\b/.test(out) ? out : "theory MKTD1A;\n\n" + out;
}

function inSigns(formula, signs) {
  const signOf = new Map([["EmptySet", "∅"]]);
  for (const [sign, word] of Object.entries(signs)) if (word !== "0" && !signOf.has(word)) signOf.set(word, sign);
  signOf.set("-->", "⟶").set("<-->", "⟷");
  const escaped = [...signOf.keys()].filter((w) => !/^[a-z]+$/i.test(w)).sort((a, b) => b.length - a.length)
    .map((w) => w.replace(/[.*+?^${}()|[\]\\/]/g, "\\$&"));
  const words = new RegExp(`${escaped.join("|")}|(?<![\\w'\\\\])(?:in|forall|exists|Bot|EmptySet)(?![\\w'!])`, "g");
  return formula.replace(words, (w) => signOf.get(w)).replace(/([∀∃¬]) /g, "$1").replaceAll("( CIF ", "(CIF ").replaceAll(" FI )", " FI)");
}

/* ---- steps ---- */

const DECLARATION = /^(theory|lemma|rule|definition|defAlias|abbrevTerm|abbrevFm|section|subsection)\b/;

/* The pieces between semicolons, without comments: { text, start, end, closed }; closed: its semicolon is there. start and end are places in the source. */
function piecesOf(source) {
  const pieces = [];
  let text = "", start = -1, quoted = false, comment = false;
  const finish = (end, closed) => {
    if (start >= 0) pieces.push({ text: text.trim(), start, end, closed });
    text = ""; start = -1;
  };
  for (let i = 0; i < source.length; i++) {
    const c = source[i];
    if (comment) comment = c !== "\n";
    if (comment) continue;
    if (c === '"') quoted = !quoted;
    if (c === "#" && !quoted) { comment = true; continue; }
    if (c === ";" && !quoted) { finish(i + 1, true); continue; }
    if (start < 0 && !/\s/.test(c)) start = i;
    text += c;
  }
  finish(source.trimEnd().length, false);
  return pieces;
}

/* "have r : B proof take x" is two steps: the block is open before its first step is there */
function stepsOf(source, piece) {
  const steps = [], opening = /\sproof(?=\s|$)/g;
  let rest = piece.text, start = piece.start;
  for (let m; (m = opening.exec(rest)); opening.lastIndex = 0) {
    // the same place in the source, where comments may stand between
    const word = /\sproof(?=[\s#]|$)/g;
    word.lastIndex = start;
    const at = word.exec(source).index + 6, after = rest.slice(m.index + 6).trim();
    steps.push({ text: rest.slice(0, m.index + 6).trim(), start, end: at, closed: true, opens: true });
    if (!after) return steps;
    rest = " " + after;
    start = at + source.slice(at).search(new RegExp(after[0].replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
  }
  steps.push({ ...piece, text: rest.trim(), start });
  return steps;
}

/* The declarations of a text: { kind, steps, complete }; complete: its last qed is there, or it has no proof. */
function declarationsOf(source) {
  const declarations = [];
  let open = null, depth = 0;
  for (const piece of piecesOf(source)) {
    if (!open || DECLARATION.test(piece.text)) {
      open = { kind: (DECLARATION.exec(piece.text) || [""])[0], steps: [], complete: false };
      declarations.push(open);
      depth = 0;
    }
    const proof = open.kind === "lemma" || open.kind === "rule";
    const steps = open.kind === "rule" ? [piece] : stepsOf(source, piece);
    open.steps.push(...steps);
    for (const step of steps) {
      if (/^qed\b/.test(step.text)) depth--;
      else if (/\sproof(\s|$)/.test(step.text) || /^(part|case\s+\S+)$/.test(step.text)) depth++;
    }
    if (proof ? depth === 0 && /^qed\b/.test(piece.text) && piece.closed : piece.closed) {
      open.complete = true;
      open = null;
    }
  }
  return declarations;
}

/* The first n steps of a declaration as the checker takes them. [WHY] It opens a lemma without the word proof, a file needs the word. */
function requestOf(declaration, n, signs) {
  return declaration.steps.slice(0, n).map((step, i) => {
    const text = inAscii(step.text, signs);
    return i === 0 && declaration.kind === "lemma" ? text.replace(/\sproof$/, "") : text;
  }).join("; ");
}

/* ---- a refusal in words: the rows of MKTD1_WORDINGS in set_theory_prover/tools/error_messages.py, from checker.json ---- */

function explain(message, about) {
  const plain = message.replace(/\x1b\[[0-9;]*m|\\\^\[\[[0-9;]*m|\\027\[[0-9;]*m/g, "").replace(/^session: /, "");
  const first = plain.split("\n")[0], placed = /^[^\s,:]+(?:, \w+ [\w']+)*: (.*)/.exec(first) || /^rule [^\s:]+: (.*)/.exec(first);
  const rest = placed ? placed[1] : first, whole = rest + plain.slice(first.length);
  const step = /^(?:(?:have|note|obtain|assume) [\w']+|show|cases)\b/.exec(rest), what = step ? step[0] : "";
  const lines = [...plain.matchAll(/^ *(expected|found|rule|fact): +(.*)$/gm)].map((m) => [{ rule: "the rule", fact: "the fact" }[m[1]] || m[1], m[2].trim()]);
  for (const row of about.wordings) {
    const m = new RegExp(row.pattern).exec(whole);
    if (!m) continue;
    const problem = row.problem.replace(/\{(what|\d)\}/g, (_, k) => (k === "what" ? what : m[Number(k)]));
    const formulas = row.formulas === null ? lines : row.formulas.map(([label, n]) => [label, m[n].replace(/\[([^\]@]+)@[^\]]*\]/g, "$1")]);
    return { problem, formulas, advice: row.advice };
  }
  const unknown = /unknown justification (\S+)/.exec(rest), name = unknown ? unknown[1] : rest.split(/\s/)[0];
  if (Object.hasOwn(about.forms, name) && (unknown || rest === name || /^\s*[[{D]/.test(rest.slice(name.length))))
    return { problem: `\`${name}\` stands here with other arguments than it needs.`, formulas: [["write", about.forms[name]]], advice: "" };
  if (unknown)
    return { problem: `\`${name}\` is no fact of this proof, no rule and no theorem that this page knows, or it has the wrong number of arguments.`, formulas: [],
             advice: "look at the spelling, and at the list of what is known before the step." };
  const needs = Object.entries(about.needs).find(([sign]) => rest.includes(sign));
  if (needs) return { problem: "A rule is used with a fact of another form than it needs.", formulas: [["needs a fact", needs[1]]], advice: "" };
  const unread = /cannot read the (formula|class) (.*?): (Unexpected .*|.*)$/.exec(rest);
  if (unread) return { problem: `The ${unread[1]} cannot be read: ${unread[3].replace(/\.$/, "")}.`, formulas: [["formula", unread[2]]], advice: "" };
  return { problem: rest.replace(/\b\w+(?:Err|Error|Exn) "(.*)"$/, "$1"), formulas: lines, advice: "" };
}

/* ---- the verdicts on a text ---- */

/* newHost gives a checker that has read the library and nothing else.
   [WHY] A theorem that is checked stays in the checker. So each verdict is asked from a checker that has read exactly the accepted declarations
   before it: after a change higher up it begins again, and nothing that was erased can be cited. */
class Examiner {
  constructor(newHost, about) {
    this.newHost = newHost;
    this.about = about;
    this.host = null;
    this.read = [];                     // the requests that the checker has accepted and keeps
    this.known = new Map();             // earlier verdicts
  }

  ask(accepted, request) {
    const key = JSON.stringify([accepted, request]);
    if (this.known.has(key)) return this.known.get(key);
    if (!this.host || this.read.length !== accepted.length || this.read.some((r, i) => r !== accepted[i])) {
      this.host = null;
      const host = this.newHost();
      for (const r of accepted) host.ask(r);
      this.host = host;
      this.read = [...accepted];
    }
    let answer;
    try {
      answer = this.host.ask(request);
    } catch (error) {
      this.host = null;                 // a program that has ended cannot go on
      throw error;
    }
    if (answer[0][0] === "CHECKED" || answer[0][0] === "DONE") this.read.push(request);
    if (this.known.size > 2000) this.known.clear();
    this.known.set(key, answer);
    return answer;
  }

  /* the verdict on each declaration, and the situation at the place `cursor` of the text */
  examine(source, cursor) {
    const { signs } = this.about, accepted = [], verdicts = [];
    let situation = null;
    for (const declaration of declarationsOf(source)) {
      const { steps, kind } = declaration, n = steps.length, first = steps[0], last = steps[n - 1];
      const verdict = { kind, start: first.start, end: last.end, name: (/^lemma\s+([^\s:]+)/.exec(first.text) || [])[1] || "" };
      verdicts.push(verdict);
      // steps without their semicolon are still being written
      const written = last.closed ? n : n - 1;
      if (cursor >= first.start) situation = this.situation(declaration, accepted, cursor, written);
      const refuse = (step, problem, advice = "", formulas = []) =>
        Object.assign(verdict, { state: "refused", at: step.start, to: step.end, problem, advice, formulas });
      if (!kind) { refuse(first, "No proof is open here.", "begin with `lemma NAME : FORMULA`, then `proof`."); continue; }
      if (written === 0) { verdict.state = "open"; continue; }
      if (kind === "lemma" && !first.opens) { refuse(first, "The word `proof` is missing after the statement.", "write `lemma NAME : FORMULA proof`, without a semicolon between them."); continue; }
      const request = requestOf(declaration, written, signs), answer = this.ask(accepted, request);
      const keyword = answer[0][0];
      if (keyword === "REFUSED") {
        // the first step that is refused; what comes before it is accepted
        let low = 1, high = written;
        while (kind === "lemma" && low < high) {
          const middle = (low + high) >> 1;
          if (this.ask(accepted, requestOf(declaration, middle, signs))[0][0] === "REFUSED") high = middle; else low = middle + 1;
        }
        const message = kind === "lemma" ? this.ask(accepted, requestOf(declaration, low, signs))[0][1] : answer[0][1];
        const { problem, advice, formulas } = explain(message, this.about);
        refuse(kind === "lemma" ? steps[low - 1] : first, problem, advice, formulas.map(([label, f]) => [label, label === "write" ? f : inSigns(f, signs)]));
      } else if (keyword === "CHECKED") {
        Object.assign(verdict, { state: "checked", statement: inSigns(answer[0][2], signs) });
        accepted.push(request);
      } else if (keyword === "DONE") {
        verdict.state = "accepted";
        accepted.push(request);
      } else verdict.state = "open";
    }
    return { verdicts, situation };
  }

  /* what is known and what is left to show after the last complete step before the cursor; null outside a proof */
  situation(declaration, accepted, cursor, written) {
    const { steps, kind } = declaration, { signs } = this.about;
    if (kind !== "lemma" || !steps[0].opens || cursor < steps[0].end) return null;
    let n = steps.filter((step, i) => i < written && step.end <= cursor).length;
    if (declaration.complete && n === steps.length) {
      if (cursor > steps[n - 1].end) return null;
      n--;                                                  // at the last qed: what it closes
    }
    const answer = this.ask(accepted, requestOf(declaration, n, signs)), refused = answer[0][0] === "REFUSED";
    const get = (keyword) => answer.find((line) => line[0] === keyword);
    const shown = get("SHOWN"), goal = get("TOSHOW"), branch = get("BRANCH");
    return { after: steps[n - 1].start, refused,
             facts: answer.filter((line) => line[0] === "FACT").map((line) => [line[1], inSigns(line[2], signs)]),
             goal: goal ? inSigns(goal[1], signs) : null,
             branch: branch ? (branch[1] === "case" ? "case h;" : "part;") : null,
             shown: shown ? shown.slice(1).filter(Boolean).map((f) => inSigns(f, signs)) : null };
  }
}

if (typeof module !== "undefined") module.exports = { inAscii, inSigns, asFile, piecesOf, declarationsOf, requestOf, explain, Examiner };
