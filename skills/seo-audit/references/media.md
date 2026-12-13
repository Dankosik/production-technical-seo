# Images, video and downloadable documents

Use when a particular asset should be found, excluded or associated with a landing page. Identify the engine, intended destination and a comparable working example. Trace HTML and rendering without interaction to each final resource. Check redirects, response bytes, MIME type, applicable robots rules and HTTP directives on each host. A 200 page can reference a CDN placeholder. Redact signed URLs.

## Images

[Google](https://developers.google.com/search/docs/appearance/google-images) discovers `img[src]`, including inside `picture`. Keep a real fallback with `srcset`. CSS backgrounds are ineligible through that mechanism. [Yandex](https://yandex.ru/support/images/ru/indexing) extracts images from indexed pages and also recognizes `data-src` and `data-original`. Check supported formats, surrounding text and descriptive alt text for meaningful images. Leave decorative backgrounds alone.

In image sitemaps, pair page `loc` with asset `image:loc`. For cross-domain entries check both domains in [Search Console](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps) or [Yandex Webmaster](https://yandex.ru/support/images/ru/sitemap-images). Yandex still documents optional image caption, title, geography and license tags retired by Google.

## Video

[Google](https://developers.google.com/search/docs/appearance/video) expects an indexed page performing well in Search whose primary purpose is watching one video. Verify a prominent player discoverable without clicks and a stable, fetchable thumbnail. Previews and key moments need access to video bytes. A supplementary clip may warrant no change. The [video report](https://support.google.com/webmasters/answer/9495631) covers indexed pages with detected video, at most one indexed video per page.

Match [video sitemap fields](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps) to the resources. Use `loc` for the watch page. Include at least one of `video:content_loc` for the video file (preferred) or `video:player_loc` for the player. In `VideoObject` the corresponding file and player fields are `contentUrl` and `embedUrl`.

For Yandex check [player embedding and HTTPS](https://yandex.ru/support/video/ru/partners/videoplayer). [Additional markup](https://yandex.ru/support/video/ru/partners/markup) may be unnecessary for major hosted players.

## Documents

Test the file itself for extractable text and supported format. [Googlebot for Search](https://developers.google.com/search/docs/crawling-indexing/googlebot) fetches the first 64 MB of PDFs and 2 MB of other supported files, uncompressed. Media crawlers can differ. [Yandex](https://yandex.ru/support/webmaster/ru/robot-workings/documents-indexing) specifies 10 MB for listed documents. It indexes only the first three pages of image-only PDFs and excludes text inside images. Consider verified OCR.

For equivalent copies check an absolute canonical HTTP Link on the duplicate ([Google web results](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [Yandex same domain](https://yandex.ru/support/webmaster/ru/robot-workings/canonical)). For public file exclusion check [X-Robots-Tag noindex](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag) on a crawlable response. Private files need access controls. Attribute defects to the failing layer and distinguish a corrected response from observed indexing or impressions.
