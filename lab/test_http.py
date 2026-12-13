"""GET real loopback documents. Keep expected outcomes independent of the router."""
from html.parser import HTMLParser
from http.client import HTTPConnection
from unittest import TestCase, main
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


def get(origin, path, expected=200):
    connection = HTTPConnection(origin.removeprefix("http://"), timeout=5)
    try:
        connection.request("GET", path)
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
            dest = get(origin, "/old/books/", 301)[0]["Location"]
            self.assertEqual(dest, "/departments/books/")
            self.assertEqual(Page(get(origin, dest)[1]).canonicals, [origin + dest])
            get(origin, "/missing/", 404)


if __name__ == "__main__":
    main()
