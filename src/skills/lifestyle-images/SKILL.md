---
name: lifestyle-images
description: Place an IMAGIN.studio car in a lifestyle scene (a street, a hall, a landscape) for banners, heroes and social posts, with the scene, angle, aspect ratio and car position. Use when the user wants a car in a real-world setting instead of a plain studio background.
---

# Lifestyle images

## Steps

1. Build the studio image URL first with the `getimage-url` skill (or `search_docs` for the
   getImage parameters). A lifestyle image is that request plus a scene.
2. Add `surrounding`, which is required: the scene ID, such as `sur33`. Look up the current list of
   scenes; the library grows.
3. Optional fine-tuning:
   - `angle`: the camera position within the scene. Each scene offers up to 13 angles.
   - `aspectRatio`: `16:10` (widescreen), `10:16` (vertical mobile), `2:1` (panoramic) or `32:9`
     (ultra-wide), matched to where the image is shown.
   - `wideScreenPosition`: `none` (centred), `left` or `right`, to leave room for text or buttons.
   - `zoomType=fullscreen`: crops the scene so the car fills most of the image.
4. Pick a `width` for the display size.

## Look up in the docs

Call `search_docs` with:

- "lifestyle surroundings" for the scene list and what each scene looks like
- "lifestyle aspectRatio wideScreenPosition" for the parameter table and the example request

## Pitfalls

- A combination of car, paint, angle and scene that was never requested is created on the first
  request. Until it is ready the CDN returns the car in the default scene, `sur34` (White Hall), so
  a white hall where you asked for a street is not an error: the requested scene follows.
- `viewPoint` and `overlayArea` are the old names of `angle` and `wideScreenPosition`; use the new
  ones in new code.
