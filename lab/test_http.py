"""GET real loopback documents. Keep expected outcomes independent of the router."""
from html.parser import HTMLParser
from http.client import HTTPConnection
from unittest import TestCase, main
from xml.etree import ElementTree
from server import running


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.links = []
        self.canonicals = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "a" and "href" in values:
            self.links.append(values["href"])
        if tag == "link" and values.get("rel") == "canonical":
            self.canonicals.append(values["href"])


def get(origin, path, expected=200, headers=None):
    connection = HTTPConnection(origin.removeprefix("http://"), timeout=5)
    try:
        connection.request("GET", path, headers=headers or {})
        response = connection.getresponse()
        if response.status != expected:
            raise AssertionError((path, response.status, expected))
        return response.headers, response.read().decode()
    finally:
        connection.close()


class Store(TestCase):
    def test_graph(self):
        for display in (False, True):
            with self.subTest(display=display), running(display_only=display) as origin:
                def page(path):
                    return Page(get(origin, path)[1])

                self.assertIn("/shoes/", page("/").links)
                first = page("/shoes/")
                self.assertEqual(get(origin, "/shoes/")[1], get(origin, "/shoes/?utm_source=mail")[1])
                self.assertEqual(first.canonicals, [origin + "/shoes/"])
                self.assertIn("/shoes/black/", first.links)
                black = page("/shoes/black/")
                self.assertEqual(black.canonicals, [origin + "/shoes/black/"])
                self.assertIn("/products/1/", black.links)
                self.assertEqual("/products/2/" in black.links, display)
                self.assertIn("/shoes/?page=2", first.links)
                second = page("/shoes/?page=2")
                self.assertEqual(second.canonicals, [origin + "/shoes/?page=2"])
                for query in ("page=2&utm_source=mail", "utm_source=mail&page=2"):
                    mixed = page("/shoes/?" + query)
                    self.assertEqual(mixed.canonicals, second.canonicals)
                    self.assertEqual(mixed.links, second.links)
                self.assertIn("/products/3/", second.links)
                for path in ["/", "/shoes/", "/shoes/black/", "/shoes/?utm_source=mail"]:
                    self.assertNotIn("/products/3/", page(path).links)
                self.assertIn("Trail", get(origin, "/products/3/")[1])
                get(origin, "/shoes/?page=3", 404)

    def test_headers_and_scope(self):
        for patched in (False, True):
            with self.subTest(patched=patched), running(patched=patched) as origin:
                for section in ("art", "music", "books", "draft"):
                    headers, body = get(origin, f"/departments/{section}/")
                    excluded = section == "draft" or (section in ("art", "music") and not patched)
                    self.assertEqual(headers.get_all("X-Robots-Tag", []),
                                     ["noindex"] if excluded else [])
                    self.assertNotIn('<meta name="robots"', body)
                self.assertIn("Disallow: /compare/", get(origin, "/robots.txt")[1])
                self.assertEqual(get(origin, "/compare/")[0]["X-Robots-Tag"], "noindex")

    def test_old_address(self):
        with running() as origin:
            old = get(origin, "/legacy/books/", 301)[0]["Location"]
            self.assertEqual(old, "/old/books/")
            dest = get(origin, old, 301)[0]["Location"]
            self.assertEqual(dest, "/departments/books/")
            self.assertEqual(Page(get(origin, dest)[1]).canonicals, [origin + dest])
            get(origin, "/missing/", 404)

    def test_sitemap_inventory(self):
        ns = {"": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        with running() as origin:
            headers, index = get(origin, "/sitemap.xml")
            self.assertEqual(headers.get_content_type(), "application/xml")
            self.assertEqual(ElementTree.fromstring(index).findtext("sitemap/loc", namespaces=ns),
                             origin + "/catalog.xml")
            headers, catalog = get(origin, "/catalog.xml")
            self.assertEqual(headers.get_content_type(), "application/xml")
            items = [loc.text for loc in ElementTree.fromstring(catalog).findall("url/loc", ns)]
            self.assertIn(origin + "/old/books/", items)
            get(origin, "/old/books/", 301)
            self.assertIn(origin + "/products/1/", items)
            self.assertNotIn(origin + "/products/3/", items)
            self.assertIn("/products/3/", Page(get(origin, "/shoes/?page=2")[1]).links)
            get(origin, "/products/3/")

    def test_canonical_conflict(self):
        with running() as origin:
            headers, source = get(origin, "/conflict/")
            self.assertEqual(headers["Link"], f'<{origin}/shoes/>; rel="canonical"')
            self.assertEqual(Page(source).canonicals, [origin + "/conflict/"])

    def test_language_validators(self):
        with running() as origin:
            previous = None
            for lang, title in (("en", "Shoes"), ("fr", "Chaussures"), ("en", "Shoes")):
                request = {"Accept-Language": lang}
                if previous:
                    request["If-None-Match"] = previous
                headers, body = get(origin, "/locale/", headers=request)
                self.assertEqual(headers["Content-Language"], lang)
                self.assertIn(f'<html lang="{lang}">', body)
                self.assertIn(f"<h1>{title}</h1>", body)
                self.assertEqual(headers.get_all("Cache-Control"), ["public, no-cache"])
                self.assertEqual(headers["Vary"], "Accept-Language")
                previous = headers["ETag"]
                self.assertTrue(previous)
                request["If-None-Match"] = previous
                cached, body = get(origin, "/locale/", 304, request)
                self.assertEqual(body, "")
                for field in ("ETag", "Vary", "Cache-Control"):
                    self.assertEqual(cached[field], headers[field])

    def test_client_entry_and_resources(self):
        with running() as origin:
            links = Page(get(origin, "/client/")[1]).links
            self.assertEqual(links, ["/client/trail/", "/products/3/"])
            get(origin, links[0], 404)
            self.assertIn("<h1>Trail</h1>", get(origin, links[1])[1])
            for path, asset in (("/slow/", "/assets/render.js"), ("/broken/", "/assets/missing.js")):
                source = get(origin, path)[1]
                self.assertEqual(Page(source).links, [])
                self.assertIn("<h1>Loading</h1>", source)
                self.assertIn(f'<script src="{asset}">', source)
            self.assertEqual(get(origin, "/assets/render.js")[0].get_content_type(), "text/javascript")
            get(origin, "/assets/missing.js", 404)


if __name__ == "__main__":
    main()
