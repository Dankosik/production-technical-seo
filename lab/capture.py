"""Replay the loopback exercises in Chromium and emit JSON evidence to stdout."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from playwright.sync_api import TimeoutError as PlaywrightTimeout
from playwright.sync_api import sync_playwright
from server import running

PATHS = {
    "catalog": ["/shoes/", "/shoes/?utm_source=mail", "/shoes/black/",
                "/shoes/?page=2", "/products/3/"],
    "headers": ["/departments/art/", "/departments/music/",
                "/departments/books/", "/departments/draft/"],
    "time": ["/departments/art/", "/departments/books/"],
    "migration": ["/legacy/books/", "/old/books/", "/departments/books/",
                  "/conflict/", "/missing/"],
    "render": ["/client/", "/client/trail/", "/products/3/", "/slow/", "/broken/", "/locale/"],
}

SIGNALS = """source => {
    const doc = source === null ? document : new DOMParser().parseFromString(source, 'text/html')
    const meta = Array.from(doc.querySelectorAll('meta[name]'), m => ({name: m.name, content: m.content}))
    const canonicals = Array.from(doc.querySelectorAll('link[rel~="canonical" i]'), l => l.href)
    return {
        title: doc.title, lang: doc.documentElement.lang, meta,
        robots: meta.filter(m => m.name.toLowerCase() === 'robots').map(m => m.content),
        canonical: canonicals[0], canonicals,
        alternates: Array.from(doc.querySelectorAll('link[rel~="alternate" i][hreflang]'),
                               l => ({hreflang: l.hreflang, href: l.href})),
        main: doc.querySelector('main')?.innerText,
        links: Array.from(doc.links, a => a.href)
    }
}"""


def _local_get(context, origin, url):
    # Browser routes can miss subsequent redirect hops. Fetch each hop explicitly
    # and let Chromium render only the terminal response, at its final URL.
    redirects = []
    for _ in range(10):
        if not url.startswith(origin + "/"):
            raise ValueError("Request outside the fixture origin")
        response = context.request.get(url, max_redirects=0, timeout=5000)
        headers = {}
        for field in response.headers_array:
            headers.setdefault(field["name"].lower(), []).append(field["value"])
        evidence = {
            "status": response.status, "location": response.headers.get("location"),
            "x_robots_tag": headers.get("x-robots-tag", []), "link": headers.get("link", []),
            "content_language": response.headers.get("content-language"),
            "vary": response.headers.get("vary"), "etag": response.headers.get("etag"),
            "cache_control": response.headers.get("cache-control"),
        }
        if response.status not in (301, 302, 303, 307, 308) or not evidence["location"]:
            return response, redirects, evidence
        redirects.append({"url": response.url, **evidence})
        url = urljoin(response.url, evidence["location"])
    raise ValueError("Too many fixture redirects")


def wait_ready(page):
    evidence = {"selector": 'main[data-ready="true"]', "timeout_ms": 1500}
    try:
        page.locator(evidence["selector"]).wait_for(state="attached", timeout=evidence["timeout_ms"])
        evidence["outcome"] = "matched"
    except PlaywrightTimeout:
        evidence["outcome"] = "timeout"
    return evidence


def observe(browser, origin, path, *, mobile=False, language="en", click=None):
    if not re.fullmatch(r"http://127\.0\.0\.1:[0-9]+", origin) or not path.startswith("/"):
        raise ValueError("Expected the loopback fixture origin and an absolute path")
    viewport = {"width": 390, "height": 844} if mobile else {"width": 1280, "height": 720}
    with browser.new_context(viewport=viewport, is_mobile=mobile, has_touch=mobile,
                             service_workers="block", locale=language,
                             extra_http_headers={"Accept-Language": language}) as context:
        response, redirects, final = _local_get(context, origin, origin + path)
        resources, blocked = [], []

        def route_resource(route):
            request = route.request
            if request.method != "GET":
                blocked.append(request.url)
                return route.abort()
            try:
                asset, hops, _ = _local_get(context, origin, request.url)
            except ValueError:
                blocked.append(request.url)
                return route.abort()
            resources.append({"type": request.resource_type, "url": asset.url,
                              "status": asset.status, "redirects": hops})
            route.fulfill(response=asset)

        context.route("**/*", route_resource)
        context.route(lambda url: url == response.url.split("#")[0],
                      lambda route: route.fulfill(response=response), times=1)
        context.route_web_socket("**/*", lambda ws: ws.close())
        page = context.new_page()
        page.goto(response.url)
        ready = wait_ready(page) if urlsplit(response.url).path in ("/slow/", "/broken/") else None
        source = response.text()
        data = {
            "path": path, "requested_url": origin + path, "redirects": redirects,
            "final_url": response.url, **final,
            "viewport": viewport, "mobile": mobile, "accept_language": language,
            "layout_width": page.evaluate("window.innerWidth"),
            "source": source, "source_dom": page.evaluate(SIGNALS, source),
            "dom": page.evaluate(SIGNALS, None), "ready": ready,
            "resources": resources, "blocked": blocked,
        }
        if click:
            page.locator(click).click(timeout=3000)
            data["after_click"] = {"selector": click, "ready": wait_ready(page),
                                   "url": page.url, "dom": page.evaluate(SIGNALS, None)}
        return data


def capture(browser, case):
    group = "catalog" if case == "display" else case
    with running(display_only=case == "display", patched=case == "time") as origin:
        data = {"origin": origin, "browser": browser.version,
                "robots.txt": observe(browser, origin, "/robots.txt")["source"],
                "pages": []}
        for path in PATHS[group]:
            click = 'a[href="/client/trail/"]' if path == "/client/" else None
            data["pages"].append(observe(browser, origin, path, click=click))
        if case == "render":
            data["pages"].append(observe(browser, origin, "/slow/", mobile=True))
            data["pages"].append(observe(browser, origin, "/locale/", language="fr"))
    if case == "time":
        data["synthetic_csv"] = {p.name: p.read_text(encoding="utf-8")
                                 for p in sorted(Path(__file__).with_name("records").glob("*.csv"))}
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=[*PATHS, "display", "all"])
    case = parser.parse_args().case
    with sync_playwright() as playwright:
        with playwright.chromium.launch() as browser:
            cases = [*PATHS, "display"] if case == "all" else [case]
            print(json.dumps({key: capture(browser, key) for key in cases}, indent=2))
