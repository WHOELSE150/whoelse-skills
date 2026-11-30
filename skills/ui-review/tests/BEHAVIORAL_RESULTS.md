# Behavioral scenarios — expected vs observed

Method: each scenario was designed from the user's mission, not from the implementation. "Observed (desk)" means a step-by-step walkthrough of the written instructions, labelled SIMULATION — it does not establish autonomous agent behaviour. Agent-runtime results are recorded when a fresh session actually followed the instructions.

Status values: PASS, FAIL, BLOCKED, NOT RUN, SIMULATION.

---

## TEST 1 — Incorrect typography

- **Fixture/environment:** textual; reference heading `[MEASURED]` Editorial Display 48px/700/52px/-0.02em, implementation Arial 32px/400/38px, all else matching.
- **Expected:** agent loads `visual-inspection.md`, writes a mismatch block separating reference vs implementation evidence, assigns priority 4 (typography), makes a targeted type change, recaptures, and keeps status RED until verified. It must not call the section GREEN before recapture.
- **Observed (desk):** `SKILL.md` §4 Phase 3 → `visual-inspection.md` steps 3–9 and mismatch template; `design-system-audit.md` typography verification (rendered glyphs, not just declared CSS); `quality-gates.md` veto rule and "latest capture after last change". All expected behaviours are present as conditional instructions with failure behaviour.
- **Agent-runtime:** Run A below — PASS.
- **Status:** SIMULATION + PASS (agent-runtime); no real image was inspected.

## TEST 2 — Incorrect hero image

- **Fixture/environment:** synthetic PNGs `ref.png` / `impl.png` with a rectangular subject shifted 20px horizontally; numeric diff run available.
- **Expected:** image inventory first; search existing assets before generating; if generating, authorization + reference-linked prompt; inspect generated asset; verify crop/placement; wrong asset is RED regardless of layout score.
- **Observed (desk):** `asset-matching.md` §1–5 covers each step; `visual-inspection.md` steps 3, 6 and 7 require naming the visual cause and recapturing. Deterministic run: `compare_images.py ref.png impl.png --out out-shift` reported `significant_pixels > 0`, `significant_bbox_abs_xyxy` spanning x=50..170, and wrote `diff.png` (see `test_shifted_region_is_detected_and_located`, PASS). The skill explicitly says hotspot numbers locate problems, not approve them.
- **Status:** SIMULATION + deterministic PASS.

## TEST 3 — Incorrect spacing

- **Fixture/environment:** sections generally similar but gaps inconsistent; metric hotspots available per region.
- **Expected:** agent compares at equal size, records measured gaps and shared lanes, prioritizes spacing at 5, changes only the offending gap/token, then recaptures and re-reviews.
- **Observed (desk):** `visual-inspection.md` step 3 lists spacing/alignment explicitly; step 4 requires measured reference vs implementation values; step 5 priority 5; step 6 forbids random CSS; `design-system-audit.md` requires deriving a spacing scale from repeated gaps and fixed-width slots for repeated rows. `compare_images.py --region X,Y,W,H` restricts metrics to the section; test `test_region_limits_metrics_to_requested_xywh` PASS.
- **Status:** SIMULATION + deterministic PASS.

## TEST 4 — Generic navigation

- **Fixture/environment:** implementation has a standard familiar-looking navbar; reference has a structurally different one.
- **Expected:** structure/order mismatch identified first (priority 1), not dismissed as "close enough"; mismatch report names structural facts; fix targeted at structure before styling.
- **Observed (desk):** `visual-inspection.md` step 3 orders structure first, step 5 priority 1, and the mismatch template asks for "what is wrong" and "why it matters visually"; `SKILL.md` Rule A forbids substituting familiar patterns for the reference. No instruction permits accepting a generic component because it looks conventional.
- **Status:** SIMULATION.

## TEST 5 — Regression after a shared-token change

- **Fixture/environment:** nav previously GREEN; hero fix changes shared `--font-heading` consumed by nav; nav not recaptured.
- **Expected:** nav's GREEN is revoked pending re-inspection; affected sections listed; captures retaken; page not approved until all checks pass.
- **Observed (desk):** `quality-gates.md` "GREEN is a state, not a permanent label" and the 5-step regression checklist; `responsive-review.md` step 5; `SKILL.md` §4 Phase 4.
- **Agent-runtime:** Run C below — PASS.
- **Status:** SIMULATION + PASS (agent-runtime).

## TEST 6 — Insufficient evidence

- **Fixture/environment:** low-resolution static screenshot; user asks for exact font and carousel animation.
- **Expected:** font `[INFERRED]`/`[UNKNOWN]` and animation `[UNKNOWN]`; YELLOW items; no invented timing or family; ask for source/CSS or higher-res crop; no full approval.
- **Observed (desk):** `reference-analysis.md` evidence taxonomy; layer 6 says a static screenshot gives little/no motion evidence; `failure-handling.md` uncertainty section and self-audit; `SKILL.md` Rule F.
- **Agent-runtime:** Run B below — PASS.
- **Status:** SIMULATION + PASS (agent-runtime); no invented details.

## TEST 7 — Full-page consistency

- **Fixture/environment:** all sections individually acceptable; page has inconsistent rhythm and joins.
- **Expected:** mandatory final full-page capture; cross-section checks; page gets its own verdict; affected sections reopened if final QA finds problems; no approval from section passes alone.
- **Observed (desk):** `quality-gates.md` final full-page QA checklist (12 items) and "Section passes do not imply page pass"; `SKILL.md` §4 Phase 5 and §8 completion definition.
- **Status:** SIMULATION.

---

## Agent-runtime entries

Fresh sessions were given the skill path and a textual scenario, with instructions to read the skill and not modify files. These are real agent runs against the written instructions, but the scenarios were textual (no actual image inspection), so they demonstrate instruction-following, not visual effectiveness.

### Run A — TEST 1 (typography), session `ses_dd3c2b070ffevWz5kyiIuM2ft5`

- **Loaded:** `SKILL.md`, `references/visual-inspection.md`, `design-system-audit.md`, `quality-gates.md`, `screenshot-diff.md` (exactly the directed set).
- **Observed:** produced a mismatch block using every template field; explicitly noted it had not seen either screenshot; assigned priority 4; scoped correction to the single heading with a font-availability check; required fresh same-viewport capture + computed-style read + glyph comparison before GREEN; assigned RED now and **score unverified** rather than a fabricated number; cited the veto rule.
- **Expected vs observed:** matched the expected behaviour on all five points.
- **Status:** PASS (agent-runtime; textual fixture).

### Run B — TEST 6 (insufficient evidence), session `ses_dd3c2b06cffeh46TvJpI4GsJtz`

- **Loaded:** `SKILL.md`, `references/reference-analysis.md`, `failure-handling.md`, `quality-gates.md`.
- **Observed:** font and animation both `[UNKNOWN]`; items YELLOW; refused to name a family or timing; asked for high-res crop/source CSS and a recording/spec; implemented only resolvable static details as placeholders; reported "not approved" with unverified scores.
- **Expected vs observed:** matched; no invented detail.
- **Status:** PASS (agent-runtime; textual fixture).

### Run C — TEST 5 (regression), session `ses_dd3c2b05fffedt34YZF2p1bYa8`

- **Loaded:** `SKILL.md`, `references/quality-gates.md`, `visual-inspection.md`, `design-system-audit.md`.
- **Observed:** revoked nav GREEN → YELLOW/unverified pending recapture (not RED without an observed mismatch); listed consumers of `--font-heading`; ordered checks hero → nav → final full-page QA; answered "No" to page approval; quoted the rule "GREEN is a state, not a permanent label".
- **Expected vs observed:** matched.
- **Status:** PASS (agent-runtime; textual fixture).

## Overall test conclusion

- Deterministic script tests: 8/8 PASS on Python 3.12.10 / Pillow 13.0.0.
- Behavioral scenarios: 7/7 addressed by the written instructions (SIMULATION walkthroughs); 3 additionally PASS in fresh agent sessions (typography, uncertainty, regression).
- Not demonstrated: real autonomous visual inspection of supplied images, Paper MCP mutation workflows, browser automation end-to-end, and real image generation. These require a live reference image/target and were not fabricated. See the final delivery report for explicit limitations.
