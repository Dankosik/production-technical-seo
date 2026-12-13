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


def document(origin, path, title, body, script="", lang="en"):
    canonical = escape(origin + path, quote=True)
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8">
<title>{title}</title><link rel="canonical" href="{canonical}"></head>
<body><main><h1>{title}</h1>{body}</main>{script}</body></html>"""


def localized(origin, path, request):
    # This fixture supports a single language choice, en or fr.
    lang = "fr" if request.get("Accept-Language", "").lower() == "fr" else "en"
    title = "Chaussures" if lang == "fr" else "Shoes"
    tag = f'"{lang}-v1"'
    headers = {"Cache-Control": "public, no-cache", "Vary": "Accept-Language",
               "Content-Language": lang, "ETag": tag}
    validators = request.get("If-None-Match", "").split(",")
    if any(value.strip().removeprefix("W/") in ("*", tag) for value in validators):
        return 304, headers, ""
    return 200, headers, document(origin, path, title, "", lang=lang)


def render(origin, target, display_only, patched, request=None):
    url = urlsplit(target)
    path = url.path
    query = [(key, value) for key, value in parse_qsl(url.query, keep_blank_values=True)
             if key != "utm_source"]
    if path == "/robots.txt":
        return 200, {}, "User-agent: *\nDisallow: /compare/\n"
    if path == "/sitemap.xml":
        return 200, {}, f"""<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<sitemap><loc>{origin}/catalog.xml</loc></sitemap></sitemapindex>"""
    if path == "/catalog.xml":
        items = "".join(f"<url><loc>{origin}{item}</loc></url>"
                        for item in ("/old/books/", "/products/1/", "/products/2/"))
        return 200, {}, f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{items}</urlset>'
    if path == "/legacy/books/":
        return 301, {"Location": "/old/books/"}, ""
    if path == "/old/books/":
        return 301, {"Location": "/departments/books/"}, ""
    if path == "/locale/":
        return localized(origin, path, request or {})
    if path == "/conflict/":
        headers = {"Link": f'<{origin}/shoes/>; rel="canonical"'}
        return 200, headers, document(origin, path, "Sale", "")
    if path == "/client/":
        body = '<a href="/client/trail/">Trail</a><a href="/products/3/">Trail direct</a>'
        script = """<script>
document.querySelector('a[href="/client/trail/"]').addEventListener("click", event => {
    event.preventDefault()
    history.pushState(null, "", event.currentTarget.href)
    document.title = "Trail"
    document.querySelector('link[rel="canonical"]').href = location.href
    const main = document.querySelector("main")
    main.innerHTML = "<h1>Trail</h1><p>Available</p>"
    main.dataset.ready = "true"
})
</script>"""
        return 200, {}, document(origin, path, "Catalog", body, script)
    if path in ("/slow/", "/broken/"):
        asset = "render" if path == "/slow/" else "missing"
        script = f'<script src="/assets/{asset}.js"></script>'
        return 200, {}, document(origin, path, "Loading", "", script)
    if path == "/assets/render.js":
        return 200, {}, """setTimeout(() => {
    document.title = "New arrivals"
    const main = document.querySelector("main")
    main.innerHTML = '<h1>New arrivals</h1><a href="/products/3/">Trail</a>'
    main.dataset.ready = "true"
}, 300)"""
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
            status, headers, body = render(origin, self.path, display_only, patched, self.headers)
            data = body.encode()
            self.send_response(status)
            if status != 304:
                mime = {"/robots.txt": "text/plain", "/sitemap.xml": "application/xml",
                        "/catalog.xml": "application/xml", "/assets/render.js": "text/javascript"}
                content_type = mime.get(urlsplit(self.path).path, "text/html")
                self.send_header("Content-Type", content_type + "; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
            headers.setdefault("Cache-Control", "no-store")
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
