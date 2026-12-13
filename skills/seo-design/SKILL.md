---
name: seo-design
description: Design search access for a new site or route family. Choose landing URLs, catalog navigation, duplicate handling and language variants.
---

# Which address should someone find?

Start with the [scope and evidence](../seo-audit/references/decision.md). Follow a visitor from a search result to the task they should be able to complete. Which useful states belong only inside the product?

For each distinct page type, give one address or pattern, the purpose it serves, how a crawler can discover it and what a direct visit must return. Identify who generates the URL, incoming links and response. Derive this expectation from product behavior before reading current tags.

- Can a visitor reach the last item without interacting with a control? See [navigation, filters and pagination](references/navigation.md).
- Should two addresses represent one result? See [equivalence, canonical signals, parameters, sitemaps and languages](references/identity.md).
- Should a public utility stay out of search, or must access itself be restricted? See [crawl and indexing controls](../seo-audit/references/access.md).

Test the choice against a nearby case where the answer would change. Protect working routes. Stop when an engineer can build and check the intended path. Leave a consequential product choice explicit if the evidence supports either outcome.
