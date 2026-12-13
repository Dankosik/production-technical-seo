---
name: seo-audit
description: Audit technical SEO on one URL, a template or a site. Check crawl paths, robots rules, rendered content, metadata, structured data or performance evidence.
---

# What arrives on a direct visit?

Read the [scope and evidence](references/decision.md). Predict the result for this visitor and crawler. Start with the narrowest comparison that could expose a difference. A single observed header can settle a header question.

- Site or template family? Select a [sample and controls](references/sample.md) before generalizing.
- Missing path from navigation? Trace [links and pagination](../seo-design/references/navigation.md). Competing destinations? Check [URL identity](../seo-design/references/identity.md).
- Is the crawler able to read the instruction? Check [access and indexing rules](references/access.md).
- Do the browser and response disagree? Compare [delivery and rendering](references/render.md).
- Is a validator or speed score driving a change? Check [appearance and performance](references/appearance.md).
- Did search actually change? Use [diagnosis](../seo-diagnosis/SKILL.md).

Lead with the finding or a bounded clean verdict. Give the engineer a reproducible URL, expected and actual behavior, decisive evidence, consequence and likely owner. Tie the smallest useful change or distinguishing check to that evidence. Say what works and must survive. Stop once the requested claim is settled.
