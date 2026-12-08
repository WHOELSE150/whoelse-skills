# Reference authority, measurements, and asset recovery

## Build a reference map

Record the source path or URL, date or revision if known, raster dimensions, intended CSS viewport, device pixel ratio if known, scroll/state, and any cropping or resizing. Use multiple supplied captures for different viewports or states only when they represent the same version or the user asked for variants. A filename or color-scheme label does not establish what's in the image. Confirm with landmarks: nav labels, hero copy, section order, artwork and footer.

For a full-width, uniformly scaled screenshot, `scale = CSS viewport width / raster width`. Multiply raster offsets and dimensions by that scale to estimate CSS geometry. Do not apply that formula to cropped or stitched captures without known bounds or anchors. If scale is uncertain, try to resolve it against a known viewport/source; retain relative anchors and mark CSS values inferred if it remains unknown. Keep CSS viewport, page scroll height, content rail, interior panels, and Paper artboard dimensions separate.

List all sections in order before implementation. For each section capture its start/end, rail and inner columns, a few stable anchors, line breaks and type hierarchy, components and visible states, and the image/texture geometry. Inspect the whole page for rhythm, then use native-size crops to study small copy, rules, shadows, overlaid gradients, and clipping. Keep vertical estimates per section rather than letting small offsets accumulate. Responsive behavior without a matching reference is an implementation inference; test it and label it accordingly.

| Label | What qualifies |
| --- | --- |
| **Observed** | Directly visible in a named image/frame or inspected in source known to match the reference. Record which. |
| **Measured** | Coordinates, CSS or timing derived from a defined method/source. Record units, viewport/state and method. Sampled raster colors are painted pixels, potentially composited or compressed. |
| **Inferred** | A defensible substitute, approximation, or responsive decision. Record why it was chosen. |
| **Unknown** | The material doesn't resolve it: e.g. unreadable chart data, hidden interaction, exact phase, or unsupported viewport. |

Create semantic token candidates from repeated roles (canvas, surface, text, muted, actions, type, layout, spacing, radius, elevation). Keep true one-off offsets with their section. Verify candidate values against the matching DOM/source where possible; a swatch extracted from a raster is a starting point rather than proof of its CSS value.

## Recover original assets first

1. Inventory fonts and actual weights, images, textures, logos, icons, portraits, vectors, diagrams, posters, video, and any assets required for motion. For each retain `section/use | original URL/path + revision | local path or Paper fill | dimensions and crop | permission/provenance | status`. Mark each retained asset as original, redrawn, generated, or missing.
2. Search supplied files, the matching page's HTML/source and CSS, and versioned archives/repository history. Find the reference build by checking distinctive text, section order, and visible assets. Search history by unique copy or component path (for example `git log -S 'distinctive heading' -- path/to/component` and `git show REVISION:path/to/file` in an available checkout). Inspect `srcset`/`currentSrc`, CSS `url()` and `@font-face`, SVGs, static public directories, and lazy imports. Treat today's live DOM and unrelated revisions as leads. Read the relevant source before reusing it; avoid running an entire archived app or embedding its trackers, credentials, or live business calls.
3. Localize approved files where practical and keep original format, aspect ratio, transparency, color, and sufficient resolution. Set dimensions, crop position, rounding, and blending from evidence. Check decoded images, correct font weights and glyphs, and SVG paths/strokes in the rendered context; a valid file or URL alone doesn't prove a match. Keep editable text and meaningful vector/UI structure separate from raster fills.
4. If the original is missing, rebuild simple icons/diagrams or reconstruct the texture from visible details. For a complex photographic or decorative asset, generate only the missing piece if authorized and useful. Specify crop, composition, scale, material, light direction, grain and negative space; compare the candidate at placement size. Keep it only if it improves the match. Record the approximation or use a correctly sized, labeled placeholder. Do not generate text, UI chrome, or complete screen screenshots as a substitute for implementation.

## Worked example: the archived Polar homepage

The [full capture](https://img.emblematic.dev/shots/polar.sh/full-light.webp) was 720×7018 and represented a 1440×14036 CSS-pixel desktop page. The [archive and section crops](https://emblematic.dev/sites/polar.sh) helped identify the version. Measure the 1280px outer rail separately from the narrower dashboard windows; the Paper artboard was 1728px wide to add gutters while keeping the 1280px rail. For review this means matching internal anchors rather than stretching Paper to browser width.

The [historical Landing tree](https://github.com/polarsource/polar/tree/5ec861a74459341fed7574a89eae4552f9b4e15a/clients/apps/web/src/components/Landing) supplied layout, Flow imagery and motion cues; a [revision with the Startup Program section](https://github.com/polarsource/polar/blob/a52d12e0b7e435335adf67a794d0bf6be156b5d3/clients/apps/web/src/components/Landing/LandingPage.tsx) helped recover that chapter. Original Field Guide SVGs, fonts and portraits were recovered where possible. PP Neue Montreal was used in the browser; Inter was disclosed as the Paper substitute.

The editable homepage and 39-token specimen system were reviewed in Paper before the standalone preview was built. In the browser, metering, credit drawdown and terminal demos ran on local data; the shader artwork and closing letter rings retained static fallbacks. A 700ms hero entrance and a 13s credit-cycle duration could be grounded in source; some chart values and visible animation phases stayed approximate, because the still could not resolve them. Those values are specific to Polar, not defaults for another reference.
