/* try/page.js: the editor of the page try/. What it shows of a proof comes from the checker, through worker.js. */
"use strict";

const element = (id) => document.getElementById(id);
const text = element("text"), marks = element("marks"), verdictList = element("verdicts"), stateLine = element("state"), goal = element("goal");
const LONGEST = 20000;                                      // milliseconds for one question; then the checker starts again
const KEPT = "opa_try_text";

const EXAMPLES = {
  begin: `# A finished proof. Change a step and see what the checker says.
lemma and_is_symmetric : ∀z A B. z ∈ A ∧ z ∈ B ⟶ z ∈ B ∧ z ∈ A
proof
  take z A B;
  assume h : z ∈ A ∧ z ∈ B;
  show z ∈ B ∧ z ∈ A by andI (andE2 h) (andE1 h);
qed;

# Yours: what is known and what is left to show stands beside the text.
# A possible next step:  have k : x ∈ B by subE p m;
lemma inclusion_step : ∀x A B C. A ⊆ B ⟶ B ⊆ C ⟶ x ∈ A ⟶ x ∈ C
proof
  take x A B C;
  assume p q m;
`,
  inclusion: `lemma inclusion_is_transitive : ∀A B C. A ⊆ B ⟶ B ⊆ C ⟶ A ⊆ C
proof
  take A B C;
  assume p q;
  have r : ∀x. x ∈ A ⟶ x ∈ C proof
    take x;
    assume m : x ∈ A;
    show x ∈ C by subE q (subE p m);
  qed;
  show A ⊆ C by subI r;
qed;
`,
  russell: `# Russell's class: the sets that are no members of themselves
abbrevTerm Russell := {x | ¬x ∈ x};

lemma russell_is_no_set : ¬Russell set
proof
  have t : Russell set ⟶ ⊥ proof
    assume s : Russell set;
    have k : Russell ∈ Russell ⟶ ⊥ proof
      assume r : Russell ∈ Russell;
      show ⊥ by negE (andE2 (fwd (compr [Russell] [Russell]) r)) r;
    qed;
    note n = negI k;
    show ⊥ by negE n (bwd (compr [Russell] [Russell]) (andI s n));
  qed;
  show ¬Russell set by negI t;
qed;
`,
  wrong: `# This step proves something else. The statement is false; what would have to change?
lemma wrong : ∀x A B. A ⊆ B ⟶ x ∈ B ⟶ x ∈ A
proof
  take x A B;
  assume p : A ⊆ B;
  assume m : x ∈ B;
  show x ∈ A by m;
qed;
`,
  empty: `lemma my_lemma : ∀A. A ⊆ A
proof
  take A;
`,
};

/* ---- the checker ---- */

let worker, about = null, asked = 0, answered = 0, watch = 0;

function start() {
  worker = new Worker("worker.js");
  worker.onmessage = ({ data }) => {
    if (data.ready) {
      about = data.ready;
      element("theorems").textContent = about.theorems.toLocaleString("en");
      element("commit").textContent = about.commit;
      element("commit").href = `https://github.com/georgydunaev/set_theory_prover/tree/${about.commit}`;
      ask();
    } else if (data.failed) {
      say("The checker could not be loaded. Load the page again, or use a newer browser.", "refused");
      console.error(data.failed);
    } else {
      answered = data.id;
      if (answered === asked) clearTimeout(watch);
      if (data.stopped) { console.error(data.stopped); say("The checker has ended without an answer. Take the last step back.", "refused"); }
      else if (data.id === asked) show(data);
    }
  };
  worker.onerror = (event) => { console.error(event.message); say("The checker could not be started in this browser.", "refused"); };
}

function ask() {
  if (!about) return;
  asked++;
  worker.postMessage({ id: asked, source: text.value, cursor: text.selectionEnd });
  clearTimeout(watch);
  watch = setTimeout(() => {
    worker.terminate();
    about = null;
    say("The checker has worked on this for 20 seconds and was stopped. Make the last step smaller; it goes on with the next change.", "refused");
    start.again = true;
  }, LONGEST);
}

/* ---- what it says ---- */

function say(words, kind = "") {
  stateLine.textContent = words;
  stateLine.className = kind;
}

const make = (tag, className, ...content) => {
  const e = document.createElement(tag);
  if (className) e.className = className;
  e.append(...content);
  return e;
};
/* `k` in a sentence is code */
const sentence = (words) => words.split("`").map((part, i) => (i % 2 ? make("code", "", part) : part));
const lineOf = (place) => text.value.slice(0, place).split("\n").length;

function table(rows) {
  const t = make("table", "facts");
  for (const [name, formula] of rows) t.append(make("tr", "", make("th", "", name), make("td", "", formula)));
  return t;
}

function show({ verdicts, situation }) {
  const lemmas = verdicts.filter((v) => v.kind === "lemma" || v.state === "refused");
  const counted = (state) => lemmas.filter((v) => v.state === state).length;
  const refused = counted("refused"), open = counted("open"), checked = counted("checked");
  say(refused ? (refused === 1 ? "One step is refused." : `${refused} steps are refused.`)
      : open ? "Every step so far is accepted. The proof is not finished."
      : checked ? (checked === 1 ? "The proof is accepted." : `All ${checked} proofs are accepted.`) : "Write a lemma.",
      refused ? "refused" : open || !checked ? "" : "checked");

  verdictList.replaceChildren(...lemmas.map((v) => {
    const line = make("button", "line", `line ${lineOf(v.state === "refused" ? v.at : v.start)}`);
    line.type = "button";
    line.onclick = () => { text.focus(); text.setSelectionRange(v.at ?? v.start, v.to ?? v.start); scrollTo(v.at ?? v.start); ask(); };
    const sign = { checked: "✓ accepted", refused: "✗ refused", open: "… open" }[v.state];
    const item = make("li", v.state, make("div", "head", make("span", "sign", sign), " ", make("b", "", v.name), " ", line));
    if (v.state === "checked") item.append(make("div", "formula", v.statement));
    if (v.state === "refused") {
      item.append(make("p", "", ...sentence(v.problem)));
      if (v.formulas.length) item.append(table(v.formulas));
      if (v.advice) item.append(make("p", "advice", "Try: ", ...sentence(v.advice)));
    }
    return item;
  }));

  goal.replaceChildren();
  if (!situation) goal.append(make("p", "quiet", "Put the cursor inside a proof: here you see what is known there and what is left to show."));
  else {
    goal.append(make("p", "quiet", `After the step in line ${lineOf(situation.after)}` + (situation.refused ? ", which is refused" : "")));
    if (situation.facts.length) goal.append(make("h3", "", "Known"), table(situation.facts));
    if (situation.branch) goal.append(make("p", "", "The next branch begins with ", make("code", "", situation.branch)));
    if (situation.goal) goal.append(make("h3", "", "To show"), make("div", "formula", situation.goal));
    if (situation.shown) {
      if (situation.shown.length === 2)
        goal.append(make("p", "", "Shown is another formula than the statement asks for:"), table([["shown", situation.shown[0]], ["asked for", situation.shown[1]]]));
      else goal.append(make("p", "", "Shown. ", make("code", "", "qed;"), " closes it."));
    }
  }
  mark(verdicts);
}

/* the refused steps are marked in a copy of the text that lies under it */
function mark(verdicts) {
  const source = text.value, parts = [];
  let at = 0;
  for (const v of verdicts) {
    const [from, to] = v.state === "refused" ? [v.at, v.to] : [v.start, v.end];
    if (v.state !== "refused" && v.state !== "checked") continue;
    parts.push(source.slice(at, from), make("mark", v.state, source.slice(from, to)));
    at = to;
  }
  parts.push(source.slice(at) + "\n");
  marks.replaceChildren(...parts);
  follow();
}

function follow() { marks.scrollTop = text.scrollTop; marks.scrollLeft = text.scrollLeft; }

function scrollTo(place) {
  const height = parseFloat(getComputedStyle(text).lineHeight);
  text.scrollTop = Math.max(0, (lineOf(place) - 4) * height);
}

/* ---- the editor ---- */

let waiting = 0;
function later(milliseconds) { clearTimeout(waiting); waiting = setTimeout(ask, milliseconds); }

function changed() {
  marks.replaceChildren(text.value + "\n");
  follow();
  try { localStorage.setItem(KEPT, text.value); } catch { /* a browser that keeps nothing */ }
  if (start.again) { start.again = false; start(); }
  later(250);
}

/* [WHY] execCommand, although old, is the only way that keeps the browser's own "undo" */
function write(words, all = false) {
  text.focus();
  if (all) text.select();
  if (!document.execCommand("insertText", false, words)) {
    text.setRangeText(words, text.selectionStart, text.selectionEnd, "end");
    changed();
  }
}

text.addEventListener("input", changed);
text.addEventListener("scroll", follow);
document.addEventListener("selectionchange", () => { if (document.activeElement === text) later(120); });
for (const button of document.querySelectorAll("#signs button")) {
  button.addEventListener("mousedown", (event) => event.preventDefault());      // the cursor stays in the text
  button.addEventListener("click", () => write(button.dataset.write || button.textContent));
}
element("example").addEventListener("change", (event) => {
  if (event.target.value) write(EXAMPLES[event.target.value], true);
  event.target.value = "";
  text.setSelectionRange(text.value.length, text.value.length);
});
element("save").addEventListener("click", () => {
  if (!about) return;
  const link = make("a");
  link.href = URL.createObjectURL(new Blob([asFile(text.value, about.signs)], { type: "text/plain" }));
  link.download = "my_proofs.mktd1";
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 1000);
});

let kept = null;
try { kept = localStorage.getItem(KEPT); } catch { /* as above */ }
text.value = kept && kept.trim() ? kept : EXAMPLES.begin;
text.setSelectionRange(text.value.trimEnd().length, text.value.trimEnd().length);
marks.replaceChildren(text.value + "\n");
start();
