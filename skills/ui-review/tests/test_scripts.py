#!/usr/bin/env python3
"""Deterministic tests for the two helper scripts. Run: python -m unittest discover -s tests -v"""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "generated"
COMPARE = ROOT / "scripts" / "compare_images.py"
PALETTE = ROOT / "scripts" / "extract_palette.py"


def run(script: Path, *args: str) -> tuple[int, dict]:
    proc = subprocess.run([sys.executable, str(script), *map(str, args)],
                          capture_output=True, text=True, check=False)
    try:
        payload = json.loads(proc.stdout)
    except json.JSONDecodeError:
        payload = {"raw_stdout": proc.stdout, "stderr": proc.stderr}
    return proc.returncode, payload


class ScriptTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        FIXTURES.mkdir(parents=True, exist_ok=True)
        cls.ref = FIXTURES / "ref.png"
        cls.impl = FIXTURES / "impl.png"
        cls.identical = FIXTURES / "identical.png"
        cls.other_size = FIXTURES / "other-size.png"

        base = Image.new("RGB", (400, 300), "white")
        ImageDraw.Draw(base).rectangle((50, 50, 150, 100), fill="black")
        base.save(cls.ref)

        shifted = Image.new("RGB", (400, 300), "white")
        ImageDraw.Draw(shifted).rectangle((70, 50, 170, 100), fill="black")
        shifted.save(cls.impl)

        base.save(cls.identical)
        Image.new("RGB", (320, 240), "white").save(cls.other_size)

    def test_identical_images_report_zero_difference(self) -> None:
        code, report = run(COMPARE, self.ref, self.identical, "--out", FIXTURES / "out-identical")
        self.assertEqual(code, 0, report)
        self.assertEqual(report["status"], "ok")
        self.assertEqual(report["metrics"]["significant_pixels"], 0)
        self.assertAlmostEqual(report["metrics"]["mean_abs_error_normalized"], 0.0)

    def test_shifted_region_is_detected_and_located(self) -> None:
        code, report = run(COMPARE, self.ref, self.impl, "--out", FIXTURES / "out-shift")
        self.assertEqual(code, 0, report)
        metrics = report["metrics"]
        self.assertGreater(metrics["significant_pixels"], 0)
        bbox = metrics["significant_bbox_abs_xyxy"]
        self.assertIsNotNone(bbox)
        self.assertLessEqual(bbox[0], 170)
        self.assertGreaterEqual(bbox[2], 50)
        self.assertIn("diff.png", str(sorted((FIXTURES / "out-shift").iterdir())))

    def test_dimension_mismatch_withholds_metrics(self) -> None:
        code, report = run(COMPARE, self.ref, self.other_size, "--out", FIXTURES / "out-dim")
        self.assertEqual(code, 2, report)
        self.assertEqual(report["status"], "dimension_mismatch")
        self.assertNotIn("metrics", report)

    def test_resize_flag_allows_metrics_and_records_resampling(self) -> None:
        code, report = run(COMPARE, self.ref, self.other_size, "--resize-to-reference",
                           "--out", FIXTURES / "out-resize")
        self.assertEqual(code, 0, report)
        self.assertTrue(report["resampled_to_reference"])
        self.assertIn("mean_abs_error_normalized", report["metrics"])

    def test_region_limits_metrics_to_requested_xywh(self) -> None:
        code, report = run(COMPARE, self.ref, self.impl, "--region", "0,0,200,120",
                           "--out", FIXTURES / "out-region")
        self.assertEqual(code, 0, report)
        self.assertEqual(report["region_abs_xywh"], [0, 0, 200, 120])
        for hotspot in report["top_hotspots"]:
            x, y, x2, y2 = hotspot["abs_rect"]
            self.assertTrue(0 <= x < x2 <= 200 and 0 <= y < y2 <= 120)

    def test_invalid_region_is_reported_not_guessed(self) -> None:
        code, report = run(COMPARE, self.ref, self.impl, "--region", "390,290,50,50")
        self.assertEqual(code, 3, report)
        self.assertEqual(report["status"], "error")

    def test_palette_finds_dominant_colors(self) -> None:
        code, report = run(PALETTE, self.ref, "--count", "2", "--out", FIXTURES / "palette.json")
        self.assertEqual(code, 0, report)
        hexes = [item["hex"] for item in report["colors"]]
        self.assertIn("#FFFFFF", hexes)
        self.assertIn("#000000", hexes)
        self.assertTrue((FIXTURES / "palette.json").exists())

    def test_palette_rejects_bad_count(self) -> None:
        code, report = run(PALETTE, self.ref, "--count", "0")
        self.assertEqual(code, 3, report)
        self.assertEqual(report["status"], "error")


if __name__ == "__main__":
    unittest.main()
