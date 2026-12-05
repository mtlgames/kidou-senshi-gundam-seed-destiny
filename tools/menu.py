"""Training/pause menu word bank (standalone Le block at ROM 0x70648C).

The bank is a continuous sequence of 32x8 4bpp word chunks; the menu draws a 32 or 64 px value
at a tile offset into it. build(rom, at) -> (Le block, [(literal offset, new pointer)]) for build.py.
"""
import struct

import le
import pixfont

BANK = 0x70648C
LITERAL = 0x25B28  # 0x08025B16 loads 0x0870648C; build.py points it at the rebuilt block
# tile offset -> (English text, tiles); offsets came from the training-menu OAM tiles.
REGIONS = [(16, 'ARMORE', 4), (20, 'D', 4), (21, 'GUARD', 4), (25, 'GRAB', 4),
           (91, 'DO', 4), (95, 'CROUCH', 4), (99, 'JUMP', 4),
           (103, 'COM (GUARD)', 8), (111, 'COM (GRAB)', 8), (119, 'COM (NORM)', 8),
           (136, 'DO', 4), (140, 'AUTO GUARD', 8), (152, 'CNTR', 8),
           (157, 'LOW', 4), (161, 'HARD', 4), (165, 'NORM', 4), (171, 'LOW', 4),
           (175, 'NORM', 4), (179, 'HARD', 4), (183, '', 4)]

FILL = [7, 8, 9, 0xA, 0xA]  # the bank's per-row gradient; outline is 0xB
OUTLINE = 0xB


def strip(text, tiles=4):
    """tiles*8 x 8 4bpp strip in the menu's 5px font style."""
    rows = pixfont.render(text, 'pilot')
    width = tiles * 8
    assert len(rows[0]) <= width, '%r is %d px, slot is %d' % (text, len(rows[0]), width)
    out = [[0] * width for _ in range(8)]
    for y in range(7):
        for x, v in enumerate(rows[y]):
            if v == 1:
                out[y][x] = OUTLINE
            elif v:
                out[y][x] = FILL[max(0, min(y - 1, 4))]
    data = bytearray(tiles * 32)
    for t in range(tiles):
        for y in range(8):
            for x in range(8):
                data[t * 32 + y * 4 + x // 2] |= out[y][t * 8 + x] << (4 * (x & 1))
    return bytes(data)


def build(rom, at):
    data = bytearray(le.decompress(rom, BANK)[0])
    for off, text, tiles in REGIONS:
        data[off * 32:(off + tiles) * 32] = strip(text, tiles)
    blob = le.compress(bytes(data))
    return blob, [(LITERAL, struct.pack('<I', 0x08000000 + at))]
