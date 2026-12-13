"""Run in Chromium. A browser cannot report the state of a search index."""
import unittest
from playwright.sync_api import sync_playwright
from capture import capture, observe
from server import running


class Browser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = sync_playwright().start()
        cls.browser = cls.driver.chromium.launch()
        print("Chromium", cls.browser.version, flush=True)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.driver.stop()

    def test_document_and_hydration(self):
        for patched in (False, True):
            with running(patched=patched) as origin:
                for section in ("art", "music", "books", "draft"):
                    data = observe(self.browser, origin, f"/departments/{section}/")
                    self.assertEqual(data["status"], 200)
                    self.assertNotIn('<meta name="robots"', data["source"])
                    self.assertEqual(data["dom"]["robots"],
                                     [] if section == "draft" else ["index,follow"])
                    restricted = section == "draft" or (section != "books" and not patched)
                    self.assertEqual(data["x_robots_tag"], ["noindex"] if restricted else [])
                    self.assertIn(section.title(), data["dom"]["main"])

    def test_teaching_capture(self):
        data = capture(self.browser, "time")
        self.assertIn("Disallow: /compare/", data["robots.txt"])
        self.assertEqual(data["pages"][0]["x_robots_tag"], [])
        self.assertIn("2026-10-08T09:30Z", data["synthetic_csv"]["inspection.csv"])

    def test_catalog(self):
        for display in (False, True):
            with running(display_only=display) as origin:
                def dom(path):
                    return observe(self.browser, origin, path)["dom"]

                first = dom("/shoes/")
                self.assertEqual(first, dom("/shoes/?utm_source=mail"))
                self.assertIn(origin + "/shoes/?page=2", first["links"])
                black = dom("/shoes/black/")
                self.assertEqual("Sand" in black["main"], display)
                second = dom("/shoes/?page=2")
                self.assertEqual(second["canonical"], origin + "/shoes/?page=2")
                self.assertIn(origin + "/products/3/", second["links"])
                self.assertEqual(second, dom("/shoes/?page=2&utm_source=mail"))
                self.assertIn("Trail", dom("/products/3/")["main"])


if __name__ == "__main__":
    unittest.main()
