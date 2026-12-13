# Which version did the engine see?

Keep the original timestamps and align time zones for rollout by cohort, cache turnover, crawler visit, processed state, report extraction and the observed metric window. A recent export can describe an old crawl. A later visit still needs evidence of the response version.

- [Google URL Inspection](https://support.google.com/webmasters/answer/9012289?hl=en) separates indexed data from the live test. Record last crawl, fetch, relevant exclusion, user-declared canonical and Google-selected canonical where available. Only processed data can establish Google's choice. [Page indexing examples](https://support.google.com/webmasters/answer/7440203?hl=en) are limited to 1,000 per list and can omit URLs below that limit.
- Compare [Yandex crawl statistics](https://yandex.ru/support/webmaster/ru/service/site-indexing.html) with [Pages in search](https://yandex.ru/support/webmaster/ru/service/searchable). Check last visit, exclusion reason, data source, update date and list limits. Do not equate absence from a sample with removal.
- For logs check [crawler identity](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests), edge versus origin coverage, cache hits, sampling and status. A user-agent label alone is weak. Even a verified request leaves processing and selection open.

If the recorded crawl predates the fix, report delivery separately. Look next for a later verified visit to that version, then refreshed engine records, then complete [performance windows](traffic.md). A submission receipt cannot stand in for these events.
