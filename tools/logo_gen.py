"""Compile the approved official logo into the title's 240x160 BG1 source image.

    python -X utf8 tools/logo_gen.py

The original PNG and provenance live in assets/title-logo-review/. Placement matches
the approved review: (4, 3), 232x80 pixels. GBA 4bpp backgrounds have binary
transparency; discard alpha below 128 and retain straight RGB on visible pixels.
Black is the transparent sentinel consumed by logo.encode, not a black matte.
The build reads the resulting PNG and quantizes to the original title palettes.
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'assets/title-logo-review/official-logo.png'
OUTPUT = ROOT / 'assets/title_logo_en.png'
POSITION = (4, 3)
SIZE = (232, 80)


def generate():
    with Image.open(SOURCE) as source:
        art = source.convert('RGBA').resize(SIZE, Image.Resampling.LANCZOS)
    # Avoid a black matte: BG0 supplies the backdrop in-game. Keep visible
    # pure-black pixels distinct from the encoder's transparent sentinel.
    pixels = []
    for r, g, b, a in art.getdata():
        pixels.append(((r, g, b) if (r, g, b) != (0, 0, 0) else (1, 1, 1))
                      if a >= 128 else (0, 0, 0))
    layer = Image.new('RGB', SIZE)
    layer.putdata(pixels)
    canvas = Image.new('RGB', (240, 160))
    canvas.paste(layer, POSITION)
    return canvas


if __name__ == '__main__':
    generate().save(OUTPUT)
    print('wrote', OUTPUT)
