"""Exercise the offline migration checker with independent CSV fixtures."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main

import check_routes


EXAMPLES = Path(__file__).with_name("routes")


class Routes(TestCase):
    def run_check(self, routes, capture):
        output = StringIO()
        with redirect_stdout(output):
            code = check_routes.main([str(routes), str(capture)])
        return code, output.getvalue()

    def fixture(self, rows, route="https://a.example/x,https://a.example/z,200,item"):
        with TemporaryDirectory() as root:
            routes = Path(root) / "map.csv"
            capture = Path(root) / "capture.csv"
            routes.write_text("old_url,expected_final_url,expected_status,expected_entity\n"
                              + route + "\n", encoding="utf-8")
            capture.write_text("url,status,location,canonical,entity\n" + rows, encoding="utf-8")
            return self.run_check(routes, capture)

    def test_examples(self):
        code, output = self.run_check(EXAMPLES / "map.csv", EXAMPLES / "pass.csv")
        self.assertEqual(code, 0, output)
        self.assertEqual(output.count("PASS "), 5)
        code, output = self.run_check(EXAMPLES / "map.csv", EXAMPLES / "mixed.csv")
        self.assertEqual(code, 2)
        self.assertIn("PASS https://shop.example/old/ink/", output)
        self.assertIn("FAIL https://shop.example/old/sand/ entity 'sku-1', expected 'sku-2'", output)
        self.assertIn("INCOMPLETE https://shop.example/old/books/", output)
        self.assertIn("FAIL https://shop.example/about/ canonical", output)

    def test_loop_and_broken_redirect(self):
        for rows, reason in [
            ("https://a.example/x,301,y,,\nhttps://a.example/y,308,x,,", "redirect loop"),
            ("https://a.example/x,301,,,", "Location"),
        ]:
            with self.subTest(rows=rows):
                code, output = self.fixture(rows)
                self.assertEqual(code, 1)
                self.assertIn(reason, output)

    def test_temporary_redirect_and_missing_hop_on_same_route(self):
        code, output = self.fixture("https://a.example/x,302,z,,")
        self.assertEqual(code, 2)
        self.assertIn("FAIL https://a.example/x temporary redirect", output)
        self.assertIn("INCOMPLETE https://a.example/x missing response for https://a.example/z", output)

    def test_right_url_wrong_entity(self):
        code, output = self.fixture("https://a.example/x,301,z,,\n"
                                    "https://a.example/z,200,,https://a.example/z,unrelated")
        self.assertEqual(code, 1)
        self.assertIn("entity 'unrelated', expected 'item'", output)

    def test_approved_aliases_can_share_an_entity(self):
        routes = ("https://a.example/x,https://a.example/z,200,item\n"
                  "https://a.example/y,https://a.example/z,200,item")
        code, output = self.fixture("https://a.example/x,301,z,,\n"
                                    "https://a.example/y,308,z,,\n"
                                    "https://a.example/z,200,,https://a.example/z,item", routes)
        self.assertEqual(code, 0, output)

    def test_removal_requires_exact_status(self):
        route = "https://a.example/x,https://a.example/x,404,"
        self.assertEqual(self.fixture("https://a.example/x,404,,,", route)[0], 0)
        self.assertEqual(self.fixture("https://a.example/x,410,,,", route)[0], 1)

    def test_malformed_evidence(self):
        row = "https://a.example/x,301,z,,"
        for rows in ("", row + "\n" + row, "/x,200,,,", "https://a.example/x,200",
                     "https://a.example:bad/x,200,,,",
                     "https://a.example/x,unknown,,,"):
            with self.subTest(rows=rows):
                code, output = self.fixture(rows)
                self.assertEqual(code, 2)
                self.assertTrue(output.startswith("INCOMPLETE "))


if __name__ == "__main__":
    main()
