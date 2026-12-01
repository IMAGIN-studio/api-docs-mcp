---
name: getimage-url
description: Build an IMAGIN.studio getImage URL for a car image from the vehicle data the user has (make, model, paint, angle, zoom, size). Use whenever code or content needs an IMAGIN.studio car image, on a website, in an app, a CMS, an e-mail or a backend; the channel-specific skills start from the URL this one builds.
---

# Build a getImage URL

`getImage` returns one car image. Every image use case (website, mobile app, e-mail, 360 spinner,
lifestyle scene) starts from the URL built here.

## Steps

1. Start from `https://cdn.imagin.studio/getImage?customer={customer-key}`. The customer key is the
   customer's own (in the IMAGIN.studio dashboard, settings, CDN/API): ask for it, or keep the
   placeholder. Never invent one.
2. Add the car. `make` and `modelFamily` are required. Then add every data point the user's data
   really has: `modelRange`, `modelVariant`, `modelYear`, `powerTrain`, `bodySize`, `transmission`,
   `trim`, `countryCode`. Pass values the way the data has them: the CDN maps spellings (for
   example `vw` to `volkswagen`) and returns the closest match.
3. Leave out what is not known. Never send `default`, `unknown` or a guess; omit the parameter.
   Without `modelYear` the CDN uses the latest model year of that make and model family.
4. Paint, if wanted: send `paintId` (the paint's product code, nothing else) together with
   `paintDescription` (its name, such as `radiant-green`). The description lets IMAGIN.studio
   research a code it does not know yet. Or send `randomPaint=true` for a random colour.
5. View: `angle` (the static angles are numbered 01 to 33, the 360 frames 200 to 231) and
   `zoomType`: `relative` for lists and comparisons (every car the same relative size),
   `fullscreen` for detail pages and heroes, `adaptive` for 360 spinners. `zoomLevel` works only
   with `zoomType=relative`.
6. Output: `width` (rounded up to the next standard CDN size), `fileType` (`webp`, `png` or
   `jpeg`; webp and png are transparent). Optional: `safeMode`, `hideshadow`, `billingTag`.
7. URL-encode each value and join the parameters with `&`.

## Look up current values

These change, so read them from the docs instead of from memory. Call `search_docs` with:

- "CDN data points" for every parameter with its input type and a sample value
- "Selecting Angles static angle descriptions" for the static angles and what each one shows
- "width standard CDN sizes" for the standard widths
- "Selecting a Car Color paintId paintDescription" for paint codes and names
- "zoomType relative adaptive fullscreen" and "zoomLevel" for framing

Give the user the docs page URL that `search_docs` returns with each result.

## Pitfalls

- Use the image straight from the CDN, for example in an `<img>`. Do not download, re-host or cache
  it server-side unless the customer's agreement allows it; browser caching is fine.
- The first request for a new combination creates the image. An unknown car first returns a near
  match or a placeholder, and the same URL updates by itself later. For an image that looks wrong,
  use the `troubleshoot-images` skill.
- A URL in front-end code shows the customer key and the request. To hide them, use the
  `signed-urls` skill.
- Only the request host changes for load spreading: `cdn` by default, `cdn-01` to `cdn-09` to get
  past the browser's limit on simultaneous connections to one host.
- For the values IMAGIN.studio itself uses for makes and models, use the `car-listing` skill.
