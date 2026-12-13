"""Synthetic storefront. Bind only to a numeric loopback address."""
import argparse
from contextlib import contextmanager
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from urllib.parse import parse_qsl, urlsplit


CATEGORIES = {
    "/departments/art/": ("Art", "seasonal"),
    "/departments/music/": ("Music", "seasonal"),
    "/departments/books/": ("Books", "standard"),
    "/departments/draft/": ("Draft", "preview"),
}


def response_headers(layout, patched):
    if layout == "preview" or (layout == "seasonal" and not patched):
        return {"X-Robots-Tag": "noindex"}
    return {}


def document(origin, path, title, body, script=""):
    canonical = escape(origin + path, quote=True)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>{title}</title><link rel="canonical" href="{canonical}"></head>
<body><main><h1>{title}</h1>{body}</main>{script}</body></html>"""


def render(origin, target, display_only, patched):
    url = urlsplit(target)
    path = url.path
    query = [(key, value) for key, value in parse_qsl(url.query, keep_blank_values=True)
             if key != "utm_source"]
    if path == "/robots.txt":
        return 200, {}, "User-agent: *\nDisallow: /compare/\n"
    if path == "/old/books/":
        return 301, {"Location": "/departments/books/"}, ""
    if path == "/":
        body = '<a href="/shoes/">Shoes</a>' + "".join(
            f'<a href="{key}">{name}</a>' for key, (name, layout) in CATEGORIES.items()
            if layout != "preview"
        )
        return 200, {}, document(origin, path, "Store", body)
    if path in CATEGORIES:
        title, layout = CATEGORIES[path]
        hydration = "" if layout == "preview" else """<script>
window.addEventListener("DOMContentLoaded", () => {
    const rule = document.createElement("meta")
    rule.name = "robots"
    rule.content = "index,follow"
    document.head.append(rule)
    document.querySelector("main").dataset.ready = "true"
})
</script>"""
        return 200, response_headers(layout, patched), document(
            origin, path, title, "<p>Browse the collection.</p>", hydration
        )
    if path == "/compare/":
        return 200, {"X-Robots-Tag": "noindex"}, document(origin, path, "Compare", "")
    if path == "/shoes/" and query == [("page", "2")]:
        body = '<a href="/products/3/">Trail</a><a href="/shoes/">First page</a>'
        return 200, {}, document(origin, path + "?page=2", "Shoes", body)
    if path in ("/shoes/", "/shoes/black/") and not query:
        black = path == "/shoes/black/"
        distinct = black and not display_only
        body = '<a href="/products/1/">Ink</a>'
        if not distinct:
            body += ('<a href="/products/2/">Sand</a>'
                     '<a href="/shoes/?page=2">Next page</a>')
        if not black:
            body += '<a href="/shoes/black/">Black</a>'
        elif display_only:
            body = f'<div style="background:#eee;border:2px solid black">{body}</div>'
        return 200, {}, document(origin, path, "Black shoes" if distinct else "Shoes", body)
    for number, name in enumerate(("Ink", "Sand", "Trail"), start=1):
        if path == f"/products/{number}/":
            return 200, {}, document(origin, path, name, "<p>Available</p>")
    return 404, {}, "<!doctype html><title>Not found</title><main>Not found</main>"


def server(port=0, display_only=False, patched=False):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            origin = f"http://127.0.0.1:{self.server.server_port}"
            status, headers, body = render(origin, self.path, display_only, patched)
            data = body.encode()
            self.send_response(status)
            mime = "text/plain" if self.path == "/robots.txt" else "text/html"
            self.send_header("Content-Type", mime + "; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            for key, value in headers.items():
                self.send_header(key, value)
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *_):
            pass

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


@contextmanager
def running(**options):
    with server(**options) as httpd:
        worker = Thread(target=httpd.serve_forever, kwargs={"poll_interval": 0.05})
        worker.start()
        try:
            yield f"http://127.0.0.1:{httpd.server_port}"
        finally:
            httpd.shutdown()
            worker.join()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--display-only", action="store_true")
    parser.add_argument("--patched", action="store_true")
    with server(**vars(parser.parse_args())) as httpd:
        print(f"Open http://127.0.0.1:{httpd.server_port}/", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass
