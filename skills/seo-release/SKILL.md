---
name: seo-release
description: Review a domain move, URL migration, removal, CDN or framework upgrade. Define SEO regression checks in CI, rollout decisions and post-release monitoring.
---

# What would make this release unsafe?

Start with the [scope and evidence](../seo-audit/references/decision.md). Fix the candidate version, intended public configuration, previous behavior and the exposure being considered. For a proposal, distinguish predicted failures from executed checks.

- Changed destinations or unavailable products? Check the [old-to-new mapping](references/move.md).
- Changed routing, templates or cache? Compare [rendering](../seo-audit/references/render.md), [cache behavior](../seo-audit/references/cache.md) or [access](../seo-audit/references/access.md).
- Broad rollout? Cover [affected groups and controls](../seo-audit/references/sample.md).
- Comparing builds or controlling rollout? Check [release evidence and stop conditions](references/monitor.md).
- Verifying search recovery or planning alerts? Check [post-release evidence](references/after-release.md).

Compare equivalent requests. Keep staging protected. Inspect what supplies public robots rules, headers, host and links. Keep candidate captures, pilot responses and full deployment observations distinct even when they share a build.

Give a scoped proceed, hold or unresolved verdict. Identify immediate stop signals, the owner and a tested or proposed way back. After exposure, distinguish delivered changes from [recrawl, selection and traffic](../seo-diagnosis/SKILL.md). Say when to check each again and which result calls for action. A stale report alone is a poor reason to roll back.
