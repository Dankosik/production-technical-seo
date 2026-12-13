# Where is the next real link?

Start with a known entry per market. Follow resolved [anchors with href](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) to the target, recording the shortest observed path and any redirects. Compare source with rendered links before interaction. Check meaningful anchor text and the destination it actually opens. [Yandex](https://yandex.ru/support/webmaster/ru/recommendations/frequent-mistakes) also recommends ordinary links alongside scripted transitions.

Count hops through links. Path slashes tell you little about reachability. Compare with an independent inventory. A page missing incoming links in this sample may be known via sitemap or history. Even a cluster with many internal links can be unreachable from the entry.

## Can a crawler reach the next batch?

Try a direct visit to the next URL, the last real batch and an item unique to it. Keep a sequential link path alongside infinite scroll or Load more. [Google pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading) uses distinct URLs and a canonical per page. Google no longer uses rel=next/prev for this. A fragment or click alone is unreliable. Check [identity](identity.md) before merging batches.

## Which filters deserve a route?

A stable selection with its own audience, inventory and useful entry can warrant an independent linked landing. A display preference can keep user state while sharing the main address for search. Sorting can change membership on individual pages. Compare complete sets, slices and unique item paths.

Bound generated combinations by useful states and stable ordering. [Google's facet guidance](https://developers.google.com/crawling/docs/faceted-navigation) recommends 404 at empty, nonsensical or nonexistent combinations. Distinguish a temporarily empty but useful page. Before restricting crawl of an unbounded space, protect valuable routes and check whether any [exclusion needs to be read](../../seo-audit/references/access.md).
