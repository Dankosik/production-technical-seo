"""Replay the four exercises in a browser and emit JSON evidence to stdout."""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
from server import running

PATHS = {
    "catalog": ["/shoes/", "/shoes/?utm_source=mail", "/shoes/black/",
                "/shoes/?page=2", "/products/3/"],
    "headers": ["/departments/art/", "/departments/music/",
                "/departments/books/", "/departments/draft/"],
    "time": ["/departments/art/", "/departments/books/"],
}


def observe(browser, origin, path):
    page = browser.new_page()
    try:
        response = page.goto(origin + path)
        assert response.url == origin + path
        return {
            "path": path, "status": response.status,
            "x_robots_tag": response.header_values("x-robots-tag"),
            "source": response.text(),
            "dom": page.evaluate("""() => ({
                robots: Array.from(document.querySelectorAll('meta[name=robots]'), m => m.content),
                canonical: document.querySelector('link[rel=canonical]')?.href,
                main: document.querySelector('main')?.innerText,
                links: Array.from(document.links, a => a.href)
            })"""),
        }
    finally:
        page.close()


def capture(browser, case):
    group = "catalog" if case == "display" else case
    with running(display_only=case == "display", patched=case == "time") as origin:
        data = {"origin": origin, "browser": browser.version,
                "robots.txt": observe(browser, origin, "/robots.txt")["source"],
                "pages": [observe(browser, origin, p) for p in PATHS[group]]}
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
