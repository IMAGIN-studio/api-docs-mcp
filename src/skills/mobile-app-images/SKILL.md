---
name: mobile-app-images
description: Show IMAGIN.studio car images in a native mobile app (iOS/Swift, Android/Java or Kotlin, Flutter), with the Referer header and the local caching that apps must implement themselves. Use when the user loads IMAGIN.studio images in an app rather than a web browser.
---

# Car images in a mobile app

## Steps

1. Build the image URL first with the `getimage-url` skill (or `search_docs` for the getImage
   parameters). Everything below is only what an app adds.
2. Set a `Referer` header on every request, so the request is recognised as coming from the app.
   Use one consistent value that stands for the app (for example the app's website), with no
   personal data in it.
   - Swift: `URLRequest`, then `request.setValue(..., forHTTPHeaderField: "Referer")`.
   - Android: `HttpURLConnection` with `setRequestProperty("Referer", ...)`, or an OkHttp header.
   - Flutter: the `http` package, with the header in the `headers` map.
3. Cache the images locally and honour the TTL from the response headers. Every IMAGIN.studio
   response has a TTL of at most 7 days. A browser respects it by itself; an app must implement it,
   or it either requests the image on every display or keeps a stale image forever. When the TTL
   runs out, request the same URL again: an improved image for the same URL then reaches the app.
4. Pick a `width` that fits the device's display size and density, not the largest size.

## Look up in the docs

Call `search_docs` with:

- "mobile app referrer header Swift Android Flutter" for the code samples per platform
- "TTL in a mobile app" for the caching rule
- "width standard CDN sizes" for the sizes to choose from

## Pitfalls

- The Referer header is one part of securing the integration, not all of it; the docs advise using
  it together with other authentication and authorisation.
- Do not bundle IMAGIN.studio images in the app package: they are served from the CDN, and the TTL
  is what lets corrected images reach users.
- Never put a `customerSecret` in an app. Signed URLs are generated on a backend; see the
  `signed-urls` skill.
