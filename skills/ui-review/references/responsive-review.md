# Responsive and multi-viewport review

Load when: the reference or the user's requirements provide evidence about more than one viewport, or layout across screen sizes is part of the acceptance criteria.

## Rule: never invent responsive requirements

A single desktop screenshot says nothing authoritative about tablet or mobile. If no reference or requirement exists for a viewport:
- do not fabricate a breakpoint layout and call it faithful;
- do not mark that viewport GREEN against a reference that does not exist;
- record it as `[UNKNOWN]` / YELLOW (or N/A) and tell the user what evidence is needed.

If the user supplies multiple reference images, treat each as a separate source of truth at its own viewport. Differences between them are evidence of intended responsive behaviour.

## Step 1 — Identify required viewports

Sources, in order: user's explicit requirements → multiple reference captures → project breakpoints/design tokens → `[INFERRED]` from the design's obvious device context (label it and confirm with the user if consequential).

Record a matrix:

```text
viewport | width x height | reference evidence? | source | required? | status
desktop  | 1440x900       | ref-desktop.png     | user   | yes       | GREEN
tablet   | 768x1024       | none                | —      | no        | N/A (no evidence)
mobile   | 390x844        | ref-mobile.png      | user   | yes       | RED
```

## Step 2 — Review each evidenced viewport independently

Run the full section engine and quality gate for each viewport. Pay particular attention to:
- content column and margins at that width;
- navigation collapse/expansion and its trigger;
- reflow, ordering and wrapping of grids/cards;
- image crop/aspect changes and object position;
- type scale changes and line-length limits;
- spacing scale changes;
- hidden/revealed elements and interaction differences.

## Step 3 — Capture parity

Match reference viewport, zoom, device scale factor and scroll position. In a browser use viewport emulation rather than resizing a desktop render arbitrarily; in Paper use separate artboards per device (default reference sizes: desktop 1440×900, tablet 768×1024, mobile 390×844 with a proper status bar per the Paper guide). Set artboards to `height: "fit-content"` when content clips rather than guessing fixed heights.

## Step 4 — Cross-viewport coherence

After per-viewport approval, inspect all approved captures together: does the design language (type family, colour roles, corner style, icon style, asset treatment, component anatomy) remain consistent? A mobile layout can differ structurally while still being the same design system.

## Step 5 — Regression across viewports

A fix at one width can break another. After any shared-token/component/layout change, recheck every approved viewport whose components or tokens changed (see `quality-gates.md`). Old GREEN verdicts do not carry over.

## Failure behaviour
- No capture capability at a required viewport → that viewport is BLOCKED, not passed.
- Reference at only one viewport but user demands mobile approval → ask for a mobile reference or explicit permission to infer; if they grant inference, label every mobile decision `[INFERRED]` and never claim it matches a reference.
- Breakpoint conflicts between references → record both and ask which governs, rather than averaging them.
