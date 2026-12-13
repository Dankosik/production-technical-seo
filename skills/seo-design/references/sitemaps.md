# Does the published index describe the intended release?

When a generator changes or reported coverage drops, establish the expected set of final [preferred URLs](identity.md) from a dated publishing snapshot. Record host, scope and whether this release promises full coverage. [Yandex allows a recent-change subset](https://yandex.ru/support/webmaster/ru/controlling-robot/sitemap) on large sites. Compare that subset with its declared window. A missing entry alone cannot establish removal from search.

## Can each file be consumed?

Check the index and every referenced child, including status, crawl access, decompression and XML parsing. For both engines, root-level files on the matching host are a simple default. Check directory scope before moving files. [Google allows configured cross-site submission](https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps). Yandex requires the same domain and HTTP 200.

Follow the [Sitemaps protocol](https://www.sitemaps.org/protocol.html). Check UTF-8, the sitemap namespace, absolute page locations under 2,048 characters and URL encoding followed by XML escaping such as `&amp;`. Each file must meet **both** limits of 50,000 entries and 52,428,800 uncompressed bytes. Count child files in an index and URLs in a map.

## Can updates leave a gap?

Merge the parsed children, count duplicates separately and compare unique locations against the expected set in both directions. Equal totals can hide a missing range. Check pagination over changing source rows. Use a consistent snapshot and stable partitions where needed. Replay an insert, move and deletion, then repeat the same update. Verify old and new partitions and advance the change cursor only after success.

Page `lastmod` records a significant page change. Index `lastmod` records a change to that child file. Omit unknown dates. [Google expects verifiable dates](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) and ignores priority and changefreq. Yandex documents priority for crawl order.

Test a missing or truncated child before release. Validate versioned children before switching the index. Keep the previous complete set for rollback and cached readers. Report failed ranges and recheck the published files separately from [Yandex processing](https://yandex.ru/support/webmaster/ru/indexing-options/sitemap), crawler retrieval and page indexing.
