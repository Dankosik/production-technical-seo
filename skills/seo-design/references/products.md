# Product variants and stock changes

Use this when a catalog, selector or feed change can alter which item a shopper reaches or which pages search should consolidate. Establish what the store sells and which pages deserve independent discovery. Trace a model, two contrasting SKUs and their offers from the catalog through the URL resolver to the purchase action.

## Choose the URL contract

Open each variant link without saved state. Check the selected options, image, price, currency, availability and SKU targeted by the buy button. Reload after switching variants. A path or query can restore the selection. [Google ignores fragments for indexing](https://developers.google.com/search/docs/specialty/ecommerce/designing-a-url-structure-for-ecommerce-sites). Preserve direct selection through redirects and cache keys.

- **One product document.** When every option is selectable in place, use one canonical for the group, usually the unselected model URL. Keep working variant URLs in product links that promise a specific choice.
- **Independent product pages.** When each color has its own substantive page, keep distinct canonical targets for those pages. Optional size selections within a color can consolidate there. A shared parent SKU alone cannot justify merging pages. Match internal discovery links and sitemap entries to the intended canonical set.

Apply [Google’s variant rules](https://developers.google.com/search/docs/appearance/structured-data/product-variants) to the observed behavior. Check [entity and offer markup](../../seo-audit/references/structured.md) against that decision. In [Merchant Center](https://support.google.com/merchants/answer/6324507?hl=en), keep individual variant IDs and a shared item group ID.

## Decide availability separately from page removal

Check order acceptance and replenishment for the affected SKU and region. A zero inventory count alone settles neither.

- Temporarily unavailable with orders closed? Keep a useful page, disable that selection for purchase and show `OutOfStock`. [Google’s feed](https://support.google.com/merchants/answer/6324448?hl=en) keeps `out_of_stock`. [Yandex Products](https://yandex.ru/support/merchants/ru/mistakes) asks to exclude unorderable items from its source. Its [Search YML](https://yandex.ru/support/merchants/ru/offers) accepts only `true` when `available` is supplied.
- Orders still accepted? Google distinguishes an unreleased product (`preorder`) from restocking (`backorder`). Supply `availability_date` and display expected shipment timing. For delayed shipment verify eligibility in the specific Yandex program separately. Taking an order alone cannot justify declaring `available="true"` or copying Google's feed state.
- Permanently retired? Remove the offer from merchant feeds. Preserve useful documentation with accurate status. For a removed page, permanently redirect only to an equivalent replacement or [return 404 or 410](https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors). Update affected links and sitemap entries.

Recheck the neighboring SKU and a restock transition. If order policy is unknown, identify the missing catalog decision before changing availability or retiring URLs.
