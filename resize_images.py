#!/usr/bin/env python3
"""Batch image resizing prep script.

Centre-crops each source image to the target aspect ratio, resizes it to the
requested dimensions, converts it to RGB JPG, and writes sequential names.

Self-made execution prep. No client files.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

from PIL import Image, ImageOps

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}


def centre_crop_to_aspect(image: Image.Image, target_w: int, target_h: int) -> Image.Image:
    """Crop the centre so width/height matches target_w/target_h."""
    src_w, src_h = image.size
    target_ratio = target_w / target_h
    src_ratio = src_w / src_h
    if src_ratio > target_ratio:
        new_w = int(src_h * target_ratio)
        left = (src_w - new_w) // 2
        box = (left, 0, left + new_w, src_h)
    else:
        new_h = int(src_w / target_ratio)
        top = (src_h - new_h) // 2
        box = (0, top, src_w, top + new_h)
    return image.crop(box)


def process(input_dir: Path, output_dir: Path, width: int, height: int,
            prefix: str, start: int, quality: int) -> list[dict]:
    output_dir.mkdir(parents=True, exist_ok=True)
    sources = sorted(p for p in input_dir.iterdir()
                     if p.is_file() and p.suffix.lower() in SUPPORTED)
    rows = []
    for i, src in enumerate(sources):
        out_name = f"{prefix}_{start + i:03d}.jpg"
        out_path = output_dir / out_name
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            original_size = f"{im.width}x{im.height}"
            cropped = centre_crop_to_aspect(im, width, height)
            resized = cropped.resize((width, height), Image.LANCZOS)
            rgb = resized.convert("RGB")
            rgb.save(out_path, "JPEG", quality=quality, optimize=True)
        rows.append({
            "source": src.name,
            "original_size": original_size,
            "output": out_name,
            "output_size": f"{width}x{height}",
            "format": "JPG",
            "status": "OK",
        })
        print(f"{src.name} ({original_size}) -> {out_name} ({width}x{height})")
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Batch centre-crop, resize and convert images to sequential JPGs.")
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--width", type=int, default=1080)
    parser.add_argument("--height", type=int, default=1080)
    parser.add_argument("--prefix", default="image")
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--quality", type=int, default=90)
    parser.add_argument("--qa-log", type=Path, default=None,
                        help="Optional CSV QA log path")
    args = parser.parse_args()
    if args.width <= 0 or args.height <= 0:
        parser.error("width and height must be positive")
    if not 1 <= args.quality <= 100:
        parser.error("quality must be 1-100")
    rows = process(args.input_dir, args.output_dir, args.width, args.height,
                   args.prefix, args.start, args.quality)
    if args.qa_log:
        with args.qa_log.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else
                                    ["source", "original_size", "output", "output_size", "format", "status"])
            writer.writeheader()
            writer.writerows(rows)
    print(f"Done: {len(rows)} image(s) written to {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
