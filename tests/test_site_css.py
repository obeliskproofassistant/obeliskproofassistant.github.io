#!/usr/bin/env python3
"""
test_site_css.py: the site's style is static and reaches every page.

Invariant (css/site.css header): generators emit a link, never CSS, so a change of look is
an edit of a file in css/ and needs no regeneration. Every page reaches css/site.css, directly
or through a stylesheet that imports it; no page links a generated stylesheet.
"""

import re
import unittest
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent.parent
SITE_CSS = "site.css"
LINK = re.compile(r'<link[^>]+rel="stylesheet"[^>]+href="([^"]+)"')
IMPORT = re.compile(r'@import url\("([^"]+)"\)')


def resolve(base, href):
    """The file a stylesheet link or import names, or None for an external URL."""
    if href.startswith(("http://", "https://", "//")):
        return None
    href = href.split("?")[0]
    target = REPO_DIR / href.lstrip("/") if href.startswith("/") else base.parent / href
    return target.resolve()


def reaching_files():
    """css/site.css and the static stylesheets that @import it."""
    site = (REPO_DIR / "css" / SITE_CSS).resolve()
    found = {site}
    for css in [*(REPO_DIR / "css").glob("*.css"), REPO_DIR / "styles.css"]:
        if any(resolve(css, t) == site for t in IMPORT.findall(css.read_text(encoding="utf-8"))):
            found.add(css.resolve())
    return found


def pages():
    # [WHY] #8493: outlines/*.html work offline, so they carry the style written into them
    # (set_theory_prover tools/outline_standalone.py) instead of linking it.
    skip = ("frozen", ".claude", "node_modules", "assets", "outlines")
    for path in sorted(REPO_DIR.rglob("*.html")):
        rel = path.relative_to(REPO_DIR)
        if rel.parts[0] in skip or path.is_symlink():
            continue
        yield rel, path, path.read_text(encoding="utf-8", errors="replace")


class TestSiteCss(unittest.TestCase):
    def test_every_page_reaches_site_css(self):
        reaching = reaching_files()
        missing = [str(rel) for rel, path, text in pages()
                   if "<head" in text and not any(resolve(path, h) in reaching for h in LINK.findall(text))]
        self.assertEqual(missing, [], f"{len(missing)} pages do not reach css/{SITE_CSS}")

    def test_no_page_links_a_generated_stylesheet(self):
        offending = [str(rel) for rel, path, text in pages()
                     if any("generated/" in h for h in LINK.findall(text))]
        self.assertEqual(offending, [], f"{len(offending)} pages link a stylesheet under generated/")


if __name__ == "__main__":
    unittest.main()
