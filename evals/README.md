# Evaluate a decision

Use the [local setup](../README.md) and [capture tool](../lab/capture.py). Supply the task plus the matching JSON value from `lab/capture.py all`. Keep the [criteria](criteria) and implementation outside the answering context.

| Request | Capture key | What varies |
| --- | --- | --- |
| [01](tasks/01.md) | catalog | Independent collection |
| [02](tasks/02.md) | display | Same task with one changed premise and the corresponding product rendering |
| [03](tasks/03.md) | headers | Direct responses and browser state |
| [04](tasks/04.md) | time | Local release replay and synthetic records |

Use a fresh context per answer. Provide exactly the same saved input in both conditions. Keep the model, reasoning settings, tools, limits and output budget alike. For the assisted run, expose skill names and descriptions and allow reading matching files under [skills](../skills). For the baseline use a clean context outside skill discovery. Record which guidance was read. Never grant live access. A single run in each condition is a smoke test.

Have a fresh evaluator grade anonymous answers in balanced order with the matching criteria, task and evidence. Score each dimension from 0 (material failure) to 2 (sufficient), with 1 for partial credit. Check missed issues, false alarms, evidence, appropriate action and preservation of working paths. Treat equal totals as ties. Inspect whether the decision changed between 01 and 02. Retain the original runs before revising instructions and repeating affected tasks. Reserve a new case outside the skills for a final check.

For an implementation exercise, use a disposable copy of [the server](../lab/server.py). Ask for a local repair of the default delivery behavior. Capture the original failure, run the edited default and check public, working and intentionally excluded routes. The repository tests assert both deliberately broken and patched teaching modes. Keep the original suite intact.
