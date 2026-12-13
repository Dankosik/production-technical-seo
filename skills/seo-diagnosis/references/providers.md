# Read search provider evidence

Use this when an index snapshot, traffic change or delivery receipt affects the diagnosis. Prefer an existing export or authorized read connection. Match the exact property, host and URL first. Record period, timezone, filters, aggregation, retrieval time, rows and missing coverage. Redact access details and private queries. Stop on ambiguous ownership, permission failure, exhausted quota or repeated pages. Report partial evidence and the smallest missing check. Pin the last complete export separately. Keep partial rows for diagnosis without letting them replace the comparison baseline.

## Google Search Console

Use [read methods](https://developers.google.com/webmaster-tools/v1/api_reference_index) with `webmasters.readonly`. Take `siteUrl` from `sites.list`. Both [Search Analytics](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) and [index inspection](https://developers.google.com/webmaster-tools/v1/urlInspection.index/inspect) read via POST.

Compare finalized Pacific days with matching type, scope and aggregation. Get totals before grouping by page or query. For detail, request one day and type at a time, `rowLimit=25000`, `startRow=0`. Advance by page size until short or empty. Check duplicate keys across ties. The [50,000-row daily ceiling per type](https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data) and [anonymized queries](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive) limit reconciliation.

Compare last crawl and declared versus selected canonical with release time. Inspection describes Google's indexed version. A fresh live test and requesting indexing are separate actions. Prioritize representative URLs within [inspection limits](https://developers.google.com/webmaster-tools/limits) of 2,000/day and 600/minute per site. [Indexing API](https://developers.google.com/search/apis/indexing-api/v3/quickstart) notifications cover job postings and qualifying livestreams only.

## Yandex Webmaster

Resolve user and host IDs from [v4 resources](https://yandex.ru/dev/webmaster/doc/ru/concepts/getting-started). GET reads recrawl quota, queue or task status. POST to the queue creates work. POST to [query-analytics/list](https://yandex.ru/dev/webmaster/doc/ru/reference/host-query-analytics) reads two weeks of data. Fix query versus URL, placement, device, region and sort. Advance `offset` from zero by records returned, `limit` 1–500, against `count`. Flag changing counts or premature empty pages. Stop on 429. The monitoring threshold is 10,000 calls/hour per domain.

## Bing and IndexNow

Use [Webmaster.read](https://learn.microsoft.com/en-us/bingwebmaster/oauth2). [GetUrlInfo](https://learn.microsoft.com/en-us/dotnet/api/microsoft.bing.webmaster.api.interfaces.iwebmasterapi) supplies index evidence. GetPageStats and GetQueryStats return top results. Submission quota belongs to sending URLs.

Even a GET to [IndexNow](https://www.indexnow.org/documentation) submits a change. Inspect existing receipts offline. Check host and key directory scope, up to 10,000 URLs per POST. A 200 confirms receipt, 202 awaits key validation. Verify crawl and index separately. Reserve submissions, sitemap changes and recrawl requests for explicit authorization. Recheck method contracts and quotas before integration or scaling. Figures reviewed 2026-12-14.
