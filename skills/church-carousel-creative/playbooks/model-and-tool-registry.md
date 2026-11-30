# Model and Tool Registry

## Objective

Discover what the agent can actually use in its current runtime. Do not invent tools or capabilities.

## Discovery checklist

Inspect available tools, connectors, project dependencies, MCP servers, local CLIs, design SDKs and existing TypeScript functions. Classify available capabilities:

- browser/search/open/click/find;
- page or asset research and image search;
- image generation;
- image editing/inpainting/outpainting;
- vision/image inspection;
- file read/write and image conversion;
- TypeScript execution/build/test;
- design application or vector/canvas renderer;
- export to PNG/JPEG/WebP/PDF;
- persistent skill installation.

For each image model record:

| Field | Record |
|---|---|
| Provider/model | Exact returned name or ID |
| Invocation | Actual tool/SDK/function name |
| Input schema | Prompt, reference image, dimensions, seed, etc. |
| Output | URL, file, bytes, asset ID, etc. |
| Strengths | Only verified capabilities |
| Weaknesses | Observed/known limits |
| Reference support | None / image reference / multiple references |
| Editing | None / edit / mask / inpaint / outpaint |
| Aspect ratios | Supported values or unknown |
| Text rendering | Verified quality or unknown |
| Character consistency | Verified capability or unknown |
| Limits | Prompt length, size, request limits, etc. |
| Notes | Cost, latency and reliability where known |

Store the registry in the project if persistence is available. Date each discovery. Re-check when a tool fails, a provider changes, or the user adds models.

## Routing rules

Select a model per asset, not once per carousel. Match the task to verified strengths:

- photorealistic people and settings;
- cinematic/editorial stills;
- illustration or conceptual art;
- accurate reference following;
- consistent recurring character;
- image editing and repair;
- text-in-image only when truly required.

Do not route based on model popularity or name alone. If there is no evaluation data, run a small controlled test using the same brief and compare outputs. Prefer the best accepted result, not the model with the most elaborate marketing description.

## Low-capability model adapter

A weaker image model should receive a compact, concrete instruction. The directing model must do the reasoning before the call.

Recommended prompt order:
1. Main subject and number of people/objects.
2. Action or pose.
3. Setting.
4. Camera framing and subject placement.
5. Lighting and mood.
6. Colour treatment.
7. Aspect ratio/crop.
8. Essential exclusions: no text, no logo, no watermark, no collage.

Avoid abstract multi-paragraph strategy, complex nested instructions, multiple competing art styles, and details irrelevant to the specific image. Do not assume the model understands advanced negative-prompt syntax; use plain language if supported.

## Capability fallbacks

- No browser: use provided sources and clearly label research limitations.
- No image search: develop art direction from text references and generated assets; don't pretend to have scraped images.
- No image generation: provide production-ready prompts and continue with available design assets, while stating generation was unavailable.
- No image editing: regenerate the asset or make the correction in the design tool.
- No vision model: inspect outputs manually when possible; otherwise mark visual QA as incomplete.
- No design renderer: create an editable SVG/HTML/Canvas/React/TypeScript project only if the runtime supports it; otherwise deliver a slide plan and assets rather than claiming final exports.
- No persistent skill directory: retain the package in the project and load it on demand.
