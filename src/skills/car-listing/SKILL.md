---
name: car-listing
description: Explore the IMAGIN.studio vehicle catalogue with getCarListing, step by step from makes to model families to ranges and variants, to build selection menus or match the user's own vehicle data to IMAGIN.studio's values. Use when the user needs a make or model picker, or wants to check which cars and spellings IMAGIN.studio knows.
---

# Explore the catalogue with getCarListing

`getCarListing` answers one level at a time: each request returns the next layer of data points
under the ones you send.

## Steps

1. `getCarListing?customer={customer-key}` returns the makes.
2. Add `make=bmw`: it returns the model families of that make.
3. Add `modelFamily=3-series`: it returns the next layer (model ranges, variants and so on).
4. Each response is a JSON object with one key, the parameter it lists, and an array of values:
   `{"make": ["audi", "bmw", ...]}`. Read the key to know which parameter the values are for.
5. Use the values as they come back in the `getImage` request (see the `getimage-url` skill).

## Typical uses

- Cascading dropdowns: each choice adds one parameter and loads the next list.
- Checking the user's own data: compare their make and model names with IMAGIN.studio's values to
  see why a car matches badly.
- Back-office tools and inventory widgets that need the valid parameter values.

## Look up in the docs

Call `search_docs` with:

- "getCarListing filtering logic" for the levels and the response format
- "CDN data points" for what each parameter means

## Pitfalls

- The catalogue is for integrating images, not a vehicle data source: do not harvest or
  redistribute it.
- Your own data does not have to use these values: the CDN maps other spellings to the closest
  match. The listing shows what matches exactly.
- This service API shows up in usage reports but is not charged.
