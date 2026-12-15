# Images

[Google](https://developers.google.com/search/docs/appearance/google-images) discovers `img[src]`, including inside `picture`. Keep a real fallback with `srcset`. CSS backgrounds are ineligible through that mechanism. [Yandex](https://yandex.ru/support/images/ru/indexing) extracts images from indexed pages and also recognizes `data-src` and `data-original`. Check supported formats, surrounding text and descriptive alt text for meaningful images. Leave decorative backgrounds alone.

In image sitemaps, pair page `loc` with asset `image:loc`. For cross-domain entries check both domains in [Search Console](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps) or [Yandex Webmaster](https://yandex.ru/support/images/ru/sitemap-images). Yandex still documents optional image caption, title, geography and license tags retired by Google.
