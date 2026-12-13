"""Run in Chromium. A browser cannot report the state of a search index."""
import unittest
from unittest.mock import patch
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
                    self.assertEqual(data["source_dom"]["robots"], [])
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

    def test_migration(self):
        data = capture(self.browser, "migration")
        origin = data["origin"]
        pages = {p["path"]: p for p in data["pages"]}
        chain = ["/legacy/books/", "/old/books/", "/departments/books/"]
        for i, path in enumerate(chain):
            page = pages[path]
            self.assertEqual(page["requested_url"], origin + path)
            self.assertEqual([(h["url"], h["status"], h["location"]) for h in page["redirects"]],
                             [(origin + p, 301, dest) for p, dest in zip(chain[i:], chain[i + 1:])])
            self.assertEqual(page["final_url"], origin + chain[-1])
            self.assertEqual(page["status"], 200)
            self.assertIsNone(page["location"])
            self.assertEqual(page["dom"]["canonicals"], [page["final_url"]])
            self.assertEqual(page["dom"]["title"], "Books")
        conflict = pages["/conflict/"]
        self.assertEqual(conflict["link"], [f'<{origin}/shoes/>; rel="canonical"'])
        self.assertEqual(conflict["source_dom"]["canonicals"], [origin + "/conflict/"])
        self.assertEqual(conflict["dom"]["canonicals"], [origin + "/conflict/"])
        self.assertEqual(pages["/missing/"]["status"], 404)

    def test_render(self):
        data = capture(self.browser, "render")
        origin = data["origin"]
        pages = {p["path"]: p for p in data["pages"]
                 if not p["mobile"] and p["accept_language"] == "en"}
        after = pages["/client/"]["after_click"]
        self.assertEqual(after["url"], origin + "/client/trail/")
        self.assertEqual(after["ready"]["outcome"], "matched")
        self.assertEqual(after["dom"]["canonical"], after["url"])
        self.assertEqual(after["dom"]["title"], "Trail")
        self.assertEqual(pages["/client/trail/"]["status"], 404)
        self.assertEqual(pages["/products/3/"]["status"], 200)

        mobile = next(p for p in data["pages"] if p["mobile"])
        self.assertLess(mobile["viewport"]["width"], pages["/slow/"]["viewport"]["width"])
        self.assertNotEqual(mobile["layout_width"], pages["/slow/"]["layout_width"])
        for page in [mobile, pages["/slow/"]]:
            self.assertEqual(page["source_dom"]["title"], "Loading")
            self.assertEqual(page["source_dom"]["links"], [])
            self.assertEqual(page["ready"]["outcome"], "matched")
            self.assertEqual(page["dom"]["title"], "New arrivals")
            self.assertEqual(page["dom"]["links"], [origin + "/products/3/"])
        broken = pages["/broken/"]
        self.assertEqual(broken["status"], 200)
        self.assertEqual(broken["ready"]["outcome"], "timeout")
        self.assertGreater(broken["ready"]["timeout_ms"], 0)
        self.assertEqual(broken["dom"]["title"], "Loading")
        self.assertIn((origin + "/assets/missing.js", 404),
                      [(r["url"], r["status"]) for r in broken["resources"]])

        french = next(p for p in data["pages"] if p["accept_language"] == "fr")
        english = pages["/locale/"]
        self.assertEqual(french["final_url"], english["final_url"])
        self.assertNotEqual(french["etag"], english["etag"])
        for page, lang, title in [(english, "en", "Shoes"), (french, "fr", "Chaussures")]:
            self.assertEqual(page["vary"], "Accept-Language")
            self.assertEqual(page["content_language"], lang)
            self.assertEqual(page["dom"]["lang"], lang)
            self.assertEqual(page["dom"]["title"], title)

    def test_repeated_signals(self):
        headers = {"Link": '</a>; rel="canonical"', "link": '</b>; rel="canonical"',
                   "X-Robots-Tag": "noindex", "X-robots-tag": "nofollow"}
        html = """<meta name="robots" content="index"><meta name="Robots" content="noindex">
        <link rel="canonical" href="/a"><link rel="CANONICAL" href="/b">
        <link rel="alternate" hreflang="fr" href="/fr">"""
        with patch("server.render", return_value=(200, headers, html)), running() as origin:
            page = observe(self.browser, origin, "/")
        self.assertEqual(page["link"], [headers["Link"], headers["link"]])
        self.assertEqual(page["x_robots_tag"], ["noindex", "nofollow"])
        for signals in (page["source_dom"], page["dom"]):
            self.assertEqual(signals["robots"], ["index", "noindex"])
            self.assertEqual(signals["canonicals"], [origin + "/a", origin + "/b"])
            self.assertEqual(signals["alternates"], [{"hreflang": "fr", "href": origin + "/fr"}])

    def test_stays_on_fixture_origin(self):
        with self.assertRaises(ValueError):
            observe(self.browser, "https://example.invalid", "/")
        with running() as other, running() as origin:
            visited = []

            def fixture(base, path, *_):
                visited.append(base)
                if path == "/redirect":
                    return 302, {"Location": other + "/asset"}, ""
                return 200, {}, f'<script src="{other}/script"></script><img src="/redirect">'

            with patch("server.render", side_effect=fixture):
                with self.assertRaises(ValueError):
                    observe(self.browser, origin, "/redirect")
                page = observe(self.browser, origin, "/")
            self.assertNotIn(other, visited)
            self.assertIn(other + "/script", page["blocked"])
            self.assertIn(origin + "/redirect", page["blocked"])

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
