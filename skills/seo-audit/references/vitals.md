# Which visitors experienced the delay?

Identify the device, population, dates, page type and version behind the complaint. Good p75 targets for [Core Web Vitals](https://web.dev/articles/vitals) are LCP ≤ 2.5 s, INP ≤ 200 ms and CLS ≤ 0.1. A score alone cannot explain a search traffic change.

[PageSpeed Insights](https://developers.google.com/speed/docs/insights/v5/about) can fall back from URL to origin or lack field data. Its trailing 28 days can span multiple releases. Check the actual granularity and missing metrics. [Search Console groups similar URLs](https://support.google.com/webmasters/answer/9205520?hl=en). A group label cannot identify the cause on one example. Do not average group percentiles. Use comparable field cohorts or a correctly scoped distribution when quantifying impact.

## Which part would a fix change?

Reproduce the affected action with a matched control. Compare repeated traces under equivalent conditions. Follow the measured delay.

- **[LCP](https://web.dev/articles/optimize-lcp).** Identify the element on that viewport. Separate document response, resource discovery, transfer and render delay. If the image finished at 1.1 s but appeared at 3.9 s, test the visibility gate before compressing it. For a late request inspect how the browser discovers and prioritizes the resource.
- **[INP](https://web.dev/articles/optimize-inp).** Replay a real interaction. Separate input delay, handler work and presentation of the next frame. A short handler can wait behind a long task. Lighthouse blocking time cannot substitute for field INP.
- **[CLS](https://web.dev/articles/optimize-cls).** Inspect the worst shift window through scrolling and late updates. Find the insertion or resize that displaced the visible element. Check space reservation at real breakpoints and whether recent input excludes the shift.

For local verification show how that component changed while the page stayed usable. For a population or release claim identify independent field evidence, version overlap and sampling limits. If deeper profiling is needed, name the discriminating measurement and keep the SEO conclusion bounded.
