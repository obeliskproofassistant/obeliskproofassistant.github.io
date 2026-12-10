import unittest
from pathlib import Path
from urllib.parse import urljoin

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None


HOME = (Path(__file__).resolve().parents[1] / "index.html").as_uri()
OUTLINES = (Path(__file__).resolve().parents[1] / "outlines/index.html").as_uri()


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
                    for selected in ("MKTD1", "MKTD2", "MKTD3", "MKTD1", theory):
                        button = viewer.get_by_role("button", name=selected + " outline", exact=True)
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
                            self.assertEqual(page.frame(name="portal-outline").url.split("#")[-1], target_id)
                        self.assertTrue(frame.locator(".outline-heading").is_hidden())
                        self.assertEqual(frame.locator("button, .page-provenance, a.ol-num").count(), 0)
                        self.assertTrue(viewer.locator("#outline-text").get_attribute("href").endswith(
                            selected + "_outline.txt"))
                    viewer.get_by_role("button", name="MKTD3 outline", exact=True).click()
                    frame.locator('body[data-theory="MKTD3"]').wait_for()
                    page.wait_for_function("location.hash === '#outline-mktd3'")
                    page.reload()
                    frame.locator('body[data-theory="MKTD3"]').wait_for()
                    self.assertEqual(viewer.get_by_role("button", name="MKTD3 outline").get_attribute("aria-pressed"), "true")
                    self.assertTrue(page.url.endswith("#outline-mktd3"))
                    viewer.get_by_role("button", name=theory + " outline", exact=True).click()
                    frame.locator(f'body[data-theory="{theory}"]').wait_for()
                    self.assertEqual(frame.locator('a[href^="#"]').first.get_attribute("target"), "_self")
                    link = frame.locator('a.ol-name[href^="theorems/"]').first
                    link.evaluate("(a) => { for (let e = a; e; e = e.parentElement) "
                                  "if (e.tagName === 'DETAILS') e.open = true; }")
                    destination = urljoin(page.frame(name="portal-outline").url, link.get_attribute("href"))
                    with browser.new_page(java_script_enabled=False) as standalone:
                        standalone.goto(page.frame(name="portal-outline").url)
                        self.assertTrue(standalone.get_by_role("heading", name=theory + " outline").is_visible())
                        self.assertTrue(standalone.get_by_role("link", name="Plain text").is_visible())
                    link.click()
                    page.wait_for_url(destination)
                    self.assertEqual(len(page.frames), 1)
                    page.go_back()
                    back = page.frame_locator("#outlines-pane")
                    back.frame_locator("#portal-outline").locator(f'body[data-theory="{theory}"]').wait_for()
                    self.assertEqual(back.get_by_role("button", name=theory + " outline").get_attribute("aria-pressed"), "true")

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
