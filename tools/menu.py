"""Training/pause menu word bank (standalone Le block at ROM 0x70648C).

The bank is 47 rows of 32x8 4bpp strips; the menu draws a 32px word at a tile offset into it.
The original Japanese values were replaced with English strips in the same 5px font style.
build(rom, at) -> (Le block, [(literal offset, new pointer)]) for build.py's expansion area.
"""
import struct

import le
import pixfont

BANK = 0x70648C
LITERAL = 0x25B28  # 0x08025B16 loads 0x0870648C; build.py points it at the rebuilt block
# tile offset into the bank -> English word; the Japanese labels/values started at these offsets
REGIONS = [(16, 'ARMORE'), (20, 'D'), (21, 'GUARD'), (25, 'GRAB'),
           (91, 'DO'), (136, 'BACK'), (161, 'HARD'), (175, 'NORM'), (179, 'HARD'), (183, '')]

FILL = [7, 8, 9, 0xA, 0xA]  # the bank's per-row gradient; outline is 0xB
OUTLINE = 0xB


def strip(text):
    """32x8 4bpp strip in the menu's 5px font style."""
    rows = pixfont.render(text, 'pilot')
    assert len(rows[0]) <= 32, '%r is %d px' % (text, len(rows[0]))
    out = [[0] * 32 for _ in range(8)]
    for y in range(7):
        for x, v in enumerate(rows[y]):
            if v == 1:
                out[y][x] = OUTLINE
            elif v:
                out[y][x] = FILL[max(0, min(y - 1, 4))]
    data = bytearray(128)
    for t in range(4):
        for y in range(8):
            for x in range(8):
                data[t * 32 + y * 4 + x // 2] |= out[y][t * 8 + x] << (4 * (x & 1))
    return bytes(data)


def build(rom, at):
    data = bytearray(le.decompress(rom, BANK)[0])
    for off, text in REGIONS:
        data[off * 32:(off + 4) * 32] = strip(text)
    blob = le.compress(bytes(data))
    return blob, [(LITERAL, struct.pack('<I', 0x08000000 + at))]
