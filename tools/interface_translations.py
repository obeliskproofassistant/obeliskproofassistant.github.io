#!/usr/bin/env python3
"""List the texts of the interface that have no German translation in js/language_de.js.

The pages are opened in a browser in German and every text that js/language.js looks up is collected, also those
that scripts write after a click. Prints JSON: "missing" (page to texts, as keys of js/language_de.js) and "unused"
(keys that no page uses any more; delete them). Exit code 1 if either list has something in it.
How the languages work: PROJECT.dev.md, "Languages".
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import sys
import threading

SITE = Path(__file__).resolve().parents[1]
# Each page that loads js/language.js, and the buttons whose scripts write further texts.
PAGES = {
    "index.html": ["#mobile-header-toggle-btn", "#stcm-icon"],
    "about.html": ["#theme-toggle-btn"],
    "outlines/index.html": ["#outline-buttons-toggle"],
}


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


def serve():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=str(SITE)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_port}/"


def open_page(browser, address, language):
    """A new visitor's page in the language; nothing is loaded from other sites, and no outline."""
    context = browser.new_context()
    context.route("**/*", lambda route: route.continue_() if "127.0.0.1" in route.request.url
                  and not route.request.url.endswith("/outline.html") else route.abort())
    context.add_init_script(f"localStorage.getItem('opa_language') ?? localStorage.setItem('opa_language', '{language}')")
    page = context.new_page()
    page.goto(address)
    page.wait_for_function(f"document.documentElement.lang === '{language}'")
    return page


def use_search(page):
    """Bring up every text that js/search.js writes: lists that cannot be read, a result, none."""
    unreadable = lambda route: route.abort()
    page.route("**/generated/*", unreadable)
    page.fill("#search-field", "class")
    page.wait_for_function("document.querySelector('#search-state').textContent.length > 0")
    page.wait_for_timeout(500)
    page.unroute("**/generated/*", unreadable)
    for text in ("empty class", "no such entry anywhere"):
        page.fill("#search-field", text)
        page.wait_for_timeout(300)
        page.evaluate("siteSearch.load()")
        page.wait_for_timeout(300)


def report():
    from playwright.sync_api import sync_playwright

    server, site = serve()
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            missing, used = {}, set()
            for address, buttons in PAGES.items():
                page = open_page(browser, site + address, "de")
                for button in buttons:
                    for _ in range(2):  # the second click brings the first text back
                        page.evaluate("button => document.querySelector(button)?.click()", button)
                        page.wait_for_timeout(100)
                if address == "about.html":
                    use_search(page)
                found = page.evaluate("siteLanguage.report()")
                used.update(found["used"])
                if found["missing"]:
                    missing[address] = found["missing"]
            keys = page.evaluate("""async () => {
                let keys;
                const apply = siteLanguage.german;
                siteLanguage.german = (translations, same) => { keys = Object.keys(translations).concat(same); };
                (0, eval)(await (await fetch('../js/language_de.js')).text());
                siteLanguage.german = apply;
                return keys;
            }""")
            browser.close()
    finally:
        server.shutdown()
    return {"missing": missing, "unused": [key for key in keys if key not in used]}


if __name__ == "__main__":
    result = report()
    print(json.dumps(result, ensure_ascii=False, indent=1))
    sys.exit(bool(result["missing"] or result["unused"]))
