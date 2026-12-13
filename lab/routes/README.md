# Check captured migration routes offline

Run from the repository root with Python 3.9 or newer. The checker reads two local files and makes no requests.

```sh
python3 lab/check_routes.py lab/routes/map.csv lab/routes/pass.csv
```

All five sample contracts pass. To see the diagnostics, run this example separately.

```sh
python3 lab/check_routes.py lab/routes/map.csv lab/routes/mixed.csv
```

The second command exits 2. Sand lands on Ink, the Books chain lacks a captured hop and About declares a different canonical. The output preserves each finding.

| Exit | Meaning | CI action |
|---|---|---|
| 0 | All mapped routes matched | Keep the capture alongside the release evidence. |
| 1 | At least one observed contract failure | Review each `FAIL` against the approved map. |
| 2 | Evidence is incomplete or input is invalid | Resolve `INCOMPLETE` and rerun. Keep any reported `FAIL` findings open. |

## Prepare independent inputs

Use the sample CSV headers in order. Keep one row per absolute URL. Use only sanitized, public URLs and labels, since diagnostics include these values.

1. Build [map.csv](map.csv) from approved routes and stable catalog or content IDs before collecting results. For a permanent move, set `old_url` and `expected_final_url` to different URLs, `expected_status` to 200 and `expected_entity` to the intended ID. Multiple aliases may share a destination when they represent the same entity.
2. Keep unchanged 200 controls with the same old and final URL. For an explicit removal, repeat the old URL, choose the exact 404 or 410 and leave the entity empty. Both kinds of control require a direct response.
3. Supply a [capture](pass.csv) from one release and request profile. Include every hop with its own status and observed `location`. For each 200 destination, record its single resolved absolute `canonical` and independently observed `entity`. A blank field means confirmed absence. Omit the row if the evidence required to judge it is unavailable. Keep conflicting canonical signals for separate review.

The checker resolves relative redirects at each hop. It accepts multi-hop 301 and 308 moves, flags temporary redirects and loops, and requires a self-canonical 200 destination with the expected ID. It compares URLs exactly after redirect resolution. Supply consistent URL spelling, including slashes and query strings. Missing rows leave affected routes incomplete. A malformed CSV or duplicate key prevents evaluation of the input pair.

This example checks only the mapped sample. It cannot verify capture provenance, discover unmapped traffic, evaluate rendered content or establish indexing. Keep separate captures for different hosts, languages, caches or deployments whenever those change the response.
