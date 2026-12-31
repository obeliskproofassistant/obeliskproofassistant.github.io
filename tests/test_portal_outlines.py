from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import threading
import unittest
from pathlib import Path
from urllib.parse import urljoin

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


HOME = (Path(__file__).resolve().parents[1] / "index.html").as_uri()
OUTLINES = (Path(__file__).resolve().parents[1] / "outlines/index.html").as_uri()


def outline_frame(frame):
    """The document of the shown outline (the hidden outlines have the same frame name)."""
    return frame.locator("body").element_handle().owner_frame()


def part_with(frame, selector):
    """Go to the next parts of a big outline until one has the element."""
    while not frame.locator(selector).count():
        number = frame.locator(".outline-parts summary").inner_text().split()[0]
        frame.locator('.outline-parts a[rel="next"]').click()
        frame.locator(f'.outline-parts summary:has-text("{int(number) + 1} of ")').wait_for()
    return frame.locator(selector).first


@unittest.skipUnless(sync_playwright, "requires Playwright with Chromium")
class TestPortalOutlines(unittest.TestCase):
    def test_outline_switch_and_full_page_entries(self):
        with sync_playwright() as pw, pw.chromium.launch() as browser:
            for width, theory in ((1280, "MKTD1A"), (390, "MKTD3")):
                with self.subTest(width=width, theory=theory), browser.new_page(
                    viewport={"width": width, "height": 800}
                ) as page:
                    page.route("https://**", lambda route: route.abort())
                    page.goto(HOME)
                    intro = page.locator("#left-pane").bounding_box()
                    outline = page.locator("#right-pane").bounding_box()
                    if width == 390:
                        # Morty, 2026-12-30: on a phone the introduction comes first, and the buttons of the outlines are folded
                        self.assertLess(intro["y"], 100)
                        self.assertGreaterEqual(outline["y"], intro["y"] + intro["height"] - 1)
                        page.locator("#stcm-banner .stcm-reject-all").click()
                        page.get_by_role("button", name="Theory Outline", exact=True).click()
                        page.wait_for_function("document.getElementById('right-pane').getBoundingClientRect().top < 5")
                        page.get_by_role("button", name="About and Intro", exact=True).click()
                        page.wait_for_function("window.scrollY < 2")
                        page.get_by_role("button", name="Theory Outline", exact=True).click()
                        page.frame_locator("#outlines-pane").get_by_role("button", name="Show buttons").click()
                    else:
                        self.assertLess(intro["x"], outline["x"])
                        self.assertEqual(intro["y"], outline["y"])
                    # 2026-12-08: the viewer is outlines/index.html, framed by the portal as #outlines-pane.
                    link_outlines = page.locator('#portal-nav-actions a[href="outlines/index.html"]')
                    self.assertEqual(link_outlines.inner_text().strip(), "Outlines")
                    viewer = page.frame_locator("#outlines-pane")
                    frame = viewer.frame_locator("#portal-outline")
                    for selected in ("MKTD1A", "MKTD1B", "MKTD2", "MKTD3", "MKTD1A", theory):
                        button = viewer.get_by_role("button", name=selected + " outline", exact=True)
                        button.click()
                        frame.locator(f'body[data-theory="{selected}"]').wait_for()
                        self.assertEqual(button.get_attribute("aria-pressed"), "true")
                        self.assertEqual(viewer.locator(".outline-switch [aria-pressed=true]").count(), 1)
                        if selected == "MKTD3":
                            # the signs lead to the rows of the outline; one row TypeDeclaration has all rules of a type
                            for row in ("Pi", "prop", "In"):
                                self.assertRegex(part_with(frame, f'[id="{row}"]').inner_text(),
                                                 rf"^[0-9.]+\s+TypeDeclaration {row}\b")
                            colors = [part_with(frame, f'a.sym-link[href$="#{token}"]').evaluate(
                                "(el) => getComputedStyle(el).color")
                                for token in ("Pi", "prop", "In")]
                            self.assertEqual(len(set(colors)), len(colors))
                        if selected == theory:
                            local_link = frame.locator('a.sym-link[href^="#"]').first
                            local_link.evaluate("(a) => { for (let e = a; e; e = e.parentElement) "
                                                "if (e.tagName === 'DETAILS') e.open = true; }")
                            target_id = local_link.get_attribute("href")[1:]
                            local_link.click()
                            target = frame.locator(f'[id="{target_id}"]')
                            self.assertTrue(target.is_visible())
                            self.assertEqual(outline_frame(frame).url.split("#")[-1], target_id)
                        self.assertTrue(frame.locator(".outline-heading").is_hidden())
                        self.assertEqual(frame.locator("button, .page-provenance, a.ol-num").count(), 0)
                        downloads = viewer.locator("#outline-downloads a[download]")
                        # [WHY] #8493: a theory offers a theory file (obt) and an outline without
                        # proofs (txt) only where the generators write them.
                        generated = Path(__file__).resolve().parents[1] / "generated"
                        formats = ({"ZFCT": ["zfct"], "NBGT": ["nbgt"], "MKTD1A": ["mktd1"],
                                    "MKTD2": ["mktd2"], "MKTD3": ["mktd3"]}.get(selected, [])
                                   + (["obt"] if (generated / (selected + ".obt")).is_file() else [])
                                   + (["txt"] if (generated / (selected + "_outline.txt")).is_file() else [])
                                   + ["html", "pdf"])
                        self.assertEqual(downloads.all_inner_texts(), formats)
                        if "obt" in formats:
                            self.assertTrue(downloads.nth(formats.index("obt")).get_attribute("href").endswith(
                                selected + ".obt"))
                    viewer.get_by_role("button", name="MKTD3 outline", exact=True).click()
                    frame.locator('body[data-theory="MKTD3"]').wait_for()
                    page.wait_for_function("location.hash === '#outline-mktd3'")
                    page.reload()
                    frame.locator('body[data-theory="MKTD3"]').wait_for()
                    if width == 390:
                        viewer.get_by_role("button", name="Show buttons").click()
                    self.assertEqual(viewer.get_by_role("button", name="MKTD3 outline").get_attribute("aria-pressed"), "true")
                    self.assertTrue(page.url.endswith("#outline-mktd3"))
                    viewer.get_by_role("button", name=theory + " outline", exact=True).click()
                    frame.locator(f'body[data-theory="{theory}"]').wait_for()
                    self.assertEqual(frame.locator('a[href^="#"]').first.get_attribute("target"), "_self")
                    link = part_with(frame, 'a.ol-name[href^="theorems/"]')
                    link.evaluate("(a) => { for (let e = a; e; e = e.parentElement) "
                                  "if (e.tagName === 'DETAILS') e.open = true; }")
                    destination = urljoin(outline_frame(frame).url, link.get_attribute("href"))
                    with browser.new_page(java_script_enabled=False) as standalone:
                        standalone.goto(outline_frame(frame).url)
                        self.assertTrue(standalone.get_by_role("heading", name=theory + " outline").is_visible())
                        generated = Path(__file__).resolve().parents[1] / "generated"
                        text_format = "obt" if (generated / (theory + ".obt")).is_file() else "txt"
                        self.assertTrue(standalone.get_by_role("link", name=text_format, exact=True).is_visible())
                    link.click()
                    page.wait_for_url(destination)
                    self.assertEqual(len(page.frames), 1)
                    page.go_back()
                    back = page.frame_locator("#outlines-pane")
                    back.frame_locator("#portal-outline").locator(f'body[data-theory="{theory}"]').wait_for()
                    pressed = back.locator(".outline-switch [aria-pressed=true]")
                    self.assertEqual(pressed.inner_text(), theory + " outline")

    def test_outlines_page_standalone(self):
        with sync_playwright() as pw, pw.chromium.launch() as browser, browser.new_page() as page:
            page.route("https://**", lambda route: route.abort())
            page.goto(OUTLINES)
            self.assertTrue(page.get_by_role("link", name="Obelisk home").is_visible())
            frame = page.frame_locator("#portal-outline")
            frame.locator('body[data-theory="MKTD1A"]').wait_for()
            page.get_by_role("button", name="MKTD3 outline", exact=True).click()
            frame.locator('body[data-theory="MKTD3"]').wait_for()
            self.assertTrue(page.url.endswith("#outline-mktd3"))
            page.reload()
            frame.locator('body[data-theory="MKTD3"]').wait_for()
            self.assertEqual(page.get_by_role("button", name="MKTD3 outline").get_attribute("aria-pressed"), "true")

    def served(self):
        """The address of the site on a server of this test."""
        class Quiet(SimpleHTTPRequestHandler):
            def log_message(self, *args):
                pass

        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Quiet, directory=Path(__file__).resolve().parents[1]))
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        return f"http://127.0.0.1:{server.server_port}/"

    def test_a_proof_of_a_library_unfolds_in_its_outline(self):
        """Its page is a whole theory file; the outline shows the lines of the proof only."""
        site = self.served()
        with sync_playwright() as pw, pw.chromium.launch() as browser, browser.new_page() as page:
            page.route("https://**", lambda route: route.abort())
            page.goto(site + "FunctionalAnalysis/outline.html#riesz_theorem")
            page.wait_for_url("**/outline-*.html#riesz_theorem")
            row = page.locator("#riesz_theorem")
            dots = row.locator("a.ol-dots")
            first, last = [int(n[1:]) for n in (dots.get_attribute("href").split("#")[1], dots.get_attribute("data-last"))]
            source = site + dots.get_attribute("href").removeprefix("../").split("#")[0].replace(".html", ".obt")
            lines = page.request.get(source).text().split("\n")
            dots.click()
            shown = row.locator(".ol-proof-body .obt").text_content()
            self.assertEqual(shown.count("\n"), last - first + 1)
            self.assertEqual(shown.split()[0], lines[first - 1].split()[0])
            row.get_by_role("button", name="Proof.").click()
            self.assertEqual(row.locator(".ol-proof-body").count(), 0)

    def test_parts_of_a_big_outline(self):
        """Operator 2026-12-29: previous, number and name, next under the buttons; a reload shows the same part."""
        # [WHY] Pages of file:// share no sessionStorage, so the part would be forgotten: the test has a server.
        site = self.served()
        with sync_playwright() as pw, pw.chromium.launch() as browser, browser.new_page() as page:
            page.route("https://**", lambda route: route.abort())
            page.goto(site + "outlines/index.html")
            frame = page.frame_locator("#portal-outline")
            frame.locator('body[data-theory="MKTD1A"]').wait_for()
            bar = frame.locator(".outline-parts")
            if not bar.count():
                self.skipTest("the published outline of MKTD1A has no parts yet")
            self.assertEqual(bar.locator('a[rel="prev"]').count(), 0)
            bar.locator('a[rel="next"]').click()
            frame.locator('.outline-parts summary:has-text("2 of ")').wait_for()
            page.reload()
            frame.locator('.outline-parts summary:has-text("2 of ")').wait_for()
            bar.locator("summary").click()
            bar.locator("li a").last.click()
            frame.locator('.outline-parts:not(:has(a[rel="next"]))').wait_for()
            row = frame.locator("main [id]:has(> .ol-num)").last.get_attribute("id")
            page.goto(site + "MKTD1A/outline.html#" + row)
            page.wait_for_url("**/outline-*.html#" + row)
            page.locator(f'[id="{row}"]').wait_for()

    def test_the_buttons_can_be_hidden(self):
        """Operator 2026-12-28: one button hides the header. A page load shows it on the outlines
        page, and hides it in the portal on a phone (Morty, 2026-12-30)."""
        with sync_playwright() as pw, pw.chromium.launch() as browser:
            for start in (OUTLINES, HOME):
                with self.subTest(start=start), browser.new_page(viewport={"width": 360, "height": 640}) as page:
                    page.route("https://**", lambda route: route.abort())
                    page.goto(start)
                    if start == HOME:
                        page.locator("#stcm-banner .stcm-reject-all").click()
                    viewer = page if start == OUTLINES else page.frame_locator("#outlines-pane")
                    buttons = viewer.locator("#outline-buttons")
                    outline = viewer.locator("#portal-outline")
                    if start == HOME:
                        self.assertTrue(buttons.is_hidden())
                        viewer.get_by_role("button", name="Show buttons", exact=True).click()
                    viewer.get_by_role("button", name="ZFCT outline", exact=True).click()
                    self.assertEqual(viewer.locator("#outline-current").inner_text(), "ZFCT outline")
                    self.assertTrue(buttons.is_visible())
                    shown = outline.bounding_box()["height"]
                    viewer.get_by_role("button", name="Hide buttons", exact=True).click()
                    self.assertTrue(buttons.is_hidden())
                    self.assertGreater(outline.bounding_box()["height"], max(shown, 0.85 * 640))
                    toggle = viewer.get_by_role("button", name="Show buttons", exact=True)
                    self.assertEqual(toggle.get_attribute("aria-expanded"), "false")
                    toggle.click()
                    self.assertEqual(outline.bounding_box()["height"], shown)
                    viewer.get_by_role("button", name="Hide buttons", exact=True).click()
                    page.reload()
                    viewer.get_by_role("button", name="Show buttons" if start == HOME else "Hide buttons", exact=True).wait_for()
                    self.assertEqual(buttons.is_visible(), start == OUTLINES)

    def test_every_outline_keeps_its_position(self):
        """Operator 2026-12-14: switching between the systems does not forget the vertical position."""
        with sync_playwright() as pw, pw.chromium.launch() as browser:
            for start in (OUTLINES, HOME):
                with self.subTest(start=start), browser.new_page(viewport={"width": 1280, "height": 800}) as page:
                    page.route("https://**", lambda route: route.abort())
                    page.goto(start)
                    viewer = page if start == OUTLINES else page.frame_locator("#outlines-pane")
                    viewer.locator("button[data-outline]").first.wait_for()
                    # the part Mathematics is not the outline of a system
                    systems = {b.get_attribute("data-outline").split("/")[1]: b.inner_text()
                               for b in viewer.locator("button[data-outline]").all() if b.get_attribute("data-theory") != "math"}
                    self.assertIn("MKTD1A", systems)
                    self.assertIn("FunctionalAnalysis", systems)

                    def show(system):
                        viewer.get_by_role("button", name=systems[system], exact=True).click()
                        frame = viewer.frame_locator("#portal-outline")
                        frame.locator(f'body[data-theory="{system}"]').wait_for()
                        return outline_frame(frame)

                    state = "() => [window.scrollY, [...document.querySelectorAll('details')].findIndex((d) => !d.open)]"
                    left = {}
                    for i, system in enumerate(systems):
                        outline = show(system)
                        outline.wait_for_load_state()
                        outline.evaluate("(y) => { for (const d of document.querySelectorAll('details')) d.open = true; "
                                         "document.querySelector('details').open = false; window.scrollTo(0, y); }",
                                         300 + 100 * i)
                        left[system] = outline.evaluate(state)
                        self.assertEqual(left[system], [300 + 100 * i, 0])
                    for system in [*systems][::-1] + [*systems][::2] + [*systems][1::2]:
                        self.assertEqual(show(system).evaluate(state), left[system], system)
