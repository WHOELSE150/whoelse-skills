# Tests for ui-review

Two kinds of evidence are kept here:

1. **Deterministic script tests** — `test_scripts.py` generates small PNG fixtures under `fixtures/generated/` and exercises `scripts/compare_images.py` and `scripts/extract_palette.py`, including good, bad and error cases.
2. **Behavioral walkthroughs** — `BEHAVIORAL_RESULTS.md` applies the written instructions to the seven requested scenarios. A desk walkthrough is labelled SIMULATION: it cannot prove activation, autonomy or real-world effectiveness. Where a fresh agent session actually ran the instructions, that run is recorded separately as agent-runtime evidence.

Run the deterministic tests from the skill root:

```text
python -m unittest discover -s tests -v
```

Script examples:

```text
python scripts/compare_images.py tests/fixtures/generated/ref.png tests/fixtures/generated/impl.png --out tests/fixtures/generated/out-demo --region 0,0,200,120
python scripts/extract_palette.py tests/fixtures/generated/ref.png --count 2
```

Both scripts require Pillow. If Pillow is missing, numeric checks are BLOCKED, not passed.
