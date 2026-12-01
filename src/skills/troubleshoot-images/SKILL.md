---
name: troubleshoot-images
description: Find out why an IMAGIN.studio image is not the expected car, paint, trim or scene, by reading the CDN response headers and the documented creation times. Use when an image shows a placeholder, a grey car, a different model or trim, a white hall instead of a scene, or loads slowly.
---

# Troubleshoot an unexpected image

Most unexpected images are not errors: the CDN always returns an image, then creates the exact one
and serves it at the same URL later.

## Steps

1. Read the response headers of the image request (a `HEAD` request is enough; the CDN exposes all
   headers to browser JavaScript through CORS):
   - `x-imaginstudio-request-found`: true when the request was satisfied entirely.
   - `x-imaginstudio-request-resolved`: true when the CDN matched the request to a vehicle (near
     match). False means it could not identify the car from the data sent.
   - `x-imaginstudio-performed-matches`: a JSON object with the parameters and values the CDN
     substituted. It shows exactly what differs from the request.
2. Match what you see with the documented situations, and their creation times, in the getImage
   behaviour and timing table. In short: car data the CDN does not understand yet starts data
   training; a model IMAGIN.studio has not produced returns a generic car shape until it is built;
   a missing trim returns the model with another rim or bumper; an unknown paint returns the car in
   light grey metallic until the paint is made; a new scene returns the default `sur34` scene.
3. Check the request data:
   - no `default`, `unknown` or guessed values (omit them);
   - `paintId` holds only the paint code, sent with its `paintDescription`;
   - make and model names: compare with IMAGIN.studio's values (see the `car-listing` skill).
4. Fix the data if it was wrong. Otherwise wait: the same URL updates by itself, no code change.

## Look up in the docs

Call `search_docs` with:

- "CDN return header behavior" for the headers and a JavaScript example that reads them
- "getImage API behavior and timing" for the situations and their creation times
- "incorrect image", "unknown data points" and "coverage of older cars" for the FAQ answers

## Pitfalls

- Coverage focuses on modern vehicles, from 2017 on; much older models may stay a placeholder.
- The CDN reconsiders a cached image after 7 days, so a better match can appear later still.
- Requesting a missing car or paint is what puts it in production: the more often it is requested,
  the higher its priority.
