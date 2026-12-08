# Building a poster in Figma (MCP)

Patterns that worked, and the traps that cost time, from building posters through `use_figma`. Load the Figma skills the MCP server requires (figma-use, and figma-generate-design for composed views) before the first call.

## Setup

- New file: `whoami` for the plan key, `create_new_file`, then `create_session`; pass the session id to every later call.
- Check fonts first with `figma.listAvailableFontsAsync()`; Arial is often missing (use Arimo, metric-compatible). Load every font style before touching text.
- Keep the previous version beside the new one while the user compares (x offset ≈ width + 200), then delete the old one when they choose.

## Structure

- Poster frame: `figma.createAutoLayout('VERTICAL')`, `resize(W, H)` at 1 px = 1 pt, then `primaryAxisSizingMode = 'FIXED'`, `counterAxisSizingMode = 'FIXED'`, `clipsContent = true`.
- Bands (header, body, footer) as auto-layout children with `layoutSizingHorizontal = 'FILL'`; give the body `layoutGrow = 1` so the footer stays at the bottom.
- Hero illustration: a plain frame (not auto-layout) with absolutely positioned children; floor, furniture and callouts in coordinates you compute, so leader lines can be drawn to known anchors.
- Leader lines and zoom cones: one `createNodeFromSvg` overlay the size of the hero frame, holding every line and end dot. Rebuild it whenever a callout moves instead of editing paths.
- Icons: `createNodeFromSvg` from Lucide-style paths with explicit width/height; never rebuild icons from rotated rectangles.
- Charts: draw on a fixed scale (e.g. 4.2 px per ms) inside a plain frame so a reference line means the same for every bar; label values at the bar ends; no legend for one series.

## Measure, do not guess

After each structural change return the numbers and take one screenshot:

```js
const need = page.children.reduce((s, n) => s + n.height, 0)
  + page.itemSpacing * (page.children.length - 1) + page.paddingTop + page.paddingBottom;
return { avail: page.height, need };   // need must be <= avail, or content is clipped
```

Also return the y-range of each callout to catch two that crowd each other, and look at the screenshot for collisions the numbers cannot see (labels over bars, lines through text).

## Images and logos

- `upload_assets` with `nodeIds` places an image into an existing frame; POST the file with `curl -F "file=@x.png;type=image/png" <url>`. Upload URLs expire after about 10 minutes: request a fresh one if the POST says "expired", do not retry the old one.
- The upload returns an `imageHash`; reuse it in later scripts as `{type:'IMAGE', imageHash, scaleMode:'FILL'|'FIT'}` instead of uploading again.
- Logos: make the background transparent first (e.g. Pillow: alpha from distance to white, crop to the content box, un-premultiply edge pixels), then place with `FIT` straight on a light area.
- When a screenshot predates a branding change, cover the old element with a rectangle holding a white fill plus the new image; if the screenshot frame is later resized with `FILL`, recompute the cover position from the crop ((image height × scale − frame height) / 2).

## Traps

- `resize()` sets both sizing modes to FIXED. A column or card resized for width keeps that height and silently clips its content: set `layoutSizingVertical = 'HUG'` afterwards.
- Text that must wrap needs `textAutoResize = 'HEIGHT'` and a width before `layoutSizingHorizontal = 'FILL'`.
- Auto-layout children can end up reordered between calls; return `children.map(n => [n.name, n.y])` before indexing by position, and fix order with `insertChild(index, node)`.
- A failed script is rolled back; read the canvas before retrying if unsure.
- Inline gaps (gap-fill text) cannot wrap inside a box; keep fragments short or the line breaks look ragged.
- Removing or re-adding nodes in a header can drop siblings you did not touch; re-check every required item (logos, partner label) in the final screenshot.
