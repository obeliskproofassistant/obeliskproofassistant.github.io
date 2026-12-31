#!/usr/bin/env python3
"""Check local HTML links, files and anchors.

Run from any directory: python3 path/to/tools/check_html_links.py [--max N].
Archived pages under archive/ are not scanned. External URL schemes
are skipped; file: URLs and paths escaping the site root are rejected. HTML
fragments are checked against id and legacy named anchors. PDF fragments and
browser text-fragment directives are not HTML element IDs.

The system trees MKTD1A/, MKTD2/, MKTD3/ store each top page under its full name
(MKTD1A/MKTD1A_outline.html) and publish it under a short name that is a symlink in the
same directory (MKTD1A/outline.html; set_theory_prover/tools/publish_pages.py). Each stored
page is scanned once; every symlink must point to a stored page next to it.

A big outline has parts: MKTD1A/outline.html, MKTD1A/outline-2.html, ... A link to outline.html#NAME leads to the part with
that row, by a script in outline.html. A long theory file has the pages NAME.html, NAME-2.html, ... in the same way, and NAME.html#L123 leads to
the page with that line (set_theory_prover/tools/view_obt.py).

MKTD1A/derivation.html?name=NAME draws the data MKTD1A/proofs/NAME.json (js/derivation.js), so a link to it needs that
file, and its anchors are the places of that derivation.
"""
from __future__ import annotations

import argparse
from collections import Counter
from functools import cache
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import parse_qs, unquote, urlsplit

SITE_DIR = str(Path(__file__).resolve().parent.parent)
SKIP_DIRS = {".git", ".claude", "archive", "node_modules", "__pycache__"}
SYSTEMS = ("MKTD1A", "MKTD2", "MKTD3")
# The machine-readable report of each system, next to its outline as a theory file in generated/.
DATABASES = {"MKTD1A": "theory_db.json", "MKTD2": "MKTD2_library.json", "MKTD3": "MKTD3_library.json"}
# The system whose derivations js/derivation.js draws from data.
DERIVATIONS = "MKTD1A"
# The first word of an outline row, which starts its line.
ROW_RE = re.compile(r"(Sort|Var|Metavar|Param|TypeDeclaration|Typ|Symb|Pst|Notation|Judgement|Def|Axm|Thm|Lem|Rul|Stm)"
                    r"( Schema| Constructor)? +(\S+)")
# A rule inside a TypeDeclaration, such as Sum.intro.1; a section without a rule has a comment there.
RULE_RE = re.compile(r"  (([^\s.]+)\.(?:form|intro|elim|comp|uniq)(?:\.\d+)?)  +(?![ #])")
# A big outline: the title of a part, and the rows of the other parts in the first one.
PART_RE = re.compile(r"<title>[^<]*, part 1 of (\d+)</title>")
ROWS_RE = re.compile(r'<script id="outline-rows" type="application/json">(.*?)</script>', re.S)
# The first line of each page of a long theory file, in the first page.
LINES_RE = re.compile(r'<script id="line-parts" type="application/json">(\[[\d, ]+\])</script>')
SCROLL_RE = re.compile(r"\bscrollToText\(\s*(['\"])(.*?)\1\s*\)")


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.anchors = set()
        self.links = []
        self.scroll_targets = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.anchors.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.anchors.add(attrs["name"])
        for key in ("href", "src"):
            if attrs.get(key):
                self.links.append(attrs[key].strip())
        for key, value in attrs.items():
            if key.startswith("on") and value:
                self.scroll_targets.extend(match[1] for match in SCROLL_RE.findall(value))

    handle_startendtag = handle_starttag


class OutlineNames(HTMLParser):
    def __init__(self, link_class="ol-name"):
        super().__init__()
        self.link_class = link_class
        self.entries = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if self.link_class in attrs.get("class", "").split():
            self.current = [tag, attrs.get("href", ""), ""]

    def handle_data(self, data):
        if self.current is not None:
            self.current[2] += data

    def handle_endtag(self, tag):
        if self.current is not None and tag == self.current[0]:
            self.entries.append(tuple(self.current))
            self.current = None


def outline_parts(path):
    """The pages of the outline MKTDn/outline.html: a big one has parts (set_theory_prover/tools/outline_parts.py)."""
    count = PART_RE.search(path.read_text(encoding="utf-8"))
    return [path] + [path.with_name(f"outline-{n}.html") for n in range(2, int(count[1]) + 1 if count else 2)]


def rows_of_parts(path):
    """{part: names} of the rows that the script of the first part finds in the others."""
    data = ROWS_RE.search(path.read_text(encoding="utf-8"))
    return {path.with_name(f"outline-{n}.html"): names.split() for n, names in json.loads(data[1]).items()} if data else {}


def lines_of_parts(path):
    """{part: ids} of the lines that the script of the first page of a long theory file finds in the others."""
    data = LINES_RE.search(path.read_text(encoding="utf-8")[:20000])
    starts = json.loads(data[1]) if data else []
    parts = {path.with_name(f"{path.stem}-{n}.html"): start for n, start in enumerate(starts, 1) if n > 1}
    return {part: re.findall(r'<span id="(L\d+)">', part.read_text(encoding="utf-8")) if part.is_file() else [f"L{start}"]
            for part, start in parts.items()}


def outline_errors(path):
    """Compare the HTML outline MKTDn/outline.html, all parts together, with generated/MKTDn_outline.txt."""
    system = path.parent.name
    missing = [part for part in outline_parts(path) if not part.is_file()]
    if missing:
        return [(part.name, "missing part of the outline") for part in missing]
    source = "".join(part.read_text(encoding="utf-8") for part in outline_parts(path))
    source = re.sub(r'href="outline(?:-\d+)?\.html#', 'href="#', source)
    parser = OutlineNames()
    parser.feed(source)
    parser.close()
    plain = path.parent.parent / "generated" / f"{system}_outline.txt"
    # the outline of a system with a theory file is that file; it has no outline as text (MKTD3 since 2026-12-28)
    if not plain.is_file() and (plain.parent / f"{system}.obt").is_file():
        return []
    if not plain.is_file():
        return [(plain.name, "missing plain text of the outline")]
    rows = []
    for line in plain.read_text(encoding="utf-8").splitlines():
        row = ROW_RE.match(line)
        if row:
            rows.append((row[1] + (row[2] or ""), row[3]))
        elif RULE_RE.match(line):
            rows.append(("Rule", RULE_RE.match(line)[1]))
    if not rows or len(rows) != len(parser.entries):
        return [(path.name, f"{len(parser.entries)} HTML names for {len(rows)} outline rows")]
    index = path.parent / "symbols/index.html"
    symbols = {}
    if system == "MKTD2":  # MKTD2 shares MKTD3's kernel signature and symbol pages
        index = path.parent.parent / "MKTD3/symbols/index.html"
    if system in ("MKTD2", "MKTD3") and index.is_file():
        links = OutlineNames("pedestal-symbol")
        links.feed(index.read_text(encoding="utf-8"))
        prefix = "symbols/" if system == "MKTD3" else "../MKTD3/symbols/"
        symbols = {label: prefix + href for tag, href, label in links.entries if tag == "a"}
    ids = set(re.findall(r'\bid="([^"]*)"', source))
    hrefs = set(re.findall(r'\bhref="([^"]*)"', source))
    errors = []
    destinations = {}
    for (kind, name), (tag, href, label) in zip(rows, parser.entries):
        if href in destinations and destinations[href] != name:
            errors.append((href, "duplicate outline destination"))
        destinations[href] = name
        if system == "MKTD1A" and kind in ("Typ", "Symb", "Sort", "Sort Schema", "Sort Constructor", "Var", "Metavar", "Param"):
            # MKTD1A symbol pages have descriptive slugs (fm-sort.html); any symbol page will do
            destination = href if href.startswith("symbols/") else "symbols/"
        elif system == "MKTD1A" and kind in ("Notation", "Judgement"):
            destination = f"symbols/{name}.html"
        elif system == "MKTD1A" and kind == "Rul" and not name.startswith("rul_"):
            # a constructor of the pedestal's proof type; that of InCtx has a page name of its own
            destination = href if href.startswith("proofs/rule_") else "proofs/rule_"
        elif system == "MKTD1A":
            section = {"thm": "theorems", "lem": "theorems", "axm": "axioms", "def": "definitions",
                       "stm": "statements", "rul": "rules"}[name.partition("_")[0]]
            destination = f"{section}/{name}.html"
        elif kind.split()[0] in ("Axm", "Def", "Thm"):
            group = {"thm": "theorems", "axm": "axioms", "def": "definitions"}[name.partition("_")[0]]
            destination = f"{group}/{name}.html"
        elif kind in ("Symb", "Typ"):
            # the name links to the definition in the outline, if there is one, and the number to the symbol page
            destination = symbols.get(name)
            if href.startswith("#") and href[1:] in ids and destination in hrefs:
                destination = href
        elif kind in ("TypeDeclaration", "Rule"):
            # the types of MKTD2 have the rules, and so the pages, of MKTD3; a type of the pedestal has a symbol page
            destination = f"../MKTD3/types/{name.partition('.')[0]}.html" + (f"#{name}" if kind == "Rule" else "")
            destination = symbols.get(name, destination)
        elif kind in ("Notation", "Judgement"):
            prefix = "../MKTD3/symbols/" if system == "MKTD2" else "symbols/"
            destination = prefix + name + ".html"
        else:
            group = "postulates"
            destination = f"{group}/{name}.html"
        if tag != "a" or label != name or href != destination:
            errors.append((name, f"expected a name link to {destination}"))
    return errors


def derivation_anchors(root, url):
    """The ids of the page that js/derivation.js draws for this link; None if there is no such derivation."""
    name = parse_qs(url.query).get("name", [""])[0]
    data = root / DERIVATIONS / "proofs" / f"{name}.json"
    if not data.is_file():
        return None
    derivation = json.loads(data.read_text(encoding="utf-8"))
    count = {"step-": 0, "ctx-": 0, "f": 0, "t": 0}
    if "lines" in derivation:
        for line in derivation["lines"]:
            count["ctx-" if "context" in line else "f" if "formula" in line else "t" if "term" in line else "step-"] += 1
    else:   # the form before 28 December 2026, published until the next site run (js/derivation.js, linesOfOldForm)
        count.update({"step-": len(derivation["steps"]), "ctx-": len(derivation["contexts"]), "f": len(derivation["formulas"])})
    return {"conclusion"} | {f"{sort}{n}" for sort, last in count.items() for n in range(1, last + 1)}


def iter_html_files(root):
    out = []
    for directory, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        out.extend(os.path.join(directory, name) for name in sorted(files)
                   if name.endswith(".html") and not os.path.islink(os.path.join(directory, name)))
    return out


def short_name_errors(root):
    """Each symlink in a system tree names a stored page MKTDn_x.html in its own directory."""
    errors = []
    for system in SYSTEMS:
        tree = root / system
        if not tree.is_dir():
            continue
        for path in sorted(tree.rglob("*.html")):
            relative = str(path.relative_to(root))
            if path.is_symlink():
                target = os.readlink(path)
                if "/" in target or not target.startswith(system + "_") or not (path.parent / target).is_file():
                    errors.append((relative, target, "short name must link to a stored page next to it"))
            elif path.parent == tree and not path.name.startswith(system + "_"):
                errors.append((relative, path.name, "top page stored under its short name"))
    return errors


def run_verification(root=SITE_DIR):
    root = Path(root).resolve()
    derivation_page = (root / DERIVATIONS / "derivation.html").resolve()
    pages = {}

    def parse(path):
        if path not in pages:
            page = Page()
            page.feed(path.read_text(encoding="utf-8", errors="replace"))
            page.close()
            pages[path] = page
        return pages[path]

    @cache
    def resolve_target(path):
        target = path.resolve()
        if target.is_dir():
            target = (target / "index.html").resolve()
        if not target.is_relative_to(root):
            return target, "path escapes site root"
        if not target.is_file():
            return target, "missing file"
        return target, None

    errors = short_name_errors(root)
    for system, database in DATABASES.items():
        data = root / "generated"
        outline = root / system / "outline.html"
        if ((data / f"{system}_outline.txt").is_file() or (data / database).is_file()) and not outline.is_file():
            errors.append((str(outline.relative_to(root)), system, "missing HTML outline"))
        elif outline.is_file():
            errors.extend((str(outline.relative_to(root)), name, reason) for name, reason in outline_errors(outline))
    # A link to the first page from another page reaches a row, or a line, of any part.
    moved = {}
    in_parts = [(path, rows_of_parts(path)) for path in sorted(root.glob("*/outline.html"))]
    in_parts += [(path, lines_of_parts(path)) for folder in ("texts", "compiler") for path in sorted((root / folder).rglob("*.html"))]
    for first, parts in in_parts:
        for part, names in parts.items():
            found = parse(part.resolve()).anchors if part.is_file() else set()
            errors.extend((str(first.relative_to(root)), name, f"not in {part.name}") for name in names if name not in found)
            moved.setdefault(first.resolve(), set()).update(names)
    scroll_errors = []
    checked_references = 0
    checked_anchors = 0
    for path in map(Path, iter_html_files(root)):
        page = parse(path)
        relative = str(path.relative_to(root))
        if relative.startswith("generated/"):
            errors.append((relative, relative, "HTML outside the system trees"))
        for link in page.links:
            try:
                url = urlsplit(link)
            except ValueError:
                errors.append((relative, link, "malformed URL"))
                continue
            if url.scheme.lower() == "file":
                errors.append((relative, link, "file URL is not a public site link"))
                continue
            if url.scheme or url.netloc:
                continue
            checked_references += 1
            decoded_path = unquote(url.path)
            if not decoded_path:
                target = path
            elif decoded_path.startswith("/"):
                target = root / decoded_path.lstrip("/")
            else:
                target = path.parent / decoded_path
            target, error = resolve_target(target)
            if error:
                errors.append((relative, link, error))
                continue
            # #:~:text=... is a browser directive, not an element ID. An ID can
            # precede the directive and still needs checking.
            anchor = unquote(url.fragment.split(":~:", 1)[0])
            if target == derivation_page:
                places = derivation_anchors(root, url)
                if places is None:
                    errors.append((relative, link, "no data of this derivation"))
                elif anchor:
                    checked_anchors += 1
                    if anchor not in places:
                        errors.append((relative, link, "missing anchor"))
                continue
            if anchor and target.suffix.lower() in (".html", ".htm"):
                checked_anchors += 1
                if anchor not in parse(target).anchors and not (decoded_path and anchor in moved.get(target, ())):
                    errors.append((relative, link, "missing anchor"))
        for label in page.scroll_targets:
            # Do not claim to verify arbitrary dynamic JavaScript targets.
            scroll_errors.append((relative, label, "unsupported dynamic text target"))
    return {
        "ok": not errors and not scroll_errors,
        "errors": errors,
        "scroll_to_text_errors": scroll_errors,
        "checked_local_references": checked_references,
        "checked_anchors": checked_anchors,
    }


def broken_links(root=SITE_DIR):
    """Compatibility API: return (page, link) for failed local references."""
    return [(page, link) for page, link, _ in run_verification(root)["errors"]]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--max", type=int, default=40, help="maximum errors to list")
    parser.add_argument("--root", type=Path, default=Path(SITE_DIR))
    args = parser.parse_args()
    report = run_verification(args.root)
    if report["ok"]:
        print(f"[OK] {report['checked_local_references']} local references, "
              f"{report['checked_anchors']} anchors; no broken links")
        return 0
    errors = report["errors"] + report["scroll_to_text_errors"]
    print(f"[FAIL] {len(errors)} broken local references")
    for page, link, reason in errors[:args.max]:
        print(f"  {page}: {link} ({reason})")
    print("Most frequent broken targets:")
    for link, count in Counter(link for _, link, _ in errors).most_common(10):
        print(f"  {count:5d}  {link}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
