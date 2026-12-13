# Match a page to a market

Use this when a visitor lands in the wrong language, country or branch, or a release adds a market. Identify the target engines and the decision first. Two translations of one store page belong together. Two stores in one city have different identities.

## Can visitors reach the same offer?

Map one content ID to its published URLs, visible languages and markets. Include a missing translation as a control. Compare direct entry without cookies or `Accept-Language` against a conflicting preference and an explicit switch. Record redirect hops, final status, offer, currency and cache effects. [Googlebot](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages) omits that header. [Yandex](https://yandex.ru/support/webmaster/ru/robot-workings/managing-redirects) may group redirecting subdomains. Prefer stable, indexable URLs returning 200 and ordinary switch links. Preserve legitimate access restrictions.

## Which versions belong together?

Generate absolute `rel="alternate"` links from published equivalents, including self and reciprocal links. Omit missing translations. A section homepage cannot stand in for a translated product.

- [Google](https://developers.google.com/search/docs/specialty/international/localized-versions) accepts HTML head, HTTP Link (including PDFs) or XML sitemap. One consistent method suffices. Report broken pairs individually. Other reciprocal pairs can survive.
- [Yandex](https://yandex.ru/support/webmaster/ru/yandex-indexing/locale-pages) dropped sitemap language annotations. For shared HTML use a complete set in the head. Check its supported languages and Russian region codes separately.
- Use language plus optional country, e.g. `en-GB`. Generic `en` can cover other English speakers. Use `x-default` for unmatched visitors where appropriate, including language selectors or automatic entry alongside fixed versions.

Compare main content before changing [identity](identity.md). Keep independent translations canonical in their language. For near-identical same-language regional duplicates, [Google](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) recommends a preferred canonical alongside hreflang. [Yandex](https://yandex.ru/support/webmaster/ru/robot-workings/canonical) ignores ordinary cross-subdomain canonicals. Verify Google’s choice with [indexed URL Inspection data](https://support.google.com/webmasters/answer/9012289?hl=en). The live test cannot predict it.

## Is there a real local presence?

Match branch ID, public address, phone, hours and destination against the owner’s records. [Google Business Profile](https://support.google.com/business/answer/13763036?hl=en) excludes online-only businesses. A [service-area business](https://support.google.com/business/answer/3038177?hl=en) that only visits customers hides its address. Serving several cities alone creates no extra branches. City pages that funnel everyone to one destination risk [doorway abuse](https://developers.google.com/search/docs/essentials/spam-policies#doorway-abuse).

Check [Yandex Webmaster](https://yandex.ru/support/webmaster/ru/site-geography/site-region) for the main host, assigned region, source and moderation status. Match a common region to documented coverage. Separate regional sites need distinct local value and navigation. For Business-derived discrepancies compare scheme, www, clean homepage and Maps publication. [Online profiles](https://yandex.ru/support/business-priority/ru/online-company) are direct-link only.

Fix the responsible route generator or branch record, then repeat the failing case and control. Leave consistent implementations alone. Record unavailable index or profile evidence. Profile edits and submissions need separate authorization.
