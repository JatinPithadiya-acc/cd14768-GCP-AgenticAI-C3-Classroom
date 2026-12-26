# Project Execution Evidence

The execution evidence below was collected in one ADK Web session.
The same session ID is visible in every screenshot, alongside the detailed
tool request or response panel.

Session ID: `911260cf-fa1f-4798-b7dc-54d8a1607d63`

## Required evidence checklist

- [x] Same-session conversation showing the database product lookup.
- [x] Database detailed request and successful response.
- [x] Database request for a product that does not exist and the agent's
  "No matching product was found" response.
- [x] Datastore request for Betty's Bird Boutique information and relevant
  document content in the tool response.
- [x] Google Search request for a current bird-related question, the grounded
  response, and visible source attribution.
- [x] One conversation/session containing all three tool executions.
- [x] Session ID visible in each screenshot.

## Recommended single-session prompt sequence

1. `Find Parrot Pellets in the product database and tell me the price.`
2. `Search the product database for a product named product-that-does-not-exist. Tell me if there is no match.`
3. `Use Betty's Bird Boutique's store datastore to find the Thursday opening hours and quote the relevant source-document text.`
4. `Use current Google Search grounding to summarize the latest reliable guidance on cockatiel diet and feeding. Include visible source links or source names.`

For a product lookup, verify that the detailed request contains
`product_name` and that the database response contains `product_name` and
`price`, or explicitly proves that no row matched.

For the datastore lookup, verify that the tool response contains part of a
stored Betty's Bird Boutique document rather than only a generic answer.

For Google Search, verify both the search request and a source link or source
name in the response. Do not substitute a store or database answer for Google
Search grounding.

## Screenshot files

The captured screenshots are in `project/evidence/screenshots/`:

- `01-parrot-pellets-database-request.png`
- `02-parrot-pellets-database-response.png`
- `03-product-not-found-database-request.png`
- `04-product-not-found-database-response.png`
- `05-store-datastore-request.png`
- `06-store-datastore-response.png`
- `07-google-search-agent-request.png`
- `08-google-search-agent-response.png`
- `09-google-search-grounded-answer.png`

