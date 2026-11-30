# Quality gates, scoring, regression and final QA

Load when: approving any section, scoring fidelity, handling a fix that may affect other work, or doing final full-page QA.

## Status semantics

| Status | Meaning | Rule |
|---|---|---|
| GREEN | Verified and approved from evidence | Every applicable checklist item has an evidence row from the **latest** capture after the **last** change. Attempting a fix is not verification. |
| RED | A mismatch remains | At least one significant observed mismatch is unresolved. Loop the section engine. |
| YELLOW | Insufficient evidence | A detail could not be observed/measured, or a tool was unavailable. Do not guess; report it. YELLOW is not a pass. |

A major visible mismatch forces RED/less-than-target score regardless of the average. Never advance while an item is RED unless the user explicitly accepts a documented waiver naming the finding, reason and residual risk.

## Section gate checklist

Copy this for every section and tick only with evidence:

- [ ] Reference studied again for this section
- [ ] Structure matches
- [ ] Positioning matches
- [ ] Dimensions match
- [ ] Typography matches
- [ ] Spacing matches
- [ ] Colors match
- [ ] Images and cropping match
- [ ] Components match
- [ ] Interactions and animations verified where applicable (else marked N/A with evidence)
- [ ] Final screenshot inspected after the last change
- [ ] No known significant visual mismatches remain

## 9/10 fidelity rubric

Score each axis 0–10 from observed evidence, then weight:

| Axis | Weight | Evidence required |
|---|---|---|
| Structural fidelity | 20% | Section/order/component presence from both captures |
| Layout fidelity (position, size) | 20% | Bounds/computed values or grid comparison |
| Typography fidelity | 15% | Rendered glyphs, sizes, weights, leading, tracking |
| Spacing and alignment | 15% | Measured gaps and shared lanes |
| Colour fidelity | 10% | Sampled colours/surfaces |
| Asset fidelity | 10% | Asset subject, crop, treatment, placement |
| Motion/interaction fidelity | 10% | Only where reference/user provides evidence; otherwise mark N/A and redistribute weight across the other axes, stating that you did so |

Rules:
- Target ≥9/10 per section. Round only after computing; state the weighted result and the decisive observed facts.
- **Veto:** any major visible mismatch caps the section at RED / below target even if the weighted average is high.
- 10/10 only when no meaningful observable discrepancy remains at the evaluated viewport and all axes have evidence.
- If an axis cannot be reliably scored, report the section score as **unverified** (YELLOW) rather than inventing a number.
- Compare the same viewport/scale; do not mix a mobile capture with a desktop reference.

## Regression protection

A fix can break approved work. After **every** significant change (especially shared tokens, component styles, artboard sizing, global CSS or layout mode):

1. List what the change touched: nodes/components, tokens, styles, layout mode, responsive rules.
2. Reinspect the directly affected section first.
3. Re-open previously GREEN sections that consume any touched token/component/style — their approval is no longer valid until re-verified.
4. Capture and compare those sections again; update their evidence rows. If anything drifted, write a new mismatch block and loop the section engine.
5. In Paper, verify with `get_computed_styles`, `get_tree_summary` and screenshots of the affected artboards; in code, re-render at the same viewports.

GREEN is a state, not a permanent label. Do not reuse an old screenshot as proof after a shared change.

## Final full-page QA (mandatory)

Run only after all sections pass, then again after the last regression fix. Inspect the *whole* page from a fresh capture:

- [ ] Sections connect naturally; no jumpy joins or overlapping content
- [ ] Spacing rhythm consistent across sections
- [ ] Typography consistent across sections (same roles, sizes, leading)
- [ ] Backgrounds/surfaces transition as the reference does
- [ ] Images feel visually coherent (style, treatment, crop language)
- [ ] Nav and footer align with the rest of the design
- [ ] Shared components identical wherever repeated
- [ ] No unexpected layout shifts, clipping or overflow
- [ ] Overall visual identity matches the reference
- [ ] Interactions/animations work where evidence exists
- [ ] All previously GREEN sections still pass after the final change
- [ ] Residual UNKNOWN/YELLOW items are listed for the user

The whole page gets its own verdict and score. Section passes do not imply page pass. If full-page QA finds a rhythm or consistency problem, reopen the affected sections, fix, and rerun final QA.

## Completion language

Report honestly: "approved at <viewport> with these evidence rows", or "not approved — RED items: ...", or "YELLOW — could not verify: ...". Never write "pixel-perfect", "identical", or "fully matched" unless the evidence you actually collected supports that exact claim — and even then, scope it to the evaluated viewport.
