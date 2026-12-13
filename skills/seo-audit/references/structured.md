# Structured data and search features

Use this when a template, plugin or feed changes entity facts or a search feature appears missing. Identify the target engine, feature, page type and device. Check current feature documentation before treating a warning as a defect.

## Reconstruct the entities

Compare initial HTML and rendered output with visible content. Parse all relevant JSON-LD blocks, including arrays and `@graph`. Resolve relative identifiers against the document base. Follow nested objects and [`@id` references](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) across blocks. Repeated identifiers can connect complementary facts. Flag incompatible facts for one entity, including conflicts with microdata. Find the responsible generator.

For [variant pages](../../seo-design/references/products.md), connect `ProductGroup` to each `Product` via `hasVariant` or `isVariantOf`. Verify group and distinct variant IDs. Match each `Offer` to its SKU, seller, selection URL, price, currency and availability in the same region and time window. Compare available feed and checkout evidence. [Google](https://developers.google.com/search/docs/appearance/structured-data/product-variants) permits a stable graph covering all selectable options. Independent pages each need self-contained group and local variant details. Omit `ProductGroup.url` there.

## Test the intended feature

- [Google product snippets](https://developers.google.com/search/docs/appearance/structured-data/product-snippet) require a name plus qualifying reviews, aggregate rating or offers. Reserve `AggregateOffer` for multiple offers of one product. [Merchant listings](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing) need direct purchase, name, image and an `Offer` with positive active price and currency.
- [Yandex Webmaster](https://yandex.ru/support/webmaster/ru/supported-schemas/goods-prices) specifies `Product` with name, description, brand, image URL and `Offer` or `AggregateOffer` with availability, price or low price, and currency. [Yandex Products](https://yandex.ru/support/merchants/ru/microdata) shows JSON-LD and makes description optional. Google-style grouping support remains unconfirmed. [Catalog JSON-LD processing](https://yandex.ru/support/merchants/ru/catalogs) is explicitly uncertain.
- Match [`Organization`](https://developers.google.com/search/docs/appearance/structured-data/organization) to the actual business. Google recommends a specific subtype such as `OnlineStore` on the home or about page. Distinguish seller from brand.
- For `BreadcrumbList`, follow a real navigation path. [Google desktop](https://developers.google.com/search/docs/appearance/structured-data/breadcrumb) expects at least two ordered `ListItem` entries with names, positions and `item` links except that the last link is optional. [Yandex](https://yandex.ru/support/webmaster/ru/supported-schemas/navigation-links) documents JSON-LD, same-domain paths and optional numeric positions.

Report syntax, feature eligibility, feed processing and observed display separately. Validation alone proves neither indexing nor appearance. Keep valid markup when only an optional enhancement is missing.
