#!/usr/bin/env python3
"""List dominant colour clusters in an image as hex candidates. Pillow-only.

Quantization produces representative clusters, not exact design tokens; treat
each value as a candidate to verify against sampled pixels and rendered output.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    import PIL
    from PIL import Image
except ImportError as exc:
    print(json.dumps({"status": "error", "error": f"Pillow unavailable: {exc}"}))
    sys.exit(3)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--count", type=int, default=6)
    parser.add_argument("--region", help="X,Y,W,H in image coordinates")
    parser.add_argument("--out", type=Path, help="optional path for the JSON report")
    args = parser.parse_args()

    try:
        if args.count < 1 or args.count > 256:
            raise ValueError("--count must be between 1 and 256")
        with Image.open(args.image) as im:
            img = im.convert("RGB")
        if args.region:
            parts = [int(p.strip()) for p in args.region.split(",")]
            if len(parts) != 4:
                raise ValueError("--region must be X,Y,W,H")
            x, y, w, h = parts
            if w <= 0 or h <= 0 or x < 0 or y < 0 or x + w > img.width or y + h > img.height:
                raise ValueError(f"--region outside image {img.size}")
            img = img.crop((x, y, x + w, y + h))
    except (OSError, ValueError) as exc:
        print(json.dumps({"status": "error", "error": str(exc)}))
        return 3

    quantized = img.quantize(colors=args.count, method=Image.Quantize.MEDIANCUT)
    palette = quantized.getpalette() or []
    histogram = quantized.histogram()
    total = sum(histogram)
    colors = []
    for index, count in sorted(enumerate(histogram), key=lambda pair: pair[1], reverse=True):
        if count == 0 or index * 3 + 2 >= len(palette):
            continue
        rgb = tuple(palette[index * 3:index * 3 + 3])
        colors.append({
            "hex": "#{:02X}{:02X}{:02X}".format(*rgb),
            "rgb": list(rgb),
            "share_pct": round(100 * count / total, 3),
        })
        if len(colors) >= args.count:
            break

    report = {
        "status": "ok",
        "image": str(args.image),
        "region": args.region,
        "size": list(img.size),
        "colors": colors,
        "note": "Quantized cluster candidates; verify against sampled pixels and computed styles before using as tokens.",
        "pillow_version": PIL.__version__,
    }
    text = json.dumps(report, indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
