# Google News and Discover

Use when a publisher asks about distribution, article discovery or a traffic change. Identify the article, target product, publication time and comparable period. Separate access, policy eligibility, recommendations and measured visibility. These rules apply to Google.

## Discover

[Indexed content meeting Discover policies](https://developers.google.com/search/docs/appearance/google-discover) is automatically eligible, including older work. Special markup is unnecessary. For large previews check a representative image, meaningful crop and permission via `max-image-preview:large` or AMP. Google recommends at least 1200 px width, more than 300,000 pixels and 16∶9 framing. Inspect the actual asset suggested by `og:image` or structured data. A missed recommendation alone cannot explain a traffic loss.

## News

[Google considers eligible publications automatically](https://support.google.com/news/publisher-center/answer/15898024). Since March 2025, submitted Publisher Center feeds no longer curate publication pages. [NewsArticle](https://developers.google.com/search/docs/appearance/structured-data/article) can clarify authorship and dates but is optional for Top stories.

Check [stable section URLs, HTML links, permanent article URLs, identifiable headlines, dates and article body in HTML](https://support.google.com/news/publisher-center/answer/9606708). Check [publisher transparency and sponsorship disclosures](https://support.google.com/news/publisher-center/answer/6204050). Review access for Googlebot and the Googlebot-News robots token. [Googlebot-News has no distinct HTTP user-agent string](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers).

When a [news sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap) exists, update it as stories publish. Allow one `news:news` block per URL and up to 1,000 per file. Verify `news:publication` name and language, `news:title` and `news:publication_date` against first publication. Editing or regenerating the feed never resets the two-day window. Remove older entries from a dedicated news sitemap or strip only news metadata from a combined sitemap. Keep eligible archive pages available. An intentionally empty news sitemap after a quiet period can be valid.

## Measurement

Match [Google News reporting](https://support.google.com/webmasters/answer/10083653) to news.google.com and the apps. Use Search results filtered to News for the Search tab. Discover has its own report. Both product reports have [impression thresholds](https://support.google.com/webmasters/answer/10268906). Missing data cannot establish zero impressions. If the technical evidence holds, record remaining uncertainty and avoid prescribing changes solely to chase distribution.
