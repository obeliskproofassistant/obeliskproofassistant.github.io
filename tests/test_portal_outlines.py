import unittest
from pathlib import Path
from urllib.parse import urljoin

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


HOME = (Path(__file__).resolve().parents[1] / "index.html").as_uri()
OUTLINES = (Path(__file__).resolve().parents[1] / "outlines/index.html").as_uri()


# the outline of MKTD1 is called MKTD1A; the page keeps the name of the system
NAME = {"MKTD1": "MKTD1A"}


def outline_frame(frame):
    """The document of the shown outline (the hidden outlines have the same frame name)."""
    return frame.locator("body").element_handle().owner_frame()


@unittest.skipUnless(sync_playwright, "requires Playwright with Chromium")
class TestPortalOutlines(unittest.TestCase):
    def test_outline_switch_and_full_page_entries(self):
        with sync_playwright() as pw, pw.chromium.launch() as browser:
            for width, theory in ((1280, "MKTD1"), (390, "MKTD3")):
                with self.subTest(width=width, theory=theory), browser.new_page(
                    viewport={"width": width, "height": 800}
                ) as page:
                    page.route("https://**", lambda route: route.abort())
                    page.goto(HOME)
                    intro = page.locator("#left-pane").bounding_box()
                    outline = page.locator("#right-pane").bounding_box()
                    if width == 390:
                        self.assertLess(outline["y"], 100)
                        self.assertGreaterEqual(intro["y"], outline["y"] + outline["height"] - 1)
                        page.locator("#stcm-banner .stcm-reject-all").click()
                        page.get_by_role("button", name="About and Intro", exact=True).click()
                        page.wait_for_function("document.getElementById('left-pane').getBoundingClientRect().top < 5")
                        page.get_by_role("button", name="Theory Outline", exact=True).click()
                        page.wait_for_function("window.scrollY < 2")
                    else:
                        self.assertLess(intro["x"], outline["x"])
                        self.assertEqual(intro["y"], outline["y"])
                    # 2026-12-08: the viewer is outlines/index.html, framed by the portal as #outlines-pane.
                    link_outlines = page.locator('#portal-nav-actions a[href="outlines/index.html"]')
                    self.assertEqual(link_outlines.inner_text().strip(), "Outlines")
                    viewer = page.frame_locator("#outlines-pane")
                    frame = viewer.frame_locator("#portal-outline")
                    for selected in ("MKTD1", "MKTD1B", "MKTD2", "MKTD3", "MKTD1", theory):
                        button = viewer.get_by_role("button", name=NAME.get(selected, selected) + " outline", exact=True)
                        button.click()
                        frame.locator(f'body[data-theory="{selected}"]').wait_for()
                        self.assertEqual(button.get_attribute("aria-pressed"), "true")
                        self.assertEqual(viewer.locator(".outline-switch [aria-pressed=true]").count(), 1)
                        if selected == "MKTD3":
                            colors = [frame.locator(f'a.sym-link:is([data-symbol-page$="{token}"], [href$="{token}"])').first.evaluate(
                                "(el) => getComputedStyle(el).color")
                                for token in ("pi-binder.html", "prop-sort.html", "in-pred.html")]
                            self.assertEqual(len(set(colors)), len(colors))
                        if selected == theory:
                            local_link = frame.locator('a.sym-link[data-symbol-page][href^="#"]').first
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
                        formats = ({"ZFCT": ["zfct"], "NBGT": ["nbgt"], "MKTD1": ["mktd1"],
                                    "MKTD2": ["mktd2"], "MKTD3": ["mktd3"]}.get(selected, [])
                                   + (["obt"] if (generated / (selected + ".obt")).is_file() else [])
                                   + (["txt"] if (generated / (NAME.get(selected, selected) + "_outline.txt")).is_file() else [])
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
                    self.assertEqual(viewer.get_by_role("button", name="MKTD3 outline").get_attribute("aria-pressed"), "true")
                    self.assertTrue(page.url.endswith("#outline-mktd3"))
                    viewer.get_by_role("button", name=NAME.get(theory, theory) + " outline", exact=True).click()
                    frame.locator(f'body[data-theory="{theory}"]').wait_for()
                    self.assertEqual(frame.locator('a[href^="#"]').first.get_attribute("target"), "_self")
                    link = frame.locator('a.ol-name[href^="theorems/"]').first
                    link.evaluate("(a) => { for (let e = a; e; e = e.parentElement) "
                                  "if (e.tagName === 'DETAILS') e.open = true; }")
                    destination = urljoin(outline_frame(frame).url, link.get_attribute("href"))
                    with browser.new_page(java_script_enabled=False) as standalone:
                        standalone.goto(outline_frame(frame).url)
                        self.assertTrue(standalone.get_by_role("heading", name=NAME.get(theory, theory) + " outline").is_visible())
                        generated = Path(__file__).resolve().parents[1] / "generated"
                        text_format = "obt" if (generated / (theory + ".obt")).is_file() else "txt"
                        self.assertTrue(standalone.get_by_role("link", name=text_format, exact=True).is_visible())
                    link.click()
                    page.wait_for_url(destination)
                    self.assertEqual(len(page.frames), 1)
                    page.go_back()
                    back = page.frame_locator("#outlines-pane")
                    back.frame_locator("#portal-outline").locator(f'body[data-theory="{theory}"]').wait_for()
                    self.assertEqual(back.get_by_role("button", name=NAME.get(theory, theory) + " outline").get_attribute("aria-pressed"), "true")

    def test_outlines_page_standalone(self):
        with sync_playwright() as pw, pw.chromium.launch() as browser, browser.new_page() as page:
            page.route("https://**", lambda route: route.abort())
            page.goto(OUTLINES)
            self.assertTrue(page.get_by_role("link", name="Obelisk home").is_visible())
            frame = page.frame_locator("#portal-outline")
            frame.locator('body[data-theory="MKTD1"]').wait_for()
            page.get_by_role("button", name="MKTD3 outline", exact=True).click()
            frame.locator('body[data-theory="MKTD3"]').wait_for()
            self.assertTrue(page.url.endswith("#outline-mktd3"))
            page.reload()
            frame.locator('body[data-theory="MKTD3"]').wait_for()
            self.assertEqual(page.get_by_role("button", name="MKTD3 outline").get_attribute("aria-pressed"), "true")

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
                    systems = [b.inner_text().split()[0] for b in viewer.locator("button[data-outline]").all()
                               if b.get_attribute("data-theory") != "math"]
                    self.assertIn("MKTD1A", systems)
                    theory_of = {name: system for system, name in NAME.items()}

                    def show(system):
                        viewer.get_by_role("button", name=system + " outline", exact=True).click()
                        frame = viewer.frame_locator("#portal-outline")
                        frame.locator(f'body[data-theory="{theory_of.get(system, system)}"]').wait_for()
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
                    for system in systems[::-1] + systems[::2] + systems[1::2]:
                        self.assertEqual(show(system).evaluate(state), left[system], system)
