---
name: seo-fix
description: Implement an explicitly requested local technical SEO fix in routing, templates, response headers, links or generated files. Verify affected and working pages.
---

# Which producer can fix this once?

Start with [scope and evidence](../seo-audit/references/decision.md). Reproduce the mismatch on a concrete URL. Derive the expected response independently of current code. Use the relevant [audit comparison](../seo-audit/SKILL.md) if the first divergence is unclear.

Trace the failing response to its producer and callers. A maintainer starting at a product URL may miss that previews use the same template. Which routes must change together? Keep intentional exclusions visible where the policy is selected. Change the narrowest owner that can express the distinction. Regenerate derived artifacts through the project's process.

- Framework or edge? Separate [rendering](../seo-audit/references/render.md) from [cached delivery](../seo-audit/references/cache.md). Verify installed versions and use supported extension points.
- Multiple outputs? Trace a record through affected links, [maps](../seo-design/references/sitemaps.md) and [entity data](../seo-audit/references/structured.md).

Run project checks. Repeat the failing observation on actual local responses, a working peer and any intentional exclusion. For client changes exercise fresh entry and navigation. Choose a test that would catch the original failure.

Report the change, before and after evidence and retained behavior. If an upstream is unavailable, identify the necessary check there. Avoid compensating in unrelated code. For rollout use [release review](../seo-release/SKILL.md).
