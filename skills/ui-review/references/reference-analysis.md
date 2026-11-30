# Reference deconstruction

Load when: starting a reconstruction, revisiting an ambiguous reference detail, or disputing what the reference actually shows.

**Purpose:** turn one image into a structured, evidence-labelled specification. Do not start implementing from a vague impression.

## Evidence labels (mandatory on every recorded detail)

| Label | Meaning | Allowed use |
|---|---|---|
| `[OBSERVED]` | Directly visible in the supplied reference at the available resolution. | May drive implementation. |
| `[MEASURED]` | Derived by a repeatable measurement (pixel sampling, grid overlay, node/computed-style readback on the reference if available). Record the method. | May drive implementation; re-check after capture. |
| `[INFERRED]` | A reasoned guess from conventions or surrounding evidence. | May be used only when no observed value exists; mark YELLOW and confirm visually if possible. |
| `[UNKNOWN]` | Cannot be determined from available material. | Do not invent. Leave unimplemented or implement a neutral placeholder and report it. |

A detail without a label is not evidence. "Looks like Inter" is `[INFERRED]`; "font family reported by `get_font_family_info` / CSS of the source page" is `[MEASURED]`.

## Procedure

If you cannot actually see the image, stop: this whole procedure is BLOCKED. Ask for an accessible reference or a higher-resolution crop. Never reconstruct from a text description alone and call it faithful.

### Step 1 — Establish frame and scale
- Record the reference's pixel width/height (use your image viewer, a local image tool, or file metadata).
- Record any known device context (desktop/tablet/mobile) and whether the capture is full-page or above-the-fold.
- Identify the content column: left/right margins, max content width, centering, and gutter. Estimate margins by comparing repeated section boundaries; label estimates `[MEASURED, method: grid overlay]` or `[INFERRED]` accordingly.
- Note background treatment: flat color, gradient, texture, image, or layered surfaces.

### Step 2 — Six-layer pass

Work through all six layers. Use the worksheet below; do not skip a layer because it "looks simple".

**Layer 1 — Overall composition**
Page structure and section order; header/nav position; content density; whitespace distribution; alignment system; major visual elements; where the eye lands first. Record section boundaries as y-ranges or relative proportions when possible.

**Layer 2 — Design system**
Colors (primary, secondary, background, surface, border, accent), type families, type scale, weights, spacing scale, radii, shadows, borders, icon style, button style, recurring component patterns. Hand off to `design-system-audit.md`.

**Layer 3 — Typography**
Per text role: family, weight, size, line-height, letter-spacing, alignment, wrapping, capitalization, heading proportions, paragraph measure, hierarchy. A correct layout with wrong typography is not a match.

**Layer 4 — Images and visual assets**
Every visible bitmap, illustration, icon, texture and decorative element. For each: purpose, subject, composition, aspect ratio, dimensions, position, crop, object position, lighting, color treatment, radius, type (photo/illustration/icon/texture). Hand off to `asset-matching.md`.

**Layer 5 — Components**
Each nav bar, hero, button, card, form, search field, sidebar, grid, footer, testimonial, gallery, dropdown, modal. Record structure, dimensions, internal spacing, states shown, and relationships to neighbours.

**Layer 6 — Motion and interactions**
Only what the reference *shows* or the user *states*: hover/active/focus states, transitions, scroll behaviour, entrance animations, loading states, dropdowns, navigation, responsive interactions. A static screenshot gives little or no motion evidence — mark it `[UNKNOWN]`, do not invent animations.

### Step 3 — Deconstruction worksheet

Copy and fill (one block per section):

```text
REFERENCE DECONSTRUCTION — <reference file/URL> — viewport: <WxH> — date: <date>
Frame: [label] W=... H=... full-page? ...  Content column: left=... right=... width=...
Token candidates: colors=... type=... spacing=... radii=... shadows=...
Sections in order:
  S1 <name>  y≈...   role=...
  S2 <name>  y≈...   role=...

LAYER 1 Composition:
  - <detail> [OBSERVED|MEASURED(method)|INFERRED|UNKNOWN]
LAYER 2 Design system:
  - <detail> [label]
LAYER 3 Typography:
  - <role>: family=... weight=... size=... leading=... tracking=... align=... [label]
LAYER 4 Assets:
  - <asset>: purpose=... subject=... ratio=... crop=... treatment=... [label]
LAYER 5 Components:
  - <component>: structure=... size=... spacing=... states=... [label]
LAYER 6 Motion:
  - <behaviour>: evidence=... [label | UNKNOWN]
Unknowns to report: ...
```

### Step 4 — Cross-check before implementing
- Re-open the reference and verify your five most consequential claims (layout, nav, hero asset, heading type, spacing rhythm). Correct the worksheet if any claim fails.
- Confirm the section list is complete: no unassigned visible region.
- Convert observed/measured details into a token candidate list. Keep inferred values visibly marked; they become YELLOW items in review.

## Failure behaviour
- Low resolution prevents reading text or measuring spacing → mark those fields `[UNKNOWN]`, request a cropped/high-resolution reference if the detail is consequential, and never present a guessed value as measured.
- The reference is a design file or live page rather than a flat image → prefer its node/computed-style data for `[MEASURED]` values; still verify visually.
- The reference contradicts itself across crops → record the contradiction and ask which crop governs, or use the highest-resolution evidence and label the conflict YELLOW.
