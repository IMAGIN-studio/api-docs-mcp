---
name: paint-swatches
description: Build a colour picker for IMAGIN.studio car images, with getPaints for the paints that exist and getPaintSwatches for the colour values of the tiles. Use when the user wants paint options, colour tiles or swatches next to a car image.
---

# Paint options and colour swatches

Two service APIs, used together with `getImage`:

- `getPaints`: which paints exist for a make, or for a specific car.
- `getPaintSwatches`: the colour values to draw a tile for given paint codes.

## Steps

1. List the paints. For a make: `getPaints?customer={customer-key}&target=make&make=bmw`. For a
   specific car: `target=car` with `make`, `modelFamily` and any of `modelRange`, `modelVariant`,
   `bodySize`, `modelYear`, `trim`, `powerTrain`; add `paintIds` to filter to up to 10 codes.
2. Get the swatch colours: `getPaintSwatches?customer={customer-key}&make=bmw&paints=376,475`.
   Always send `make` (the same code can mean another paint at another brand), and `modelFamily`
   when known. The response holds per paint its description and colour values, including the
   primary, secondary and tertiary spray cans for multi-tone paints.
3. Draw a tile per paint from those colour values, labelled with the description.
4. On a click, request the car image with that paint: `paintId` and `paintDescription` together
   (see the `getimage-url` skill).

## Look up in the docs

Call `search_docs` with:

- "getPaints target make car" for the request forms and the response
- "getPaintSwatches response fields" for the JSON fields
- "paint data and API behavior" for why paint availability differs per car and market

## Pitfalls

- Call these APIs from the front end at runtime. The returned paint data is licensed to the end
  user for that session; it is not a paint database to store or redistribute.
- A paint can exist in some markets and not others, be known by several codes, or not be known on
  the CDN yet. A paint the CDN has not produced for this car first renders in light grey metallic,
  and the real paint follows (see the `troubleshoot-images` skill).
- These service APIs show up in usage reports but are not charged.
