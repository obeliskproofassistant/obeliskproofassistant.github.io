#!/usr/bin/env python3
"""Check local HTML links, files, anchors, and embedding section buttons.

Run from any directory: python3 path/to/tools/check_html_links.py [--max N].
Archived pages under frozen/ and archive/ are not scanned. External URL schemes
are skipped; file: URLs and paths escaping the site root are rejected. HTML
fragments are checked against id and legacy named anchors. PDF fragments and
browser text-fragment directives are not HTML element IDs.
"""
from __future__ import annotations

import argparse
from collections import Counter
from functools import cache
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

SITE_DIR = str(Path(__file__).resolve().parent.parent)
SKIP_DIRS = {".git", "frozen", "archive", "node_modules", "__pycache__"}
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


def outline_errors(path):
    parser = OutlineNames()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    plain = path.parent.parent / path.with_suffix(".txt").name
    if not plain.is_file():
        return [(plain.name, "missing plain-text outline")]
    rows = []
    for line in plain.read_text(encoding="utf-8").splitlines():
        line = line.lstrip()  # lemma rows are indented under their entry
        if line.startswith(("NBG-", "P.", "K.", "L.")) or line[:1].isdigit():
            num, kind, name, *_ = line.split()
            rows.append((num, kind, name))
        elif line.startswith(("Typ ", "Con ")):  # unnumbered MKTD1 declarations
            kind, name, *_ = line.split()
            rows.append(("", kind, name))
    if not rows or len(rows) != len(parser.entries):
        return [(path.name, f"{len(parser.entries)} HTML names for {len(rows)} outline rows")]
    index = path.parent / "symbols/index.html"
    symbols = {}
    if path.stem == "outline_mktd2" and index.is_file():
        links = OutlineNames("kernel-symbol")
        links.feed(index.read_text(encoding="utf-8"))
        symbols = {label: "symbols/" + href for tag, href, label in links.entries if tag == "a"}
    errors = []
    destinations = {}
    for (number, kind, name), (tag, href, label) in zip(rows, parser.entries):
        if href in destinations and destinations[href] != name:
            errors.append((href, "duplicate outline destination"))
        destinations[href] = name
        if path.stem == "outline_mktd1" and kind in ("Typ", "Con"):
            # MKTD1 symbol pages have descriptive slugs (fm-sort.html); any symbol page will do
            destination = href if href.startswith("symbols/") else "symbols/"
        elif path.stem == "outline_mktd1":
            section = {"thm": "theorems", "lem": "theorems", "axm": "axioms", "def": "definitions",
                       "stm": "statements", "rul": "rules"}[name.partition("_")[0]]
            destination = f"{section}/{name}.html"
        elif number.startswith("NBG-"):
            group = {"thm": "theorems", "axm": "axioms", "def": "definitions"}[name.partition("_")[0]]
            destination = f"{group}/{name}.html"
        elif kind in ("Con", "Typ"):  # declarations link to their symbol pages
            destination = symbols.get(name)
        else:
            group = "axioms" if kind == "Axm" else "postulates"
            destination = f"{group}/{name}.html"
        if tag != "a" or label != name or href != destination:
            errors.append((name, f"expected a name link to {destination}"))
    return errors


def iter_html_files(root):
    out = []
    for directory, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        out.extend(os.path.join(directory, name) for name in sorted(files)
                   if name.endswith(".html"))
    return out


def run_verification(root=SITE_DIR):
    root = Path(root).resolve()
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

    errors = []
    for outline, database in (("outline_mktd1", "theory_db.json"), ("outline_mktd2", "nbg_library.json")):
        base = root / "generated" / outline[-5:].upper() / outline
        if (((base.parent.parent / (outline + ".txt")).is_file() or (base.parent.parent / database).is_file())
                and not base.with_suffix(".html").is_file()):
            errors.append((str(base.with_suffix(".html").relative_to(root)), outline, "missing HTML outline"))
    scroll_errors = []
    checked_references = 0
    checked_anchors = 0
    for path in map(Path, iter_html_files(root)):
        page = parse(path)
        relative = str(path.relative_to(root))
        if relative.startswith("generated/") and relative.split("/")[1] not in {"MKTD1", "MKTD2"}:
            errors.append((relative, relative, "HTML outside assistant trees"))
        if relative in ("generated/MKTD1/outline_mktd1.html", "generated/MKTD2/outline_mktd2.html"):
            errors.extend((relative, name, reason) for name, reason in outline_errors(path))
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
            if anchor and target.suffix.lower() in (".html", ".htm"):
                checked_anchors += 1
                if anchor not in parse(target).anchors:
                    errors.append((relative, link, "missing anchor"))
        for label in page.scroll_targets:
            # embedding.html routes numbered buttons to generated section files.
            section = re.match(r"\s*([1-5])\s*[.)]", label)
            if section:
                target = root / "generated/MKTD1/sections" / f"sec-{section[1]}.html"
                if not target.is_file():
                    scroll_errors.append((relative, label, "missing section"))
            else:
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
