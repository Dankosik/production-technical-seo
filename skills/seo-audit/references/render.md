# At which boundary does the page change?

Open the exact address in a clean browser context. Keep the document response and redirect chain. Compare raw HTML with the DOM after the relevant data loads, before any click or scroll. Check meaningful content, status, title, robots, canonical and outgoing links. Repeat via an internal transition if it could reuse data or avoid the server route.

- **Direct entry fails alone.** Inspect route matching, fallback status, deep links, locale selection and the generated file for a static build. A working client transition can mask a missing document.
- **Initial response differs.** Compare like-for-like build, server output and available edge captures. Hold host, language, user state and device constant. Compare cache key, Age, Vary and release identifier before blaming the template. A header can be added after the application.
- **Content changes after load.** For SSR or SSG check what hydration replaces. For a client shell inspect scripts, API responses, resource permissions, load errors and whether interaction is required. Contrast a working peer. Test both initial entry and the transition that previously worked.

[Google uses the mobile representation](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing). Compare smartphone and desktop content, links and directives when delivery varies. [Yandex rendering](https://yandex.ru/support/webmaster/ru/yandex-indexing/rendering) can depend on its own choice and site settings. Browser emulation tests a hypothesis about delivery. Check engine evidence before attributing a render to its crawler.
