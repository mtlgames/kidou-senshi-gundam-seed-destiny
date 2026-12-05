"""Training/pause menu word bank (standalone Le block at ROM 0x70648C).

The bank is a continuous sequence of 32x8 4bpp word chunks; the menu draws a 32 or 64 px value
at a tile offset into it. The official English menu bank (0x704004) gives the wording: CROUCH,
JUMP, HARD, SOFT, NORMAL, COUNTER, BACK, FRONT. build(rom, at) -> (Le block, [(literal, pointer)]).
"""
import struct

import le
import pixfont

BANK = 0x70648C
LITERAL = 0x25B28  # 0x08025B16 loads 0x0870648C; build.py points it at the rebuilt block
# tile offset -> (English text, tiles, tight); offsets came from the training-menu OAM tiles.
REGIONS = [(16, 'STANCE', 5, False), (21, 'GUARD', 4, False), (25, 'GRAB', 4, False),
           (91, 'USE', 4, False), (95, 'CROUCH', 4, False), (99, 'JUMP', 4, False),
           (103, 'COM (GUARD)', 8, False), (111, 'COM (GRAB)', 8, False), (119, 'COM (NORMAL)', 8, False),
           (136, 'OFF', 4, False), (140, 'AUTO GUARD', 8, False), (146, 'AUTO', 8, False), (152, 'COUNTER', 8, False),
           (157, 'SOFT', 4, False), (161, 'HARD', 4, False), (165, 'MID', 4, False), (167, 'GRAB', 4, False), (171, 'NORMAL', 4, 'fit'),
           (175, 'RECOVER', 4, 'fit'), (179, 'NORMAL', 4, 'fit'), (183, '', 4, False)]

FILL = [7, 8, 9, 0xA, 0xA]  # the bank's per-row gradient; outline is 0xB
OUTLINE = 0xB
SPACE = 3


def strip(text, tiles=4, tight=False):
    """tiles*8 x 8 4bpp strip in the menu's 5px font style.
    tight=True removes the 1px letter gap; tight='fit' scales the full word down instead."""
    width = tiles * 8
    fit = tight == 'fit'
    gap = 0 if tight is True else 1
    ink = [[0] * (width * 2) for _ in range(7)]
    x = 1
    for ch in text:
        if ch == ' ':
            x += SPACE
            continue
        rows = pixfont.GLYPHS[ch].split('|')
        for y, row in enumerate(rows):
            for i, c in enumerate(row):
                if c == '#' and x + i < width * 2:
                    ink[y + 1][x + i] = 1
        x += len(rows[0]) + gap
    natural = x
    if fit and natural > width:
        scaled = [[0] * width for _ in range(7)]
        for y in range(7):
            for x in range(width):
                a = x * natural // width
                b = max(a + 1, (x + 1) * natural // width)
                scaled[y][x] = 1 if any(ink[y][a:b]) else 0
        ink = scaled
    else:
        assert natural <= width + 1, '%r is %d px, slot is %d' % (text, natural, width)
    out = [[0] * width for _ in range(8)]
    for y in range(7):
        for x, v in enumerate(ink[y]):
            if v:
                out[y][x] = FILL[max(0, min(y - 1, 4))]
    for y in range(8):
        for x in range(width):
            if out[y][x]:
                continue
            if any(0 <= y + dy < 7 and 0 <= x + dx < width and ink[y + dy][x + dx]
                   for dy in (-1, 0, 1) for dx in (-1, 0, 1)):
                out[y][x] = OUTLINE
    data = bytearray(tiles * 32)
    for t in range(tiles):
        for y in range(8):
            for x in range(8):
                data[t * 32 + y * 4 + x // 2] |= out[y][t * 8 + x] << (4 * (x & 1))
    return bytes(data)


def build(rom, at):
    data = bytearray(le.decompress(rom, BANK)[0])
    for off, text, tiles, tight in REGIONS:
        data[off * 32:(off + tiles) * 32] = strip(text, tiles, tight)
    blob = le.compress(bytes(data))
    return blob, [(LITERAL, struct.pack('<I', 0x08000000 + at))]