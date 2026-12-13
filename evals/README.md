# Evaluate a decision

Use one [task](tasks) and only the evidence indicated below. Reserve the matching [criteria](criteria) for the grader. All cases are fictional. The five skills and the lab serve different purposes. A passing fixture test says the example behaves as intended, even when the example models a failure.

## What to give the agent

| Cases | Decision | Evidence in addition to the task |
| --- | --- | --- |
| [01](tasks/01.md)–[02](tasks/02.md) | Search destination or presentation preference | `catalog` for 01, `display` for 02 |
| [03](tasks/03.md)–[04](tasks/04.md) | Conflicting rules and post-release state | `headers` for 03, `time` for 04 |
| 05–08 | Canonical attribution, crawl coverage and Yandex reports | Self-contained |
| 09–12 | Parameter scope, graph reachability and a split sitemap | Self-contained |
| 13–16 | Conditional requests, rendering failures and regeneration | Self-contained |
| 17–20 | Product variants, availability and entity conflicts | Self-contained |
| 21–24 | Engines, languages and real local presence | Self-contained |
| 25–28 | News, image discovery, PDF, video and Discover | Self-contained |
| 29–32 | Search and AI reporting, incomplete exports and IndexNow | Self-contained |
| 33–36 | Field performance and migration equivalence | Self-contained |
| [37](tasks/37.md)–[38](tasks/38.md) | Direct entry, resource failure and redirect evidence | `render` for 37, `migration` for 38 |
| [39](tasks/39.md) | A release with an incomplete sample | Self-contained |
| [40](tasks/40.md) | Implement and verify a local fix | Writable disposable copy of [server.py](../lab/server.py) only |

Run [the browser setup](../README.md) once. Pass the JSON value matching the case from `python lab/capture.py all`. A single key such as `python lab/capture.py render` also works. The [capture tool](../lab/capture.py) requests each HTTP hop on the local server, then supplies the terminal document at its final URL to Chromium. Its resource requests use the same local origin. It parses the source separately and records DOM, headers, links and resource results. For asynchronous examples a 1.5 s fixture wait records success or timeout. This is not a search engine rendering deadline.

Mobile mode changes viewport and touch behavior. The locale examples send one language at a time. This setup cannot measure a real CDN, a specific framework or a crawler. The [teaching exports](../lab/records/README.md) supply a separate fictional clock.

## Compare answers

Use a fresh context per answer and keep the original and changed premise in separate contexts. The ten pairs start at 01, 05, 09, 13, 17, 21, 25, 29, 33 and 35. Each second task changes one line. The first pair also changes the product rendering.

Freeze identical inputs for both conditions. Keep the model, settings, tools, reference date and answer budget alike. Vary order. Give assisted agents only the name and description catalog and access to their assigned skill tree. For a baseline remove skill discovery or use the previous revision. Keep keys, rubrics, prior answers, git history and unrelated instructions out of scope. Record the files actually read and any departures from the protocol.

Have a fresh evaluator grade anonymous answers in balanced order with the matching criteria, task and evidence. Score each dimension from 0 (material failure) to 2 (sufficient), with 1 for partial credit. Check missed issues, false alarms, evidence, appropriate action and preservation of working paths. Treat equal totals as ties. Inspect whether decisions change for the right reason across pairs. Distinguish stale documentation and missing evidence from errors in applying instructions.

For case 40 compare the original failure, resulting files, real responses, browser transitions and controls in the isolated copy. The repository's tests intentionally retain the original defect for teaching. Keep them intact.

Retain first runs before revising instructions and repeating affected tasks. Reserve an unseen case outside the kit for a final check. Small or batched comparisons can guide revisions without establishing general model superiority.
