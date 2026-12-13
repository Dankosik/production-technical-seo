# Would the visitor lose anything at the other address?

Keep the original requests. Compare scheme, host, port, path case, trailing slash, encoding and query combinations against the router and actual destination. [URI syntax](https://www.rfc-editor.org/rfc/rfc3986.html) allows case normalization of scheme and host. Check the rest before folding. Compare entity, purpose, inventory, language, price and usable state. [RFC 6596](https://www.rfc-editor.org/rfc/rfc6596.html) explains why pointing a second page at a first page missing its content loses information.

For a retired equivalent prefer a direct permanent redirect. Where both variants must work, align HTML head and HTTP Link canonical declarations, redirects, internal links, sitemap and rendered output with the intended final URL. Check its own response. For conflicts identify the producer of each vote and resolve by purpose. Keep attribution and functional parameters working.

- [Google](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) treats redirects and canonical annotations as strong signals and sitemap inclusion as weaker. Avoid noindex for selecting a representative.
- [Yandex](https://yandex.ru/support/webmaster/ru/robot-workings/canonical) can disregard different content, blocked or redirecting targets, chains, multiple targets and other domains or subdomains. Its documented www move is a specific case.
- [Yandex Clean-param](https://yandex.ru/support/webmaster/ru/robot-workings/clean-param) applies across groups. Check case and the entire optional path prefix. For `Clean-param: refid /books/` try both a neutral referral and a mixed query with a meaningful key. Keep selection, language and pagination parameters. Check automatic handling of tracking parameters before adding a rule. Do not rely on this extension for Google.

## Which inventory and locale?

Check [Sitemaps protocol](https://www.sitemaps.org/protocol.html) scope, UTF-8, escaping, absolute locations, limits and accessible child maps. List intended final URLs with truthful change dates. [Google](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) ignores priority and changefreq. Check [Yandex file diagnostics](https://yandex.ru/support/webmaster/ru/indexing-options/sitemap.html) separately.

For translations keep accessible same-language canonical targets. Check actual translated content, reciprocal absolute hreflang sets including self and appropriate region codes. Try a clean visit without a locale cookie. Use x-default for a suitable fallback. [Google](https://developers.google.com/search/docs/specialty/international/localized-versions) accepts HTML, header or sitemap implementations. [Yandex](https://yandex.ru/support/webmaster/ru/yandex-indexing/locale-pages) discontinued language annotations via sitemap. Shared HTML alternates can serve both.
