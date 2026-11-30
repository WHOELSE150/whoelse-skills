#!/usr/bin/env python3
"""Locate visual differences between two screenshots. Pillow-only, deterministic.

This is a diff *locator*, not a fidelity verdict. A low number never approves a
section; a high number never identifies the cause without human/agent inspection.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    import PIL
    from PIL import Image, ImageChops, ImageStat
except ImportError as exc:  # numeric comparison is BLOCKED, never faked
    print(json.dumps({"status": "error", "error": f"Pillow unavailable: {exc}"}))
    sys.exit(3)

GRID_COLS, GRID_ROWS = 8, 6


def parse_region(value: str | None, size: tuple[int, int]) -> tuple[int, int, int, int] | None:
    if not value:
        return None
    try:
        parts = [int(p.strip()) for p in value.split(",")]
    except ValueError as exc:
        raise ValueError(f"--region must be X,Y,W,H integers: {exc}") from exc
    if len(parts) != 4:
        raise ValueError("--region must be exactly X,Y,W,H")
    x, y, w, h = parts
    if w <= 0 or h <= 0 or x < 0 or y < 0 or x + w > size[0] or y + h > size[1]:
        raise ValueError(f"--region {value} outside image {size[0]}x{size[1]}")
    return x, y, w, h


def analyze(reference: Image.Image, implementation: Image.Image, threshold: float,
            region: tuple[int, int, int, int] | None, resampled: bool) -> dict:
    if region:
        rx, ry, rw, rh = region
        ref_crop = reference.crop((rx, ry, rx + rw, ry + rh))
        impl_crop = implementation.crop((rx, ry, rx + rw, ry + rh))
    else:
        rx = ry = 0
        rw, rh = reference.size
        ref_crop, impl_crop = reference, implementation

    diff = ImageChops.difference(ref_crop, impl_crop).convert("L")
    threshold_byte = max(0, min(255, round(threshold * 255)))
    mask = diff.point(lambda p: 255 if p >= threshold_byte else 0)
    histogram = diff.histogram()
    total = rw * rh
    mean_abs_error = sum(value * count for value, count in enumerate(histogram)) / (255 * total)
    significant = sum(histogram[threshold_byte:])
    bbox = mask.getbbox()

    hotspots = []
    cell_w, cell_h = max(1, rw // GRID_COLS), max(1, rh // GRID_ROWS)
    for row in range(GRID_ROWS):
        for col in range(GRID_COLS):
            box = (col * cell_w, row * cell_h,
                   min((col + 1) * cell_w, rw), min((row + 1) * cell_h, rh))
            if box[2] <= box[0] or box[3] <= box[1]:
                continue
            cell_mean = ImageStat.Stat(diff.crop(box)).mean[0] / 255
            hotspots.append({
                "cell": [col, row],
                "abs_rect": [rx + box[0], ry + box[1], rx + box[2], ry + box[3]],
                "mean_abs_error": round(cell_mean, 5),
            })
    hotspots.sort(key=lambda item: item["mean_abs_error"], reverse=True)

    return {
        "status": "ok",
        "reference_size": list(reference.size),
        "implementation_size": list(implementation.size),
        "region_abs_xywh": [rx, ry, rw, rh],
        "threshold_normalized": threshold,
        "threshold_byte": threshold_byte,
        "resampled_to_reference": resampled,
        "metrics": {
            "mean_abs_error_normalized": round(mean_abs_error, 6),
            "significant_pixels": significant,
            "significant_pixel_pct": round(100 * significant / total, 4),
            "significant_bbox_abs_xyxy": ([rx + bbox[0], ry + bbox[1], rx + bbox[2], ry + bbox[3]]
                                          if bbox else None),
        },
        "top_hotspots": hotspots[:8],
        "limitations": [
            "Metrics locate differences; they do not assess aesthetic fidelity or approve sections.",
            "Rendering, fonts, zoom and capture settings change results; compare like with like.",
            "This is a mean-absolute-error heuristic, not pixelmatch/SSIM and not a quality score.",
        ],
        "pillow_version": PIL.__version__,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("implementation", type=Path)
    parser.add_argument("--out", type=Path, help="directory for diff.png and report.json")
    parser.add_argument("--region", help="X,Y,W,H in reference-image coordinates")
    parser.add_argument("--threshold", type=float, default=0.10,
                        help="per-pixel normalized difference counted as significant (default 0.10)")
    parser.add_argument("--resize-to-reference", action="store_true",
                        help="resample implementation to reference size; metrics then come from resampled pixels")
    args = parser.parse_args()

    try:
        if not 0.0 <= args.threshold <= 1.0:
            raise ValueError("--threshold must be between 0 and 1")
        with Image.open(args.reference) as im:
            ref = im.convert("RGB")
        with Image.open(args.implementation) as im:
            impl = im.convert("RGB")
        region = parse_region(args.region, ref.size)
    except (OSError, ValueError) as exc:
        print(json.dumps({"status": "error", "error": str(exc)}))
        return 3

    if ref.size != impl.size:
        if not args.resize_to_reference:
            report = {
                "status": "dimension_mismatch",
                "reference_size": list(ref.size),
                "implementation_size": list(impl.size),
                "error": "Pixel metrics withheld: recapture at matching dimensions, "
                         "or pass --resize-to-reference and treat metrics as resampled.",
            }
            out = args.out or args.implementation.parent / (args.implementation.stem + ".diff")
            out.mkdir(parents=True, exist_ok=True)
            (out / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
            print(json.dumps(report, indent=2))
            return 2
        impl = impl.resize(ref.size, Image.Resampling.LANCZOS)

    result = analyze(ref, impl, args.threshold, region, args.resize_to_reference)
    out = args.out or args.implementation.parent / (args.implementation.stem + ".diff")
    out.mkdir(parents=True, exist_ok=True)
    if region:
        rx, ry, rw, rh = region
        diff_crop = ImageChops.difference(ref.crop((rx, ry, rx + rw, ry + rh)),
                                          impl.crop((rx, ry, rx + rw, ry + rh))).convert("L")
    else:
        diff_crop = ImageChops.difference(ref, impl).convert("L")
    amplified = diff_crop.point(lambda p: min(255, p * 3))
    amplified.save(out / "diff.png")
    (out / "report.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
