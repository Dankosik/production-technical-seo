# Which layer returned the old representation?

Use this when a release, device or language change appears inconsistently. Pick a marker that matters to search, such as a removed noindex. Record when it should have changed. Compare matched GETs at the public edge and the origin using available captures. Hold URL, release, request headers and user state constant. Save status, marker, Date, Age, Cache-Control, Vary, validators and any documented cache status. A query suffix may select a different cache key.

## Find the first stale copy

- If the origin already serves old HTML, check build inputs and regeneration. With [time-based Next.js ISR](https://nextjs.org/docs/app/guides/incremental-static-regeneration), the first request after expiry can get the previous page while regeneration runs. Failure can retain the last successful version. Compare the next request after confirmed success.
- If the edge differs, check the deployed rules. [Age](https://www.rfc-editor.org/rfc/rfc9111.html#section-5.1) estimates seconds since generation or validation across caches. Its absence cannot establish an origin fetch. For shared caches, [s-maxage overrides max-age](https://www.rfc-editor.org/rfc/rfc9111.html#section-5.2.2). Unqualified no-cache requires validation before reuse, private bars shared storage, and no-store generally bars storage.
- If variants differ, compare [Vary](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.1) with actual cache keys. On an isolated fixture, request mobile then desktop, reverse the order with a fresh cache and check each marker. A result that follows the first visitor suggests a shared key.

## Test reuse across an update

Keep the original 200 body and ETag. Replay a GET with If-None-Match for the same variant. Separately test Last-Modified with If-Modified-Since. [If-None-Match takes precedence](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.2) and uses weak comparison. A [304](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.5) has no body and tells the client to reuse its stored representation.

After a meaningful change, compare an unconditional GET with the old validator replay at the same layer. If the marker changed but the old copy still validates, trace which layer generated the validator and which answered 304. A template change can leave the record timestamp untouched. Report missing comparisons explicitly. Avoid purging evidence or inferring recrawl or index state from HTTP freshness.
