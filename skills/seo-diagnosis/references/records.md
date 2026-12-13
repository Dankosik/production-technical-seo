# Why is this URL missing from search?

Establish whether the exact URL should appear independently. Match the engine, property, host and sitemap filter. Keep original timestamps and align time zones for rollout by cohort, cache turnover, last crawl, processed state and export. A fresh export can describe an old visit. Even a later visit needs evidence of the version served.

## Choose the next check from the recorded state

- **Unknown or absent from examples.** Inspect the URL directly and check incoming links and sitemap inclusion. [Google Page indexing](https://support.google.com/webmasters/answer/7440203?hl=en) covers known URLs. Example lists can omit addresses even below their 1,000-row cap.
- **Discovered, currently not indexed.** Google knows the URL. Compare its age with similar pages and check for a subsequent [document fetch](crawl.md). **Crawled, currently not indexed** means a fetch occurred. Check the returned main content, blocked resources and duplicates before attributing a cause.
- **Blocked by robots.txt.** Check which rule applies to the actual crawler. Both [Google](https://developers.google.com/search/docs/crawling-indexing/block-indexing) and [Yandex](https://yandex.ru/support/webmaster/ru/controlling-robot/robots-txt) need access to read a changed indexing directive. Keep private content protected.
- **Excluded by noindex.** Check the final X-Robots-Tag headers and HTML from the same response. Removing a meta tag can leave an edge header in force.
- **[Soft 404](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors).** Compare the rendered 200 response with the underlying record. Restore missing content for an existing item. A permanently deleted item without a replacement merits 404 or 410.
- **Duplicate or alternate.** Compare declared and selected destinations. If the intended representative is indexed and consolidation was deliberate, leave it alone. Use processed [Google URL Inspection](https://support.google.com/webmasters/answer/9012289?hl=en) data to establish Google's choice. A live test describes current access.

Compare [Yandex crawl statistics](https://yandex.ru/support/webmaster/ru/service/site-indexing) with [Pages in search](https://yandex.ru/support/webmaster/ru/service/searchable). The crawl changes view misses content-only updates at unchanged HTTP status. Search lists can lag by days and show up to 50,000 entries. Check the exclusion, visit and update dates separately from the discovery source. For [low demand](https://yandex.ru/support/webmaster/ru/site-indexing/excluded-pages), compare distinctive content with included peers before proposing infrastructure changes.

When records predate the fix, state what delivery evidence proves. Seek refreshed engine status after a verified fetch of the corrected version, then complete [performance windows](traffic.md). A submission receipt proves neither.
