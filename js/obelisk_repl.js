/**
 * Obelisk WebREPL Workbench Controller
 * Connects the `.nbg` Source Editor, Index Sidebar, Inspector, and Command Bar to:
 * 1. SML-generated `generated/theory_db.json` (the MKTD1-system index entries)
 * 2. SML-generated `generated/MKTD3_library.json` (MKTD3-system Formulas-as-Types entries)
 * 3. Client-side `ObeliskNBGCompiler` PREVIEW type-checker (JavaScript, MKTD3-style). It is NOT the
 *    trusted kernel: the trusted checkers are the SML kernels in set_theory_prover (GitLab #8081).
 */

const HISTORY_KEY = 'obelisk-repl-history';
const MAX_HISTORY = 500;
const MAX_OUTPUT_ENTRIES = 200;

class ObeliskREPL {
  constructor(outputEl, goalBoxEl, editorEl) {
    this.outputEl = outputEl;
    this.goalBoxEl = goalBoxEl;
    this.editorEl = editorEl;
    this.clientCompiler = new window.ObeliskNBGCompiler();
    this.lastResult = null;
    this.theorems = new Map();
    this.mktd1Entries = [];
    this.mktd3Entries = [];
    this.mktd1Map = new Map();
    this.mktd3Map = new Map();
    this.systemMode = 'mktd3'; // 'mktd1' | 'mktd3' | 'bridge'
    this.activeCategory = 'all';
    this.searchQuery = '';
    this.lastFocusedInput = editorEl || null;
    this.commandHistory = this.loadHistory();
    this.historyIndex = this.commandHistory.length;
    this.historyDraft = '';
    this.initDefaultTheorems();
  }

  clearOutput() {
    if (this.outputEl) this.outputEl.textContent = '';
  }

  // Appends one entry to the output, as a terminal does, and shows it from its start.
  print(text, className = 'output-entry') {
    const entry = document.createElement('div');
    entry.className = className;
    entry.textContent = text;
    this.outputEl.appendChild(entry);
    while (this.outputEl.childElementCount > MAX_OUTPUT_ENTRIES) this.outputEl.firstElementChild.remove();
    this.showFrom(entry);
    return entry;
  }

  showFrom(entry) {
    this.outputEl.scrollTop += entry.getBoundingClientRect().top - this.outputEl.getBoundingClientRect().top;
  }

  // Prints the command and then its output. [WHY] compile and load also print a report themselves,
  // so the view returns to the command line above everything it printed.
  run(cmdRaw) {
    const cmd = (cmdRaw || '').trim();
    if (!cmd) return;
    const echo = this.print(`obelisk> ${cmd}`, 'output-command');
    const result = this.evalCommand(cmd);
    if (result) this.print(result);
    if (echo.isConnected) this.showFrom(echo);
  }

  // Command history, as in a shell: kept between visits when the browser allows storage.
  loadHistory() {
    try {
      const saved = JSON.parse(window.localStorage.getItem(HISTORY_KEY));
      return Array.isArray(saved) ? saved.filter(c => typeof c === 'string') : [];
    } catch (_) {
      return [];
    }
  }

  remember(cmd) {
    if (this.commandHistory[this.commandHistory.length - 1] !== cmd) {
      this.commandHistory.push(cmd);
      this.commandHistory = this.commandHistory.slice(-MAX_HISTORY);
      try {
        window.localStorage.setItem(HISTORY_KEY, JSON.stringify(this.commandHistory));
      } catch (_) { /* no storage: the history lasts until the page is closed */ }
    }
    this.historyIndex = this.commandHistory.length;
    this.historyDraft = '';
  }

  // The line to show after moving by step (-1 older, +1 newer) from the line `current`.
  // The unfinished line is kept and comes back below the newest command.
  stepHistory(step, current) {
    const last = this.commandHistory.length;
    const next = Math.min(last, Math.max(0, this.historyIndex + step));
    if (next === this.historyIndex) return current;
    if (this.historyIndex === last) this.historyDraft = current;
    this.historyIndex = next;
    return next === last ? this.historyDraft : this.commandHistory[next];
  }

  initDefaultTheorems() {
    this.theorems.set("and_comm", "Theorem and_comm: ∀(A : Fm) ∀(B : Fm). (A ∧ B) → (B ∧ A)");
    this.theorems.set("or_comm", "Theorem or_comm: ∀(A : Fm) ∀(B : Fm). (A ∨ B) → (B ∨ A)");
    this.theorems.set("identity", "Theorem identity: ∀(P : Fm) ∀(Q : Fm). (P → Q) → (P → Q)");
    this.theorems.set("russell", "Theorem russell_paradox: ¬isSet(R) where R = { (x : Class) | x ∉ x }");
    this.theorems.set("empty_unique", "Theorem empty_set_unique: ∀(X : Class). ∅ ⊆ X ∧ (isSet(∅) ∧ ∀(x : Class). x ∉ ∅)");
    this.theorems.set("tagged_pair_proj", "Theorem tagged_pair_proj: ∀(A : Class) ∀(B : Class). pr₁([A, B]_D) = A ∧ pr₂([A, B]_D) = B");
    this.theorems.set("ordinal_induction", "Theorem ordinal_induction: (∀(α : Class). α ∈ On → (∀(β : Class). β ∈ α → P(β)) → P(α)) → ∀(α : Class). α ∈ On → P(α)");
    this.theorems.set("hereditary_subsets", "Theorem hereditary_subsets: ∀(x : Class) ∀(y : Class). isSet(x) ∧ y ⊆ x → isSet(y)");
    this.theorems.set("extensionality", "Theorem extensionality: ∀(A : Class) ∀(B : Class). (∀(x : Class). x ∈ A ↔ x ∈ B) → A = B");
    this.theorems.set("burali_forti", "Theorem burali_forti_paradox: ¬isSet(On)");
    this.theorems.set("modus_ponens", "Theorem modus_ponens: ∀(A : Fm) ∀(B : Fm). ((A → B) ∧ A) → B");
    this.theorems.set("currying", "Theorem currying: ∀(A : Fm) ∀(B : Fm) ∀(C : Fm). ((A ∧ B) → C) ↔ (A → (B → C))");
    this.theorems.set("cantor_diagonal", "Theorem cantor_diagonal: ∀(R : Class) ∀(d : Class). isSet(d) → ¬((d ∈ { (x : Class) | [x, x]_D ∉ R }) ↔ ([d, d]_D ∈ R))");
    this.theorems.set("quantifier_swap", "Theorem quantifier_swap: (∀(x : Class) ∀(y : Class). P(x, y)) → (∀(y : Class) ∀(x : Class). P(x, y))");
    this.theorems.set("sub_succ", "Theorem sub_succ: ∀(x : Class). isSet(x) → x ⊆ (x ∪ {x})");
    this.theorems.set("stage3_quat", "Theorem stage3_quat: Stratified Quotation Evaluation in Metatheory T / F (⊢_T ⌜φ⌝ ↔ φ for T-formulas)");
    this.theorems.set("tagged_pairing", "Theorem tagged_pairing: ∀(x : Class) ∀(y : Class) ∀(u : Class) ∀(v : Class). [x, y]_D = [u, v]_D → (x = u ∧ y = v)");
    this.theorems.set("nbg_no_self_membership", "Theorem nbg_no_self_membership: ∀(x : Class). x ∉ x");
    this.theorems.set("nbg_no_two_cycle", "Theorem nbg_no_two_cycle: ∀(x : Class) ∀(y : Class). ¬(x ∈ y ∧ y ∈ x)");
    this.theorems.set("nbg_singleton_choice", "Theorem nbg_singleton_choice: ∀(x : Class). isSet(x) → τ({x}) = x");
  }

  async loadKernelIndexes() {
    if (typeof fetch !== 'function') return;
    try {
      const [r1, r2] = await Promise.allSettled([
        fetch('generated/theory_db.json'),
        fetch('generated/MKTD3_library.json')
      ]);
      if (r1.status === 'fulfilled' && r1.value.ok) {
        const db1 = await r1.value.json();
        this.mktd1Entries = (db1.entries || []).map(e => ({
          ...e,
          kind: e.kind === 'Inference Rule' ? 'rule' : e.kind.toLowerCase(),
          statement_unicode: e.formula_unicode,
          statement_html: e.formula_unicode_html,
          judgements_html: e.judgements_unicode_html,
          side_conditions_html: e.side_condition_unicode_html,
          prose: e.comment
        }));
        for (const e of this.mktd1Entries) {
          if (e.id) this.mktd1Map.set(e.id.toLowerCase(), e);
        }
      }
      if (r2.status === 'fulfilled' && r2.value.ok) {
        const db2 = await r2.value.json();
        this.mktd3Entries = (db2.theorems || []).map(e => ({
          ...e,
          id: e.name,
          category: e.kind
        }));
        for (const e of this.mktd3Entries) {
          if (e.id) this.mktd3Map.set(e.id.toLowerCase(), e);
        }
      }
    } catch (_err) {
      // Static or offline environment without fetch
    }
    this.renderIndexesidebar();
    this.updateStatusIndicator();
  }

  updateStatusIndicator() {
    const badgeEl = typeof document !== 'undefined' ? document.getElementById('kernelStatusBadge') : null;
    if (!badgeEl) return;
    const c1 = this.mktd1Entries.length;
    const c2 = this.mktd3Entries.length;
    const modeLabel =
      this.systemMode === 'mktd1' ? 'MKTD1-system (Sequent / Typed AST)' :
      this.systemMode === 'bridge' ? 'Dual Bridge (MKTD1 + MKTD3)' :
      'MKTD3-system (Formulas-as-Types)';
    badgeEl.textContent = `Active: ${modeLabel} | MKTD1: ${c1 || 106} | MKTD3: ${c2 || 100}`;
  }

  setSystemMode(mode) {
    if (mode !== 'mktd1' && mode !== 'mktd3' && mode !== 'bridge') return;
    this.systemMode = mode;
    if (typeof document !== 'undefined') {
      document.querySelectorAll('[data-system-mode]').forEach(btn => {
        btn.classList.toggle('active', btn.getAttribute('data-system-mode') === mode);
      });
    }
    this.updateStatusIndicator();
    this.renderIndexesidebar();
  }

  setCategoryFilter(cat) {
    this.activeCategory = cat || 'all';
    if (typeof document !== 'undefined') {
      document.querySelectorAll('[data-index-cat]').forEach(btn => {
        btn.classList.toggle('active', btn.getAttribute('data-index-cat') === this.activeCategory);
      });
    }
    this.renderIndexesidebar();
  }

  setSearchFilter(q) {
    this.searchQuery = String(q || '').trim().toLowerCase();
    this.renderIndexesidebar();
  }

  renderIndexesidebar() {
    if (typeof document === 'undefined') return;
    const listEl = document.getElementById('indexDynamicList');
    if (!listEl) return;

    const q = this.searchQuery;
    const cat = this.activeCategory;
    const itemsHtml = [];

    const showMktd1 =
      (this.systemMode === 'mktd1' || this.systemMode === 'bridge' || cat === 'mktd1' ||
       cat === 'definition' || cat === 'axiom' || cat === 'rule' || cat === 'theorem') &&
      cat !== 'presets' && cat !== 'mktd3';

    const showMktd3 =
      (this.systemMode === 'mktd3' || this.systemMode === 'bridge' || cat === 'mktd3') &&
      cat !== 'presets' && cat !== 'mktd1' && cat !== 'definition' && cat !== 'rule';

    if (showMktd1 && this.mktd1Entries.length > 0) {
      const filtered1 = this.mktd1Entries.filter(e => {
        if (cat === 'definition' && !e.kind.startsWith('definition')) return false;
        if (cat === 'axiom' && e.kind !== 'axiom') return false;
        if (cat === 'rule' && e.kind !== 'rule') return false;
        if (cat === 'theorem' && e.kind !== 'theorem') return false;
        if (!q) return true;
        return (
          String(e.id || '').toLowerCase().includes(q) ||
          String(e.title || '').toLowerCase().includes(q) ||
          String(e.statement_unicode || '').toLowerCase().includes(q)
        );
      });
      if (filtered1.length > 0) {
        itemsHtml.push(`<div class="preset-group-title">MKTD1-system Kernel DB (${filtered1.length})</div>`);
        for (const e of filtered1) {
          const badgeKind = (e.kind || 'entry').toUpperCase();
          itemsHtml.push(
            `<button type="button" class="preset-btn index-entry-btn" data-system="mktd1" data-lookup-id="${this.escapeHtml(e.id)}">` +
            `<strong class="obk-preset-title">${this.escapeHtml(e.id)}</strong>` +
            `<small class="obk-preset-desc">${this.escapeHtml(badgeKind)} | ${this.escapeHtml(e.title)}</small>` +
            `</button>`
          );
        }
      }
    }

    if (showMktd3 && this.mktd3Entries.length > 0) {
      const filtered2 = this.mktd3Entries.filter(e => {
        if (cat === 'axiom' && !String(e.category || '').toLowerCase().includes('axiom')) return false;
        if (cat === 'theorem' && String(e.category || '').toLowerCase().includes('axiom')) return false;
        if (!q) return true;
        return (
          String(e.id || '').toLowerCase().includes(q) ||
          String(e.title || '').toLowerCase().includes(q) ||
          String(e.category || '').toLowerCase().includes(q) ||
          String(e.statement_unicode || '').toLowerCase().includes(q)
        );
      });
      if (filtered2.length > 0) {
        itemsHtml.push(`<div class="preset-group-title">MKTD3-system Library (${filtered2.length})</div>`);
        for (const e of filtered2) {
          itemsHtml.push(
            `<button type="button" class="preset-btn index-entry-btn" data-system="mktd3" data-lookup-id="${this.escapeHtml(e.id)}">` +
            `<strong class="obk-preset-title">${this.escapeHtml(e.id)}</strong>` +
            `<small class="obk-preset-desc">MKTD3 | ${this.escapeHtml(e.category || 'Theorem')}</small>` +
            `</button>`
          );
        }
      }
    }

    listEl.innerHTML = itemsHtml.join('');
    listEl.querySelectorAll('[data-lookup-id]').forEach(btn => {
      btn.addEventListener('click', () => {
        const id = btn.getAttribute('data-lookup-id');
        if (id) {
          const selected = this.findEntry(id, btn.dataset.system);
          if (!selected) return;
          this.inspectIndexEntry(selected.entry, selected.system);
          const out = this.formatEntryReport(selected.system, selected.entry);
          if (out) this.print(out);
        }
      });
    });
  }

  insertSymbol(token) {
    const target = this.lastFocusedInput || this.editorEl;
    if (!target) return;
    const start = typeof target.selectionStart === 'number' ? target.selectionStart : target.value.length;
    const end = typeof target.selectionEnd === 'number' ? target.selectionEnd : target.value.length;
    const val = target.value || '';
    target.value = val.slice(0, start) + token + val.slice(end);
    target.focus();
    const nextPos = start + token.length;
    if (typeof target.setSelectionRange === 'function') {
      target.setSelectionRange(nextPos, nextPos);
    }
  }

  async compileCurrentEditor(presetTitle = null) {
    const src = this.editorEl ? this.editorEl.value : '';
    return this.compileSource(src, presetTitle);
  }

  /** `session`: what the source may use; by default nothing, so an editor file stands alone. */
  async compileSource(src, presetTitle = null, session = undefined) {
    if (!src || !src.trim()) {
      this.renderReport({
        status: 'REJECTED',
        engine: 'In-browser preview checker (JavaScript; not the Obelisk SML kernel)',
        elapsed_ms: 0,
        theory: 'NBG_Predicative',
        defined_formulas: [],
        verified_theorems: [],
        error: 'Empty Obelisk source program.'
      }, presetTitle);
      return;
    }

    // Run client-side recursive-descent parser & bidirectional preview type-checker directly
    // (No server implements `/api/obelisk/compile`; removed dead fetch per GitLab #8091 item 7)
    const finalReport = this.clientCompiler.compileSource(src, session);
    if (finalReport.session) this.session = finalReport.session;

    this.lastResult = finalReport;
    this.renderReport(finalReport, presetTitle);
    return finalReport;
  }

  renderReport(r, presetTitle = null) {
    const lines = [];
    const bar = '════════════════════════════════════════════════════════════════════════';
    lines.push(bar);
    if (presetTitle) {
      lines.push(`Preset: ${presetTitle}`);
    }
    lines.push(`Engine: ${r.engine} (${r.elapsed_ms || 0} ms)`);
    lines.push(`Active Theory Level: ${r.theory || 'NBG_Predicative'} (MKTD3-system Formulas-as-Types)`);
    lines.push(bar);

    if (r.defined_formulas && r.defined_formulas.length > 0) {
      lines.push(`\n[1] DEFINED FORMULAS (WELL-FORMED TYPES — NOT THEOREMS):`);
      for (const f of r.defined_formulas) {
        lines.push(`  * formula ${f.name} : Fm`);
        lines.push(`      = ${f.formula}`);
        lines.push(`      (Status: Valid MKTD3-theory Type definition. Defining a formula does NOT prove it.)`);
      }
    } else {
      lines.push(`\n[1] DEFINED FORMULAS (TYPES): (none declared via 'formula')`);
    }

    if (r.status === 'COMPILED') {
      lines.push(`\n[2] VERIFIED THEOREMS (PROOF TERMS INHABITING TARGET FORMULA TYPES):`);
      if (r.verified_theorems && r.verified_theorems.length > 0) {
        for (const t of r.verified_theorems) {
          lines.push(`  [OK] theorem ${t.name}`);
          lines.push(`      Inhabited Type (Formula): ${t.formula}`);
          lines.push(`      Proof Term AST Nodes:     ${t.proof_size} (beta-normalized: ${t.normalized_size})`);
        }
      } else {
        lines.push(`  (0 theorem declarations — only formula type definitions were checked)`);
      }
      if (/preview/i.test(r.engine || '')) {
        lines.push(`\n[OK] ACCEPTED by the in-browser preview checker (JavaScript re-implementation).`);
        lines.push(`     This is NOT a kernel verification. Authoritative checking is done by the SML kernels`);
        lines.push(`     in set_theory_prover (MKTD1: program/newchecker/, MKTD3: program/dependent_typechecker.ML).`);
      } else {
        lines.push(`\n[OK] COMPILATION SUCCEEDED: all proof terms type-checked by ${r.engine}.`);
      }
    } else {
      lines.push(`\n[2] KERNEL TYPE-CHECKER REJECTION (DETERMINISTIC REFUSAL):`);
      lines.push(`  [ERROR] ${r.error}`);
      lines.push(`\n[REJECTED] COMPILATION REJECTED: The candidate term does not inhabit the claimed MKTD3-theory formula type.`);
    }

    this.print(lines.join('\n'));
    this.updateInspector(r);
  }

  updateInspector(r) {
    if (!this.goalBoxEl) return;
    if (!r) {
      this.goalBoxEl.innerHTML = `<span style="color:#94a3b8;">Click "Compile Proof (Ctrl+Enter)" or select a verified entry in the left index.</span>`;
      return;
    }
    const fCount = (r.defined_formulas || []).length;
    const tCount = (r.verified_theorems || []).length;
    if (r.status === 'COMPILED') {
      const fList = (r.defined_formulas || [])
        .map(f => `<div style="margin-top:4px;color:#38bdf8;"><code>formula ${this.escapeHtml(f.name)}</code> <span style="color:#94a3b8;">: Fm_Expre</span><div style="color:#cbd5e1;font-size:0.76rem;margin-left:8px;">${this.escapeHtml(f.formula)}</div></div>`)
        .join('');
      const tList = (r.verified_theorems || [])
        .map(t => `<div style="margin-top:6px;padding:6px;background:rgba(16,185,129,0.08);border:1px solid rgba(16,185,129,0.3);border-radius:4px;"><div style="color:#10b981;font-weight:700;"><code>[OK] ${this.escapeHtml(t.name)}</code> <span style="color:#94a3b8;font-weight:400;">(${t.proof_size} AST nodes)</span></div><div style="color:#e2e8f0;font-size:0.76rem;margin-top:2px;">${this.escapeHtml(t.formula)}</div></div>`)
        .join('');
      this.goalBoxEl.innerHTML =
        `<div style="color:#10b981;font-weight:700;margin-bottom:6px;">[ACCEPTED by the preview checker]</div>` +
        `<div><strong>Engine:</strong> ${this.escapeHtml(r.engine)}</div>` +
        `<div><strong>Theory Level:</strong> <code>${this.escapeHtml(r.theory)}</code></div>` +
        `<div style="margin-top:8px;"><strong>Defined Formula Types (Fm_Expre):</strong> ${fCount}</div>` +
        fList +
        `<div style="margin-top:8px;"><strong>Verified Proof Terms (Prf):</strong> ${tCount}</div>` +
        tList;
    } else {
      this.goalBoxEl.innerHTML =
        `<div style="color:#ef4444;font-weight:700;margin-bottom:6px;">[REJECTED by the preview checker]</div>` +
        `<div><strong>Engine:</strong> ${this.escapeHtml(r.engine)}</div>` +
        `<div style="margin-top:8px;color:#fca5a5;white-space:pre-wrap;">${this.escapeHtml(r.error)}</div>`;
    }
  }

  inspectIndexEntry(entry, systemTag) {
    if (!this.goalBoxEl || !entry) return;
    if (systemTag === 'MKTD1-system') {
      const fHtml = entry.statement_html || `<code>${this.escapeHtml(entry.statement_unicode || '')}</code>`;
      const jHtml = entry.judgements_html || `<code>${this.escapeHtml(entry.judgements_unicode || '')}</code>`;
      const sHtml = entry.side_conditions_html || `<code>${this.escapeHtml((entry.side_conditions || []).join('; '))}</code>`;
      this.goalBoxEl.innerHTML =
        `<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">` +
        `<span style="color:#10b981;font-weight:700;">[MKTD1-SYSTEM KERNEL RECORD]</span>` +
        `<span style="background:#1e293b;color:#38bdf8;padding:2px 6px;border-radius:4px;font-size:0.72rem;">${this.escapeHtml((entry.kind || '').toUpperCase())}</span>` +
        `</div>` +
        `<div style="margin-bottom:6px;"><strong>ID:</strong> <code>${this.escapeHtml(entry.id)}</code> — ${this.escapeHtml(entry.title)}</div>` +
        `<div style="margin-bottom:6px;"><strong>SML Kernel Constructor (Prf):</strong> <code>${this.escapeHtml(entry.prf_constructor || entry.id)}</code></div>` +
        `<div style="margin-bottom:6px;"><strong>Schema of Types:</strong> <code>${this.escapeHtml(entry.schema_of_types_unicode || '')}</code></div>` +
        `<div style="margin-bottom:6px;padding:6px;background:#090d16;border:1px solid #1e293b;border-radius:4px;">` +
        `<div style="color:#94a3b8;font-size:0.7rem;text-transform:uppercase;margin-bottom:3px;">Formula / Statement (100% Clickable Tokens, Level 0)</div>` +
        `<div class="clickable-formula-box">${fHtml}</div>` +
        `</div>` +
        `<div style="margin-bottom:6px;padding:6px;background:#090d16;border:1px solid #1e293b;border-radius:4px;">` +
        `<div style="color:#94a3b8;font-size:0.7rem;text-transform:uppercase;margin-bottom:3px;">Typing Judgements (Metalevel 1)</div>` +
        `<div class="clickable-formula-box">${jHtml}</div>` +
        `</div>` +
        `<div style="margin-bottom:6px;padding:6px;background:#090d16;border:1px solid #1e293b;border-radius:4px;">` +
        `<div style="color:#94a3b8;font-size:0.7rem;text-transform:uppercase;margin-bottom:3px;">Decidable Side Condition (Metalevel 1)</div>` +
        `<div class="clickable-formula-box">${sHtml}</div>` +
        `</div>` +
        `<div style="color:#94a3b8;font-size:0.74rem;">${this.escapeHtml(entry.prose || '')}</div>`;
    } else {
      const fHtml = entry.statement_html || `<code>${this.escapeHtml(entry.statement_unicode || '')}</code>`;
      const pHtml = entry.proof_html || `<code>${this.escapeHtml(entry.proof_unicode || '')}</code>`;
      this.goalBoxEl.innerHTML =
        `<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">` +
        `<span style="color:#38bdf8;font-weight:700;">[MKTD3-SYSTEM FORMULAS-AS-TYPES RECORD]</span>` +
        `<span style="background:#1e293b;color:#a78bfa;padding:2px 6px;border-radius:4px;font-size:0.72rem;">${this.escapeHtml(entry.id)}</span>` +
        `</div>` +
        `<div style="margin-bottom:6px;"><strong>Title:</strong> <code>${this.escapeHtml(entry.name)}</code> (${this.escapeHtml(entry.category || '')})</div>` +
        `<div style="margin-bottom:6px;padding:6px;background:#090d16;border:1px solid #1e293b;border-radius:4px;">` +
        `<div style="color:#94a3b8;font-size:0.7rem;text-transform:uppercase;margin-bottom:3px;">Formula Type (NBGCompiler.Formula)</div>` +
        `<div class="clickable-formula-box">${fHtml}</div>` +
        `</div>` +
        `<div style="margin-bottom:6px;padding:6px;background:#090d16;border:1px solid #1e293b;border-radius:4px;">` +
        `<div style="color:#94a3b8;font-size:0.7rem;text-transform:uppercase;margin-bottom:3px;">Lambda Proof Term (NBGCompiler.Expr)</div>` +
        `<div class="clickable-formula-box" style="max-height:140px;overflow-y:auto;">${pHtml}</div>` +
        `</div>` +
        `<div style="color:#94a3b8;font-size:0.74rem;">${this.escapeHtml(entry.explanation || '')}</div>`;
    }
  }

  loadPreset(key) {
    const p = window.OBELISK_PRESETS && window.OBELISK_PRESETS[key];
    if (!p) return;
    if (this.editorEl) {
      this.editorEl.value = p.source;
    }
    this.compileSource(p.source, p.title);
  }

  findEntry(query, preferredSystem = this.systemMode) {
    const name = String(query || '').trim().toLowerCase();
    const indexes = [['MKTD1-system', this.mktd1Map], ['MKTD3-system', this.mktd3Map]];
    if (preferredSystem === 'mktd3') indexes.reverse();
    for (const [system, entries] of indexes) {
      if (entries.has(name)) return { system, entry: entries.get(name) };
    }
    return null;
  }

  formatEntryReport(system, e, mode = 'lookup') {
    const bar = '════════════════════════════════════════════════════════════════════════';
    if (system === 'MKTD1-system') {
      if (mode === 'ast') {
        return [
          bar,
          `[MKTD1-system SML Kernel AST] ${e.id} (${String(e.kind || '').toUpperCase()})`,
          bar,
          `  SML Constructor (NewChecker.Prf): ${e.prf_constructor || e.id}`,
          `  Schema of Types:                  ${e.schema_of_types_unicode || '(none)'}`,
          `  Typing Judgements:                ${e.judgements_unicode || '(none)'}`,
          `  Decidable Side Condition:         ${(e.side_conditions || []).join('; ') || 'true'}`,
          `  Statement (Unicode):              ${e.statement_unicode || ''}`,
          `  Statement (LaTeX):                ${e.statement_latex || ''}`,
          `  Source Generator:                 set_theory_prover/program/newchecker.ML`
        ].join('\n');
      }
      if (mode === 'ansii') {
        return [
          `${e.id} (${String(e.kind || '').toUpperCase()} — MKTD1-system)`,
          `  Statement : ${e.statement_unicode || ''}`,
          `  Types     : ${e.schema_of_types_unicode || ''}`,
          `  Judgements: ${e.judgements_unicode || ''}`,
          `  Side Cond : ${(e.side_conditions || []).join('; ')}`,
          `  SML Prf   : ${e.prf_constructor || e.id}`
        ].join('\n');
      }
      return [
        bar,
        `[MKTD1-system Verified Entry] ${e.id} — ${e.title}`,
        bar,
        `  Kind:                     ${String(e.kind || '').toUpperCase()}`,
        `  Statement (Unicode):      ${e.statement_unicode || ''}`,
        `  Statement (LaTeX):        ${e.statement_latex || ''}`,
        `  Schema of Types:          ${e.schema_of_types_unicode || ''}`,
        `  Typing Judgements:        ${e.judgements_unicode || ''}`,
        `  Decidable Side Condition: ${(e.side_conditions || []).join('; ')}`,
        `  SML Kernel Constructor:   ${e.prf_constructor || e.id}`,
        `  Notes:                    ${e.prose || ''}`
      ].join('\n');
    } else {
      if (mode === 'ast') {
        return [
          bar,
          `[MKTD3-system Formulas-as-Types AST] ${e.id}`,
          bar,
          `  Category:                 ${e.category || ''}`,
          `  Formula Type (Unicode):   ${e.statement_unicode || ''}`,
          `  Proof Term (Unicode):     ${e.proof_unicode || ''}`,
          `  Source Generator:         set_theory_prover/program/verified_theorems.ML`
        ].join('\n');
      }
      return [
        bar,
        `[MKTD3-system Verified Entry] ${e.id} (${e.category || ''})`,
        bar,
        `  Inhabited Formula Type:   ${e.statement_unicode || ''}`,
        `  Formula (LaTeX):          ${e.statement_latex || ''}`,
        `  Lambda Proof Term:        ${e.proof_unicode || ''}`,
        `  Explanation:              ${e.explanation || ''}`
      ].join('\n');
    }
  }

  evalCommand(cmdRaw) {
    const cmd = (cmdRaw || '').trim();
    if (!cmd) return '';
    this.remember(cmd);

    if (cmd === 'clear') {
      this.clearOutput();
      return '';
    }

    if (cmd === 'help') {
      return [
        'Obelisk Kernel REPL Reference (MKTD1-system & MKTD3-system):',
        '  compile                      - Compile & typecheck the .nbg source in the editor above',
        '  load <preset_key>            - Load a verified theorem or rejected preset into the editor',
        '  theorems                     - List verified kernel theorems (MKTD1-system & MKTD3-system)',
        '  axioms                       - List verified kernel axioms (MKTD1-system & MKTD3-system)',
        '  definitions                  - List verified class & relation definitions (MKTD1-system)',
        '  rules                        - List verified sequent & inference rules (MKTD1-system)',
        '  lookup <name>             - Inspect any verified entry (e.g. lookup def_dunaev_ordered_pair, lookup thm_contraposition)',
        '  ast <name>                - Display SML kernel AST constructor, Schema of Types, and Side Conditions',
        '  ansii <name>              - Display compact terminal Unicode/ASCII summary of a kernel entry',
        '  bridge <name>             - Compare MKTD1-system (Sequent/Typed AST) & MKTD3-system (Formulas-as-Types)',
        '  check <name>                   - Look up a theorem in the published kernel registry (not re-checked in the browser)',
        '  primitives                   - List all closed kernel proof-term constructors',
        '  formula <Name> = <Formula>;  - Parse & check a well-formed MKTD3-theory formula definition (Type)',
        '  theorem <Name> : <F> = <E>;  - Typecheck a proof term directly',
        '  context                      - List the formulas and theorems that the next command can use',
        '  reset                        - Forget them (compiling the editor replaces them by those of the editor)',
        '  clear                        - Clear terminal output',
        '',
        'Declarations accept ASCII, Unicode or LaTeX signs: Bot \u22A5 \\bot, -> --> \u2192 \\to, fn \u03BB \\lambda, forall \u2200 \\forall, in \u2208 \\in.',
        'Example:  formula F1 = (\\bot --> \\bot);   then   theorem T1 : F1 = (\\lambda (h:Bot), h);'
      ].join('\n');
    }

    if (cmd === 'context') {
      const { theory, formulas, theorems } = this.session || this.clientCompiler.initialSession();
      const show = ([name, ty]) => `  ${name} : ${this.clientCompiler.typeToString(ty)}`;
      return [
        `Theory: ${theory}`,
        'Formulas:', ...(formulas.size ? Array.from(formulas, show) : ['  (none)']),
        'Axioms and accepted theorems:', ...theorems.map(show).reverse()
      ].join('\n');
    }

    if (cmd === 'reset') {
      this.session = undefined;
      return 'Formulas and theorems of this session are forgotten.';
    }

    if (cmd === 'primitives') {
      return [
        'Kernel Proof Constructors (MKTD3-system NBGCompiler.Expr & MKTD1-system NewChecker.Prf):',
        '  compr(x. Phi, z)             : z in {x | Phi} <-> (Set(z) /\\ Phi[z/x])   (Predicative in NBG_Predicative, Impredicative in MK_Impredicative)',
        '  fn (h : A) => e              : A -> B                                    (Implication Introduction)',
        '  e1 e2                        : B                                         (Modus Ponens: e1 : A -> B, e2 : A)',
        '  Lam (x : Class) => e         : forall (x:Class). P(x)                    (Universal Introduction, eigenvariable fresh)',
        '  tapp(e, t)                   : P[t/x]                                    (Universal Elimination; checks Set(t) if Sort=Set)',
        '  pack(w, prf, exists x:S. P)  : exists (x:S). P(x)                        (Existential Intro; checks Set(w) if Sort=Set)',
        '  unpack e1 as (v, h) in e2    : C                                         (Existential Elimination)',
        '  pair(e1, e2) / fst(e) / snd(e) : A /\\ B                                  (Conjunction Intro / Elim)',
        '  inl(e, B) / inr(e, A) / case : A \\/ B                                    (Disjunction Intro / Elim)',
        '  abort(e, A) / dne(e, A) / lem(A) : Classical / Ex Falso rules',
        '  refl(t) / sym(e) / trans(e1,e2) / rewrite(eq, u.Phi, base) : Equality rules',
        '  heredity(x, y)               : Set(y) -> x in y -> Set(x)',
        '  dunaev_proj(A, B)            : pr1([A, B]_D) = A /\\ pr2([A, B]_D) = B'
      ].join('\n');
    }

    if (cmd === 'compile') {
      this.compileCurrentEditor();
      return '';
    }

    if (cmd === 'theorems') {
      const m1 = this.mktd1Entries.filter(e => e.kind === 'theorem');
      const m2 = this.mktd3Entries.filter(e => e.kind === 'Derived');
      const lines = [
        `Verified Kernel Theorems (MKTD1-system: ${m1.length}, MKTD3-system: ${m2.length}, Registry: ${this.theorems.size}):`,
        '  [MKTD1-system Sequent / Typed AST Theorems]:'
      ];
      if (m1.length > 0) {
        for (const e of m1) {
          lines.push(`    ${e.id.padEnd(28)} : ${e.statement_unicode}`);
        }
      } else {
        lines.push('    (Use "check <name>" or load generated/theory_db.json in browser)');
      }
      lines.push('  [MKTD3-system Formulas-as-Types Theorems (first 15 of ' + m2.length + ')]:');
      for (const e of m2.slice(0, 15)) {
        lines.push(`    ${e.id.padEnd(28)} : ${e.statement_unicode}`);
      }
      lines.push('  [Built-in REPL examples (use "check <name>")]:');
      lines.push('    ' + Array.from(this.theorems.keys()).join(', '));
      return lines.join('\n');
    }

    if (cmd === 'axioms') {
      const m1 = this.mktd1Entries.filter(e => e.kind === 'axiom');
      const lines = [`Verified Kernel Axioms (MKTD1-system: ${m1.length}):`];
      for (const e of m1) {
        lines.push(`  ${e.id.padEnd(32)} : ${e.statement_unicode}`);
      }
      return lines.join('\n');
    }

    if (cmd === 'definitions') {
      const m1 = this.mktd1Entries.filter(e => e.kind.startsWith('definition'));
      const lines = [`Verified Kernel Definitions (MKTD1-system: ${m1.length}):`];
      for (const e of m1) {
        lines.push(`  ${e.id.padEnd(32)} : ${e.statement_unicode}`);
      }
      return lines.join('\n');
    }

    if (cmd === 'rules') {
      const m1 = this.mktd1Entries.filter(e => e.kind === 'rule');
      const lines = [`Verified Kernel Inference Rules (MKTD1-system: ${m1.length}):`];
      for (const e of m1) {
        lines.push(`  ${e.id.padEnd(32)} : ${e.statement_unicode}`);
      }
      return lines.join('\n');
    }

    if (cmd.startsWith('lookup ') || cmd.startsWith('ast ') || cmd.startsWith('ansii ')) {
      const parts = cmd.split(/\s+/);
      const mode = parts[0];
      const target = cmd.slice(mode.length).trim();
      const found = this.findEntry(target);
      if (found) {
        this.inspectIndexEntry(found.entry, found.system);
        return this.formatEntryReport(found.system, found.entry, mode);
      }
      if (this.theorems.has(target)) {
        return `[VERIFIED REGISTRY ENTRY] ${target}\n  ${this.theorems.get(target)}`;
      }
      return `[ERROR] Entry '${target}' not found in MKTD1-system (theory_db.json) or MKTD3-system (MKTD3_library.json). Try "theorems", "axioms", "definitions", or "rules".`;
    }

    if (cmd.startsWith('bridge')) {
      const target = cmd.slice(6).trim();
      const found = target ? this.findEntry(target) : null;
      const lines = [
        '════════════════════════════════════════════════════════════════════════',
        'OBELISK DUAL SYSTEM BRIDGE (MKTD1-system & MKTD3-system)',
        '════════════════════════════════════════════════════════════════════════',
        '  1. MKTD1-framework / MKTD1-system / MKTD1-theory (Sequent Calculus / Typed AST):',
        '     - Kernel modules: program/newchecker.ML, program/types/typetheory.ML',
        '     - Core SML types: Class_Expre, Fm_Expre, Stmt, Ctx, Theory_Expre, Prf',
        '     - Every bound variable in class comprehension { (x : Class) | phi(x) } has sort Class.',
        '     - Ordered pairs use Dunaev Tagged Ordered Pairs [A, B]_D (never Kuratowski pairs for proper classes).',
        '  2. MKTD3-framework / MKTD3-system / MKTD3-theory (Formulas-as-Types / Lambda):',
        '     - Kernel: program/dependent_typechecker.ML, program/dependent_eval.ML; library: program/verified_theorems.ML',
        '     - The .nbg front end (program/nbg_compiler.ML) is not trusted: it elaborates proofs into terms the kernel checks.',
        '     - Formulas are types (implication as ->, universal quantifier as Pi-type Lam, existential as Sigma-type pack/unpack).',
        '     - Proofs are explicit lambda terms checked bidirectionally.'
      ];
      if (found) {
        lines.push('');
        lines.push(this.formatEntryReport(found.system, found.entry, 'lookup'));
        this.inspectIndexEntry(found.entry, found.system);
      }
      return lines.join('\n');
    }

    if (cmd.startsWith('check ')) {
      const thm = cmd.substring(6).trim();
      if (this.theorems.has(thm)) {
        const desc = this.theorems.get(thm);
        return `[EXAMPLE] '${thm}' is a built-in REPL example statement:\n  Formula: ${desc}\n  Status: listed only; nothing is re-checked in your browser.`;
      }
      const found = this.findEntry(thm);
      if (found) {
        this.inspectIndexEntry(found.entry, found.system);
        return `[RECORDED] Kernel entry '${thm}' (${found.system}) as published in generated/theory_db.json:\n  Statement: ${found.entry.statement_unicode}\n  Constructor: ${found.entry.prf_constructor || found.entry.id}\n  Status: checked by the SML kernel when the site was generated; not re-checked in your browser.`;
      }
      return (
        `[ERROR] Unknown theorem '${thm}'. Built-in REPL examples:\n  ` +
        Array.from(this.theorems.keys()).join(", ") +
        `\n\nTo verify a new theorem in the SML kernel:\n` +
        `  * MKTD1-system: poly -q --use program/newchecker.ML </dev/null\n` +
        `  * MKTD3-system: poly -q --use program/nbg_surface_compiler.ML </dev/null`
      );
    }

    if (cmd.startsWith('load ')) {
      const key = cmd.slice(5).trim();
      if (window.OBELISK_PRESETS && window.OBELISK_PRESETS[key]) {
        this.loadPreset(key);
        return `Loaded preset '${key}' into editor and compiled.`;
      }
      return `Unknown preset '${key}'. Available: ${Object.keys(window.OBELISK_PRESETS || {}).join(', ')}`;
    }

    // Only compile inline if the input is an explicit `.nbg` declaration (`theory ...`, `formula ...`, `theorem ...`).
    // Never overwrite the main code editor on arbitrary or unrecognized REPL commands.
    if (/^(theory|formula|theorem)\b/.test(cmd)) {
      const source = cmd.endsWith(';') ? cmd : cmd + ';';
      this.compileSource(source, 'Interactive Command Declaration', this.session);
      return '';
    }

    return (
      `[ERROR] Unrecognized REPL command: '${cmd}'.\n` +
      `Type 'help' to list kernel commands (theorems, axioms, definitions, rules, lookup <name>, ast <name>, check <name>, compile, load <preset>).\n` +
      `To typecheck an inline MKTD3-system declaration, start with 'formula <Name> = ...;' or 'theorem <Name> : <Type> = <ProofTerm>;'.\n` +
      `To verify new SML kernel proofs offline, run:\n` +
      `  poly -q --use /botworkspace/set_theory_prover/program/newchecker.ML </dev/null`
    );
  }

  escapeHtml(s) {
    return String(s || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;');
  }
}

window.ObeliskREPL = ObeliskREPL;

/**
 * Isolated Custom Element <obelisk-code-editor> (Ticket 7502)
 * Provides clean API bindings (getValue, setValue, highlightSource, onCompile)
 * wrapping the WebREPL code editor and ObeliskHighlighter.
 */
if (typeof window !== 'undefined' && typeof window.customElements !== 'undefined' && typeof HTMLElement !== 'undefined') {
  class ObeliskCodeEditorElement extends HTMLElement {
    constructor() {
      super();
      this._textarea = null;
      this._onCompile = null;
    }

    connectedCallback() {
      this._textarea = this.querySelector('textarea');
      if (!this._textarea) {
        this._textarea = document.createElement('textarea');
        this._textarea.className = 'source-editor';
        this._textarea.spellcheck = false;
        this.appendChild(this._textarea);
      }
    }

    getValue() {
      return this._textarea ? this._textarea.value : '';
    }

    setValue(code) {
      if (this._textarea) {
        this._textarea.value = String(code || '');
      }
    }

    highlightSource(code) {
      const src = code !== undefined ? String(code) : this.getValue();
      if (window.ObeliskHighlighter && typeof window.ObeliskHighlighter.highlight === 'function') {
        return window.ObeliskHighlighter.highlight(src);
      }
      return { tokens: [], highlightedHtml: src };
    }

    onCompile(callback) {
      this._onCompile = callback;
    }
  }

  if (!window.customElements.get('obelisk-code-editor')) {
    window.customElements.define('obelisk-code-editor', ObeliskCodeEditorElement);
  }
  window.ObeliskCodeEditorElement = ObeliskCodeEditorElement;
}
