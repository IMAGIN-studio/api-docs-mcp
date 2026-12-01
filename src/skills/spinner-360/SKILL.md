---
name: spinner-360
description: Build an interactive 360° car spinner from IMAGIN.studio images, with the 32 rotation frames, the right zoom type and a slider or drag control. Use when the user wants a rotating or draggable car view on a page or in an app.
---

# 360° spinner

## Steps

1. Build the image URL first with the `getimage-url` skill (or `search_docs` for the getImage
   parameters), without an `angle`. Everything below is only what the spinner adds.
2. Use `zoomType=adaptive`, the default for the 360 frames: it keeps the car the same size in
   every frame, so the rotation does not jump. Do not set `zoomLevel`.
3. Request the frames `angle=200` to `angle=231`: 32 images. Only `angle` differs between them;
   car, paint, `width` and every other parameter stay identical.
4. Load all frames up front, stack them in one container and show one at a time. Map a range slider
   (0 to 31) or a horizontal drag to the frame index. The docs' example walks the angle list in
   reverse order, so check the direction of rotation against your control.
5. Choose one `width` for the container; all 32 images load, so do not request a larger size than
   the spinner shows.

## Look up in the docs

Call `search_docs` with:

- "360° example" for the complete HTML, CSS and JavaScript example
- "zoomType adaptive 360" for the framing rule
- "Selecting Angles" for the full list of angles

## Pitfalls

- Mixing frames with different parameters (another width or paint) makes the spinner flicker.
- A car or paint the CDN does not know yet returns a near match or placeholder in every frame;
  check one frame with the `troubleshoot-images` skill before building on it.
