# Would the visitor lose anything at the other address?

Before merging addresses, preserve the original requests. Two parameters can look disposable on the same page. One may track a visit while the other selects a variant. Check what the visitor can still choose or buy at the proposed destination. Compare scheme, host, port, path case, trailing slash, encoding, query order and repeated keys against the router and actual destination. [URI syntax](https://www.rfc-editor.org/rfc/rfc3986.html#section-6.2.2.1) allows case normalization of scheme and host, but decoding `%2F` can change the route. Compare entity, purpose, inventory, language, price and usable state. [RFC 6596](https://www.rfc-editor.org/rfc/rfc6596.html) explains the loss when page two points at page one missing its content. Check [markets](markets.md) for regional and language variants.

For a retired equivalent prefer a direct permanent redirect. Where both variants must work, align any HTML head and HTTP Link canonicals, redirects, internal links, [sitemaps](sitemaps.md) and rendered output with the intended final URL. Verify its response. Trace conflicts to the template, router or header generator. Preserve attribution and functional state. When equivalence is uncertain, keep the separate addresses and identify the missing comparison.

- [Google](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) treats redirects and canonical annotations as strong signals and sitemap inclusion as weaker. Avoid noindex for selecting a representative.
- [Yandex](https://yandex.ru/support/webmaster/ru/robot-workings/canonical) can disregard different content, blocked or redirecting targets, chains, multiple targets and other domains or subdomains. Its documented www move is a specific case.

## Can Yandex safely ignore this key?

For `Clean-param: refid /books/`, compare `?refid=a` with the bare URL and `?refid=a&edition=2&page=3` with `?edition=2&page=3`. Try another value, a nested route and a sibling outside the prefix. If the key selects inventory anywhere in scope, narrow or omit the rule. Keep selection, language and pagination keys.

[Yandex Clean-param](https://yandex.ru/support/webmaster/ru/robot-workings/clean-param) applies across groups. Match case and the entire optional path prefix. Omitting the path affects the whole site. Check automatic parameter handling and overlapping Disallow rules first. Compare with [Webmaster GET settings](https://yandex.ru/support/webmaster/ru/indexing-options/get-parameters), where the restrictive rule wins a conflict. If unavailable, leave effective settings unverified. [Google's robots rules](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) omit this extension.
