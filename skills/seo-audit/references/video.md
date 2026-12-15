# Video

[Google](https://developers.google.com/search/docs/appearance/video) expects an indexed page performing well in Search whose primary purpose is watching one video. Verify a prominent player discoverable without clicks and a stable, fetchable thumbnail. Previews and key moments need access to video bytes. A supplementary clip may warrant no change. The [video report](https://support.google.com/webmasters/answer/9495631) covers indexed pages with detected video, at most one indexed video per page.

Match [video sitemap fields](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps) to the resources. Use `loc` for the watch page. Include at least one of `video:content_loc` for the video file (preferred) or `video:player_loc` for the player. In `VideoObject` the corresponding file and player fields are `contentUrl` and `embedUrl`.

For Yandex check [player embedding and HTTPS](https://yandex.ru/support/video/ru/partners/videoplayer). [Additional markup](https://yandex.ru/support/video/ru/partners/markup) may be unnecessary for major hosted players.
