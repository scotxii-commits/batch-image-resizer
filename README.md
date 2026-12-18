# Batch Image Resizing — Python Script

Self-made execution prep. Synthetic test images only; no client files.

## What it does
For every supported image in the input folder (JPG, PNG, WebP, BMP, TIFF):
1. Applies EXIF orientation.
2. Centre-crops to the target aspect ratio (no stretching/distortion).
3. Resizes to the exact target dimensions with Lanczos resampling.
4. Converts to RGB and saves as JPG.
5. Names outputs sequentially: `prefix_001.jpg`, `prefix_002.jpg`, …

## Requirements
- Python 3
- Pillow (`pip install Pillow`)

## Usage
```bash
python3 resize_images.py INPUT_DIR OUTPUT_DIR --width 1080 --height 1080 --prefix product --start 1 --quality 90 --qa-log QA-log.csv
```

Options: `--width`, `--height`, `--prefix`, `--start`, `--quality` (1–100), `--qa-log` (CSV with source, original size, output name/size, format, status).

## Test run included
- `make_test_images.py` generates 5 synthetic images: wide 1600×900 PNG, tall 800×1400 JPG, small 400×400 RGBA PNG, odd 1234×777 WebP, greyscale 1024×768 JPG.
- Square run: `test_output/product_001.jpg` … `product_005.jpg`, all verified 1080×1080 JPEG RGB.
- Wide run: `test_output_wide/banner_010.jpg` … `banner_014.jpg`, all verified 1200×628 JPEG.
- `QA-log.csv` records the square run.

## Notes / questions for a real job
- Confirm target dimensions, naming pattern/start number, JPG quality, and whether centre-crop is acceptable or specific focal points/background padding are needed.
- Upscaling small images (e.g. 400×400 → 1080×1080) works but cannot add real detail.
- Originals are never modified; outputs go to a separate folder.
