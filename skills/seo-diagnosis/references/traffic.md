# What fell?

Identify which metric changed and where it was counted. Match property, filters, aggregation, search surface, time zone and completeness. Compare affected and unchanged templates over complete periods matched by weekday and season. Show preliminary data separately. Split by market, query cohort and device when the mix changed.

## Check attribution before estimating loss

[Google](https://support.google.com/webmasters/answer/7042828?hl=en) usually assigns clicks and impressions to its selected canonical. Check the whole group across old and new properties without double counting. [Search Console](https://support.google.com/webmasters/answer/17010575?hl=en) uses Pacific Time for daily reporting outside the 24-hour view. Anonymous queries and truncation can prevent row sums from matching totals.

[Yandex Webmaster](https://yandex.ru/support/webmaster/ru/service/statistics) includes organic results and dynamic placements in query clicks and impressions. Establish the contribution of each before claiming an organic trend. Its [extended archive](https://yandex.ru/support/webmaster/ru/service/stat-all-pages) covers URLs in a fetched sitemap and pages declaring a canonical to them. Check coverage against the intended inventory.

## Follow the first unexplained change

- Fewer indexed pages? Identify the missing URLs and reasons in [processed records](records.md). Separate intended consolidation from lost destinations.
- Fewer impressions? Compare positions for matched queries, demand and search surface. A different query mix can move the average without a rank change on a single query.
- Fewer clicks at similar impressions? Compare CTR, result appearance and device mix within the same segments.
- Stable comparable clicks with fewer [Analytics sessions](https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console) or [Metrica visits](https://yandex.ru/support/webmaster/ru/service/queries-analytic)? Check landing failures, redirects, consent and tag changes. Clicks and sessions count different events.
- A release nearby? Compare the prior build and an unaffected cohort. If the crawler had yet to receive the new version, an indexing change caused by that version cannot explain an earlier loss. A broken landing page can affect visits immediately.

See [Google's drop analysis](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops) and [Yandex position diagnostics](https://yandex.ru/support/webmaster/ru/site-indexing/rank-diy) for engine-specific alternatives.
