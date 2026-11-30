# Design system and typography audit

Load when: extracting tokens from a reference, auditing type/color/spacing, or resolving a "looks close but feels wrong" mismatch.

## Vocabulary only

Token names below are a working convention (name/value pairs, optional type/description/aliases), not a claim of standards compliance. The Design Tokens Community Group Format 2025.10 document is a preview draft and must not be cited as an authoritative standard. In Paper, prefer the file's existing tokens and Tailwind-style CSS variables; in code, follow the project's conventions.

## Extraction order

1. **Existing tokens first.** Paper: `get_tokens` (and `get_basic_info` for the compact token list); code: inspect theme/CSS custom properties/variables. If a token already exists, use it — do not invent a parallel raw value.
2. **Reference sampling second.** Sample colors and measure spacing from the reference image. Use a local image tool if available; otherwise visual estimation must be labelled `[INFERRED]`.
3. **Candidate set third.** Write a small token candidate table with evidence labels. Only promote a candidate to an implemented token when it is observed/measured or explicitly approved as an inference.

Candidate table format:

```text
role | candidate value | evidence label | source (pixel/node/CSS) | implementation id | verified after capture?
```

## Colour

- Record roles, not just swatches: background, surface, text primary/secondary/muted, border, accent, semantic states, image overlays.
- Sample flat regions away from anti-aliased edges; record coordinates and the sampled hex/rgb. Gradients need at least start/end samples and direction `[MEASURED]` or `[INFERRED]`.
- Contrast check (accessibility guard, not a fidelity substitute): WCAG 2.2 SC 1.4.3 requires ≥4.5:1 for normal text and ≥3:1 for large text (roughly ≥24px, or ≥18.5px bold). Compute from declared foreground/background colours; do not round a computed ratio up to pass. If the reference itself fails contrast, reproduce it but flag the conflict to the user rather than silently "fixing" the design.
- Never "improve" a colour because you prefer it. If the reference uses a muted low-contrast palette, that is the reference.

## Typography

Typography is a primary fidelity axis. For each role (display, h1, h2, body, caption, label, button, nav):

1. **Family.** Paper: `get_font_family_info` before styling text; prefer families already loaded in the file. Code: read computed `font-family`. From a flat image alone, exact family identification is usually `[INFERRED]` — name a candidate and mark YELLOW until visually compared.
2. **Weight and style.** Read the available weights of the family; do not request a weight the family does not have.
3. **Size / line-height / tracking.** Paper convention: px font sizes, px line heights, em letter spacing. Code: read computed CSS. From an image: measure cap height/line spacing relative to known viewport and label the method.
4. **Proportions.** Record heading-to-body ratio, paragraph measure (characters or px width), capitalisation, alignment and wrapping.
5. **Verify in capture.** After implementation, compare the rendered glyph shapes, not just the declared CSS. Wrong fallback font = RED even if the declared family name is correct.

Common failure: "the font size is right but it looks different". Causes to check in order: wrong family/fallback, wrong weight, wrong line-height, wrong letter-spacing, wrong optical size, text rendered inside a transformed/scaled node.

## Spacing, shape and elevation

- Derive a spacing scale from repeated gaps (e.g. 4/8/12/16/24/32/48). Gaps that are nearly equal may be a single token; record the measured values first.
- Record border radii per surface class; shadows (offset, blur, spread, colour/opacity); border widths and colours; icon stroke weight and size.
- Use fixed-width slots for icons/trailing actions in repeated rows so columns align across rows; gap alone does not align lanes of variable-width content. After three or more similar rows, capture and trace vertical alignment lines.

## Components

For each recurring pattern record: anatomy (parts), dimensions, padding/gap, states shown in the reference, and which tokens it consumes. In Paper, prefer `duplicate_nodes` plus `set_text_content`/`update_styles` for repeated instances so token edits propagate consistently; in code, prefer a shared component over duplicated markup.

## Verification and failure behaviour

- After any token change, re-inspect every section that consumes that token (see `quality-gates.md`, regression protection).
- Candidate value cannot be measured → keep `[UNKNOWN]`; use a neutral placeholder and report it. Never state an exact hex, px value or font name you did not obtain from evidence.
- Existing file tokens conflict with the reference → the reference governs this task; record the conflict, use local overrides if needed, and tell the user rather than silently rewriting the file's design system.
- Accessibility clash with visual fidelity → reproduce the reference and surface the conflict; do not make an unrequested accessibility "correction" that breaks fidelity.
