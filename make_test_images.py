#!/usr/bin/env python3
"""Generate synthetic test images in mixed sizes/formats/modes."""
from pathlib import Path
from PIL import Image, ImageDraw

OUT = Path(__file__).parent / "test_input"
OUT.mkdir(exist_ok=True)
specs = [
    ("wide_landscape.png", (1600, 900), "RGB", (70, 130, 200)),
    ("tall_portrait.jpg", (800, 1400), "RGB", (200, 120, 70)),
    ("small_square.png", (400, 400), "RGBA", (90, 180, 110, 255)),
    ("odd_size.webp", (1234, 777), "RGB", (160, 90, 190)),
    ("grey_photo.jpg", (1024, 768), "L", 140),
]
for name, size, mode, color in specs:
    im = Image.new(mode, size, color)
    d = ImageDraw.Draw(im)
    d.rectangle([size[0]//4, size[1]//4, 3*size[0]//4, 3*size[1]//4],
                outline=(255, 255, 255) if mode != "L" else 255, width=8)
    d.text((20, 20), f"SAMPLE {name} {size[0]}x{size[1]}",
           fill=(255, 255, 255) if mode != "L" else 255)
    im.save(OUT / name)
    print(name, size, mode)
