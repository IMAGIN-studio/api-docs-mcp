---
name: signed-urls
description: Generate IMAGIN.studio signed URLs with getSignedUrl on a backend, so the customer key and request parameters are not visible in front-end code. Use when the user wants to hide or protect their customer key, or asks about getSignedUrl, customerSecret or backend API calls.
---

# Signed URLs

A signed URL is a masked `getImage` request: others cannot read the customer key from it and reuse
it on their own site.

## Steps

1. Credentials: the `customerId` (used for front-end calls) and the `customerSecret` (a password),
   both in the IMAGIN.studio dashboard. The secret stays on the backend.
2. On the backend, call `https://cdn.imagin.studio/getSignedUrl?` with the same car and image
   parameters a `getImage` request would have (see the `getimage-url` skill). A `customer`
   parameter in the query is ignored.
3. Authenticate with the header `Authorization: Basic <base64 of customerId:customerSecret>`.
4. Append the returned string to `https://cdn.imagin.studio/` and use that URL as the image source.
5. Store the result (database, CMS) and reuse it: the same parameters always give the same signed
   URL, it never expires, and there is nothing gained by generating it per page view.

## Look up in the docs

Call `search_docs` with:

- "creating a signedUrl" for the lifecycle, caching and the four implementation steps
- "connecting to backend CDN API methods" for the Authorization header

## Pitfalls

- Never put the `customerSecret` in front-end code, a mobile app or a public repository.
- A signed URL cannot be revoked. Rotate the `customerSecret` regularly and retire old ones; that
  protects the `getSignedUrl` access, not URLs already issued.
- No need to regenerate after IMAGIN.studio corrects an image: the CDN caches by the rendering
  parameters, not by the URL string, so the corrected image appears at the existing signed URL once
  the CDN cache expires.
