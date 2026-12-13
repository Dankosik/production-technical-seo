# Diagnose visibility in generative search

Use this when someone asks about citations, reporting or content-use controls. Identify the product, URL and desired outcome. Separate crawl access, search eligibility, grounding (using material to compose an answer), displayed links and model training. Check effective policy before suggesting changes. A fetch proves a request. A dated answer with its query and link proves one appearance. For trends, use comparable provider reports and state their denominators. Missing reports leave visibility unknown.

## Google

[AI Overviews and AI Mode](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) require indexing and snippet eligibility. No special schema or llms.txt is required. Check preview restrictions and the effective [Search generative AI setting](https://support.google.com/webmasters/answer/16908024), including parent inheritance. It governs links and grounding in supported Search and Discover features. [Google-Extended](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) addresses model training and certain grounding outside Search. Blocking it alone leaves Search eligibility intact.

Since [2026-12-09](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms), Search Analytics supports `scope=generativeAi` for `web`, `webMultimodal` and `discover` from 2026-05-18. Compare clicks, impressions and CTR by page, date, country or device. Query breakdown and average position are unavailable. [Overall](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) already includes this segment. Keep Gemini app traffic separate.

## Microsoft

[Bing AI Performance](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) pools Copilot, Bing and selected partners. Grounding queries are sampled. Citation counts cannot establish rank or visits.

Under [legacy rules](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a), NOARCHIVE alone excludes content from Copilot grounding. NOCACHE permits URL, title and snippet, including [when both appear](https://blogs.bing.com/webmaster/2023/9/Announcing-new-options-for-webmasters-to-control-usage-of-their-content-in-Bing-Chat/).

[Microsoft's announced transition](https://blogs.bing.com/search/2026/10/your-content-your-choice-clearer-preferences-for-training-and-grounding/) separates AI Training (robots.txt or page) and AI Grounding (page). New preferences apply on crawl from 2027-02-01. For sites relying on legacy controls, verify scope and the deadline of 2027-03-01. Preserving grounding restrictions through the transition requires both page preferences and a temporary Webmaster Tools choice. The latter covers each page until recrawl or 2027-09-30, whichever comes first.

## OpenAI and Yandex

[OAI-SearchBot](https://developers.openai.com/api/docs/bots) governs ChatGPT search inclusion. Navigational links may remain after exclusion. GPTBot concerns potential training. ChatGPT-User reflects user actions where robots.txt may not apply.

[YandexAdditional or YandexAdditionalBot](https://yandex.ru/support/webmaster/ru/adding-site/indexing-prohibition) restrictions limit Alice AI display after 2–14 days. Training implications remain unverified. [Alice Share of Voice](https://yandex.ru/support/webmaster/ru/service/alice-answers) measures mentions among answered queries where the site already ranks sufficiently high.

Reviewed 2026-12-14. Recheck provider guidance before changing policy, crossing transition dates or promising a report.
