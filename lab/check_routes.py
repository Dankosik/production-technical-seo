"""Compare approved route contracts with one offline HTTP capture."""
import argparse
import csv
from urllib.parse import urljoin, urlsplit


MAP = ["old_url", "expected_final_url", "expected_status", "expected_entity"]
CAPTURE = ["url", "status", "location", "canonical", "entity"]


def absolute(url):
    try:
        parts = urlsplit(url)
        return (parts.scheme in ("http", "https") and bool(parts.hostname)
                and parts.port != 0 and parts.username is None and "#" not in url
                and not any(char.isspace() for char in url))
    except ValueError:
        return False


def load(path, columns):
    rows = {}
    with open(path, newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source, strict=True)
        if reader.fieldnames != columns:
            raise ValueError(f"{path} requires columns {','.join(columns)}")
        for row in reader:
            where = f"{path} line {reader.line_num}"
            if None in row or None in row.values():
                raise ValueError(f"{where} has the wrong number of fields")
            url = row[columns[0]]
            if not absolute(url) or url in rows:
                raise ValueError(f"{where} needs a unique absolute HTTP(S) URL")
            if columns == MAP:
                target, status = row["expected_final_url"], row["expected_status"]
                if status == "200":
                    valid = absolute(target) and row["expected_entity"].strip()
                else:
                    valid = status in ("404", "410") and target == url and not row["expected_entity"]
                if not valid:
                    raise ValueError(f"{where} has an invalid route contract")
            else:
                status = row["status"]
                if len(status) != 3 or not status.isascii() or not status.isdigit() or status[0] not in "2345":
                    raise ValueError(f"{where} needs an HTTP status")
            rows[url] = row
    if not rows:
        raise ValueError(f"{path} has no data rows")
    return rows


def check(route, capture):
    current = route["old_url"]
    target = route["expected_final_url"]
    seen = set()
    while current not in seen:
        seen.add(current)
        if current not in capture:
            yield 2, f"missing response for {current}"
            return
        response = capture[current]
        status = response["status"]
        if status in ("301", "302", "303", "307", "308"):
            if current == target:
                yield 1, f"expected terminal URL {current} redirects with {status}"
            elif status not in ("301", "308"):
                yield 1, f"temporary redirect {status} at {current}"
            location = response["location"]
            try:
                following = urljoin(current, location)
            except ValueError:
                following = ""
            if not location or not absolute(following):
                yield 1, f"missing or invalid Location at {current}"
                return
            current = following
            continue
        if current != target or status != route["expected_status"]:
            yield 1, f"got {status} {current}, expected {route['expected_status']} {target}"
        if status == route["expected_status"] == "200":
            if response["canonical"] != current:
                yield 1, f"canonical {response['canonical']!r} does not match {current}"
            if response["entity"] != route["expected_entity"]:
                yield 1, f"entity {response['entity']!r}, expected {route['expected_entity']!r}"
        return
    yield 1, f"redirect loop at {current}"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map")
    parser.add_argument("capture")
    args = parser.parse_args(argv)
    try:
        routes = load(args.map, MAP)
        capture = load(args.capture, CAPTURE)
    except (OSError, ValueError, csv.Error) as error:
        print("INCOMPLETE", error)
        return 2
    result = 0
    for old, route in routes.items():
        issues = list(check(route, capture))
        if not issues:
            print("PASS", old)
        for code, detail in issues:
            print("FAIL" if code == 1 else "INCOMPLETE", old, detail)
            result = max(result, code)
    return result


if __name__ == "__main__":
    raise SystemExit(main())
