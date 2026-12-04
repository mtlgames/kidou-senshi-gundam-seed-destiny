import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import gfx
import render
import textmap


def decode_plate(data):
    img = [[0] * 128 for _ in range(16)]
    for s in range(4):
        for t in range(8):
            ox, oy = s * 32 + (t % 4) * 8, (t // 4) * 8
            for y in range(8):
                for x in range(8):
                    img[oy + y][ox + x] = data[(s * 8 + t) * 32 + y * 4 + x // 2] >> (4 * (x & 1)) & 15
    return img


def test_long_stage_names_stay_inside_the_visible_120px():
    """The plate is placed at x=120, so its last 8 columns are off-screen."""
    fnt = render.Font(textmap.rom())
    for name in gfx.STAGES.values():
        img = decode_plate(gfx.stage_plate(fnt, name))
        # a 1 px outline may sit exactly on the off-screen edge; no glyph fill may
        assert not any(v not in (0, 1) for row in img for v in row[gfx.STAGE_VISIBLE:]), name
        assert any(any(row[:gfx.STAGE_VISIBLE]) for row in img), name
