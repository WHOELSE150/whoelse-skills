# Section-by-section review engine

Load when: reviewing any part of an implementation against a reference. This is the core procedure — follow it for every section, not just once for the whole page.

## Preconditions

- A visible reference and an accessible implementation (Paper artboard, rendered page or equivalent).
- A section list from `reference-analysis.md`.
- Evidence ledger open (see `SKILL.md` §3).
- Capture method confirmed: Paper `get_screenshot`, browser screenshot, or other real render. If capture is unavailable, section review is BLOCKED — report it; do not substitute code reading for visual inspection.

## The nine steps

### Step 1 — Revisit the reference
Open the reference image again and look **only** at the section under review. Do not rely on the earlier analysis or memory. Re-read the section's entries in the deconstruction worksheet; correct them if the image disagrees with your notes.

*Completion evidence:* reference section re-examined and worksheet rows confirmed or corrected. *Failure:* if the reference crop is unreadable, mark YELLOW for details that depend on it and ask for a crop.

### Step 2 — Inspect the implementation
Capture the **same section** from the implementation at the same viewport width/height and scale as the reference where possible.
- Paper: `get_screenshot` on the section node (scale 1 for layout, scale 2 for small text/fine detail); use `get_node_info` for bounds and `get_computed_styles` for exact values. Do not capture before generated images settle — poll `get_node_info.imageGeneration.status` until `ready` or `error`.
- Browser: use the automation CLI's element screenshot for a section, full-page screenshot for the whole page, and DOM/computed CSS reads for exact values. Match viewport, zoom, scroll position and hover state; move the pointer somewhere neutral before capture.

*Completion evidence:* a real capture path/data with dimensions and viewport recorded. *Failure:* dimension mismatch or capture failure → fix capture first; never compare mismatched frames and report a verdict.

### Step 3 — Compare
Put the two captures side by side at equal display size. Examine, in order:
1. Structure and section order (is the same thing present?)
2. Position and bounds (x/y/size relative to the frame)
3. Images (subject, crop, ratio, placement, lighting)
4. Typography (family, weight, size, line-height, tracking, hierarchy)
5. Spacing and alignment (gaps, shared lanes, grouping rhythm)
6. Colour and surfaces (background, text, borders, overlays)
7. Components (shape, states, internal anatomy)
8. Borders, shadows, radii and other small details
9. Interactions/animations where the reference provides evidence

If both images are available at matching dimensions, run `references/screenshot-diff.md` to get numeric hotspots; use the numbers to *locate* problems, then inspect visually to name them. A metric never decides GREEN by itself.

### Step 4 — Mismatch report
Write one block per discovered problem. Copy this template:

```text
MISMATCH <id> — section <name>
- What is wrong: <observable fact, not opinion>
- Where: <coordinates / node or element / layer name>
- Reference shows: <OBSERVED/MEASURED value + evidence source>
- Implementation shows: <MEASURED value + evidence source>
- Why it matters visually: <specific consequence: hierarchy broken, lane misaligned, etc.>
- Appropriate correction: <smallest change that addresses the cause>
- Verification: <exact capture/check that will prove it fixed>
- Priority: <1..8 per the list below>
- Status: RED | YELLOW
```

If you cannot state the reference value, mark `[UNKNOWN]` and YELLOW instead of inventing one.

### Step 5 — Prioritize
Fix in this order; deviate only when evidence shows another issue is more fundamental:
1. Structural/layout errors (missing, reordered or duplicated structure)
2. Major positioning and sizing errors
3. Incorrect or missing images
4. Typography errors
5. Spacing and alignment errors
6. Colours and surface styling
7. Borders, shadows and small visual details
8. Motion and interaction differences

### Step 6 — Implement targeted fixes
- Change only what the mismatch report calls for. Do not touch sections that already match.
- Do not introduce new components, tokens or decorative language without a documented reason.
- Paper: prefer `update_styles`, `set_text_content`, `move_nodes`, `duplicate_nodes` and existing tokens over deleting and rewriting a node; keep node IDs stable when possible. Write small, one visual group per call.
- Before destructive edits, verify the target with `get_node_info` (Paper) or DOM inspection; confirm with the user if the change could discard their work.
- After image generation changes, wait for generation to settle before evaluating (see `asset-matching.md`).

### Step 7 — Capture again
Take a fresh capture of the same section at the same viewport/scale. Re-run numeric comparison if used in step 3. Keep before/after captures in the evidence ledger.

### Step 8 — Review again
Compare the new capture to the original reference. For each mismatch: resolved, partially resolved, or new regression. If new problems appeared, write new mismatch blocks. Loop steps 4–8 until no RED remains or you hit a documented blocker.

### Step 9 — Quality gate
Apply the 12-item checklist in `SKILL.md` §5 and the rubric in `quality-gates.md`. Mark GREEN only if every item is evidenced from the latest capture. Mark YELLOW when evidence is insufficient; never convert YELLOW to GREEN by assertion.

## Review cadence

- Paper: `get_screenshot` after each meaningful group of changes and at each checkpoint; write a one-line verdict covering spacing, typography, contrast, alignment and artboard fit. If content clips, set artboard `height: "fit-content"` rather than guessing a fixed height. Do not delete the whole piece to fix a local issue.
- Browser: capture after page-changing actions settle; avoid hover artefacts and volatile content.

## Failure behaviour
- Capture shows a different section than intended → locate the correct node/selector and recapture; do not review the wrong element.
- Fix causes a previously approved section to change → go to regression protection in `quality-gates.md`, reopen that section, and do not keep its old GREEN.
- Error or tool failure mid-cycle → record exact error in the ledger, try a documented fallback, and mark affected checks BLOCKED rather than passed.
- You feel the section is "good enough" but cannot verify an item → YELLOW, not GREEN. Accuracy is never traded for progress.
