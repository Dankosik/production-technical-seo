---
name: seo-audit
description: Audit technical SEO on a URL, template or site. Check robots rules, JavaScript and mobile rendering, HTTP caches, structured data, Core Web Vitals, media, PDF, News or Discover.
---

# What arrives on a direct visit?

Start with [scope and evidence](references/decision.md). Predict what this visitor and crawler should receive. A single observed header can settle a header question.

- Which templates share the risk? Choose [samples and controls](references/sample.md).
- Can the crawler reach and read the page? Trace [links and pagination](../seo-design/references/navigation.md), [URL identity](../seo-design/references/identity.md) or [access rules](references/access.md).
- What changed between requests? Check [JavaScript and mobile rendering](references/render.md) or [cache variants and 304s](references/cache.md).
- Which generator is responsible? Compare [products](../seo-design/references/products.md), [markets](../seo-design/references/markets.md) or [sitemaps](../seo-design/references/sitemaps.md).
- Wrong result? Inspect [titles and snippets](references/appearance.md), [structured data](references/structured.md), [media and PDFs](references/media.md) or [News and Discover](references/publishing.md).
- A speed warning? Separate [field and lab evidence](references/vitals.md).
- Did search actually change? Use [diagnosis](../seo-diagnosis/SKILL.md).

Lead with the finding or a bounded clean verdict. Give a reproducible URL, expected and actual behavior, evidence, consequence and likely owner. Tie the smallest useful change or distinguishing check to that evidence. Say what works and must survive.
