---
name: seo-fix
description: Implement an explicitly requested local technical SEO fix in routing, templates, response headers, links or generated files. Verify affected and working pages.
---

# Which producer can fix this once?

Start with the [scope and evidence](../seo-audit/references/decision.md). Reproduce the mismatch on a concrete URL. Derive the expected response independently of the current code. Use the relevant [audit comparison](../seo-audit/SKILL.md) if the first divergence is unclear.

Follow that output back through configuration and callers. Check which neighboring routes share the rule and where the opposite behavior is intentional. Change the narrowest owner that can express the distinction. Regenerate derived artifacts through the project's process. Leave unrelated routes and working UI behavior intact.

Run the project checks and repeat the failing observation on actual local responses. Compare affected templates with a working peer and any intentional exclusion. For client changes exercise fresh entry and navigation. Choose a regression check that would fail on the original behavior.

Report the change, before and after evidence, retained behavior and any layer you could not exercise. If the fault belongs to an unavailable upstream, give the evidence and required upstream change. Avoid compensating in unrelated code. For rollout questions use [release review](../seo-release/SKILL.md).
