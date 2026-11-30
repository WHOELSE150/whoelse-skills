# Image intelligence and asset matching

Load when: the reference contains images, illustrations, icons or textures — especially when a section "looks generic" and you suspect the asset is the cause.

Images often decide whether a recreation looks authentic. A structurally perfect hero with the wrong photograph still fails.

## 1. Inventory every asset

Create a table before implementing:

```text
asset id | section | type (photo/illustration/icon/texture/decorative) | purpose | subject | aspect ratio | crop/object position | lighting/colour treatment | radius | source: ORIGINAL FOUND? | evidence label
```

For each asset ask: is it essential to the design's identity, or decorative? Essential assets get real matching work; decorative ones may be approximated with documented shapes/fills.

## 2. Search before creating

Search order (stop at the first acceptable source):
1. Supplied project assets and files referenced by the user.
2. Assets already inside the target design/codebase (Paper: `list_resources`, `find_nodes`, `get_fill_image`; code: asset folders).
3. The reference itself, if a crop can legitimately be reused (check with the user about rights before reusing source imagery).
4. Generated replacement — only when no suitable original exists **and** generation is authorized.

Do not insert arbitrary stock photography, abstract gradients or placeholder images into a finished interface. A generic image is a RED mismatch, not a neutral stand-in.

## 3. Generation workflow (costed action)

Paper's `paper-gen://` and the harness `generate_image` tool spend the user's generation allowance. Proceed only when the user explicitly asked for image generation (the user's example prompt does: "Use image generation ... when necessary"). Still confirm scope and count before a batch, and never author more than a small deliberate set per call.

Prompt construction — describe the *reference asset*, not a mood you prefer:
- subject and count of subjects; composition and camera angle; aspect ratio matching the reference slot; crop/negative space; lighting direction and quality; colour treatment (saturated/muted/duotone); style (photograph, 3D render, line illustration, texture); background treatment; what must NOT appear (logos, text, extra people).
- If the reference image can be passed as a reference node/image, prefer image-to-image generation so composition and treatment carry over. In Paper, use a `paper-gen://` image-to-image model with `reference_nodes` pointing at the reference node; text-to-image models ignore references.
- Generate variants deliberately; inspect each before selecting. Do not generate "just because the tool exists".

Paper specifics: read `get_guide({topic:"image-generation"})` first; generation is asynchronous — poll `get_node_info` until `imageGeneration.status` is `ready`/`error`, then inspect with `get_screenshot` or `get_fill_image`. Early captures may show placeholders. To iterate, create a new generated node using the original as a reference — do not repeatedly overwrite the same node.

## 4. Verify placement and cropping

After insertion, compare against the reference section:
- subject position and scale within the frame; object-position/crop; aspect ratio and distortion; border radius; overlay/tint; shadow; pixel density/sharpness at display size.
- In Paper, check `get_node_info` bounds and `get_computed_styles` for object-fit/radius; in the browser, check computed styles and element screenshot.
- A correct asset with the wrong crop is still RED. Record both in the mismatch report.

## 5. Icons and vectors

Prefer real SVG icons with consistent stroke weight, corner style and optical size over emoji or mismatched icon families. Paper: SVG models can generate editable icons via `paper-gen://` in `<img>` (not background-image) when generation is authorized; otherwise use existing vector assets. Verify alignment by tracing vertical lanes across repeated rows.

## Failure behaviour
- Rights unclear for reusing a reference crop → ask the user; do not assume redistribution rights.
- No suitable asset and generation not authorized → build a clearly documented neutral stand-in, mark the section YELLOW/RED for asset fidelity, and tell the user exactly what is missing.
- Generated image is wrong subject/style → write a mismatch block, refine the prompt from observed differences, regenerate a *new* variant with reference linkage where possible; never silently accept it.
- Generation fails or tool unavailable → report the failure and residual uncertainty; do not claim the asset matches.
