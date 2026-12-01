---
name: email-images
description: Put IMAGIN.studio car images in e-mail campaigns and newsletters so they display the same in every e-mail client. Use when the user builds HTML e-mail, a newsletter template or a marketing automation flow with IMAGIN.studio images.
---

# Car images in e-mail

## Steps

1. Build the image URL first with the `getimage-url` skill (or `search_docs` for the getImage
   parameters). Everything below is only what e-mail adds.
2. Append `&filetype=jpg`. E-mail clients render images differently, and some do not show webp or
   transparent png; jpg displays in all of them.
3. Use the full absolute URL (`https://cdn.imagin.studio/getImage?...`) as the `src` of a plain
   `<img>` tag. Set a `width` parameter close to the size the template shows, and the same width as
   an attribute on the tag.
4. Give every image an `alt` text naming the car, for clients that block images by default.

## Look up in the docs

Call `search_docs` with:

- "embedding in your e-mail campaigns" for the e-mail guide
- "fileType" and "width standard CDN sizes" for the output parameters

## Pitfalls

- Link the image from the CDN; do not attach it or copy it to the e-mail platform's own image
  storage. The images stay IMAGIN.studio's property and are licensed per request from the CDN.
- A car the CDN does not know yet first shows a near match or a placeholder. Request each new
  combination once before the campaign goes out, and check it with the `troubleshoot-images` skill.
