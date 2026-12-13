# Are important pages waiting for a crawl?

Investigate a growing backlog of known URLs or delayed refreshes against the site's baseline. If the intended documents were fetched promptly, follow [indexing decisions](records.md). A drop in origin requests alone cannot establish crawl loss.

## Measure coverage before explaining it

Start with a dated inventory of expected public URLs from the CMS or routing data. Keep host, exact URL, template, publish or change time, intended canonical, inbound links and sitemap membership. Join requests on the actual URL before redirects or canonical grouping. Preserve significant parameters. Keep inventory rows without matches and separately count requested URLs outside the inventory.

Check time zones, missing intervals, sampling and host coverage. Use [CDN logs](https://developers.google.com/search/blog/2026/11/crawling-cdn) for the response delivered. Cache hits and edge errors may never reach origin. Correlate layers by request ID where possible and count each client request once.

Verify the client IP observed by the trusted edge. Use [Google's crawler-specific ranges or reverse and forward DNS](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests). For [Yandex](https://yandex.ru/support/webmaster/ru/robot-workings/check-yandex-robots), validate the reverse name against an official domain at a label boundary and resolve it back to the same IP. Separate unverified user agents, test fetches and resources from regular document crawls.

Compare cohorts at the same age since publication. Count distinct URLs with a successful document fetch, only failures, or no observed request. Account for redirects and revalidations separately. Report time to first success alongside the share still waiting. With incomplete logs, leave full coverage open. [Crawl Stats](https://support.google.com/webmasters/answer/9679690?hl=en) counts repeats and redirect hops and can omit requests.

## Test competing explanations

[Google's capacity limit](https://developers.google.com/crawling/docs/crawl-budget) is shared across crawlers per hostname. Look for latency, 429s, 5xx or competing load preceding delays. Demand varies by crawler, content changes and known inventory. [Yandex's per-host speed setting](https://yandex.ru/support/webmaster/ru/service/crawl-rate) is advisory.

Trace a suspected trap to links generating ever more equivalent URLs, such as repeated filters. Compare its request share with changes in important-page delays. Prove equivalence before narrowing [parameter handling](../../seo-design/references/identity.md). Keep useful listings and pagination reachable. After a fix, check both the [unwanted combinations](https://developers.google.com/crawling/docs/faceted-navigation) and fresh-page coverage. Fewer duplicate requests alone cannot prove faster discovery.
