"""Corrupt-save screen (セーブデータが壊れました, shown at cold boot when the EEPROM check fails; issue #2).

One BG0 picture: tiles arc 0.15 (loaded at VRAM tile 1, so map tile n = block tile n-1), map 0.16 (30x20, 16-byte
header, u16 tile|hflip<<10|vflip<<11|pal<<12), palettes 0.17 (8 raw BGR555 palettes). The Japanese line is baked into
the art on a flat white band; it is painted white and the English line drawn in the dialogue font.
    python -X utf8 tools/savefail.py   -> work/savefail_jp.png, work/savefail_en.png
"""
import struct
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import arc  # noqa: E402
import le  # noqa: E402
from logo import bgr  # noqa: E402

TILES, MAP, PALS = 15, 16, 17
TEXT = 'Save data is corrupted.'
BOX = (20, 124, 200, 18)   # x, y, w, h of the Japanese line, all white (index 15) around it
INK = {0xD: (0, 0, 0), 0x7: (112, 112, 112), 0xB: (112, 112, 112), 0x4: (160, 152, 160)}  # dialogue-font index -> RGB
WHITE = (248, 248, 248)


def load(rom):
    data = le.decompress(rom, arc.item(rom, 0, TILES))[0]
    tiles = [data[i:i + 32] for i in range(0, len(data), 32)]
    m = le.decompress(rom, arc.item(rom, 0, MAP))[0]
    w, h = struct.unpack_from('<II', m, 0)
    off = arc.item(rom, 0, PALS)
    pals = [[bgr(struct.unpack_from('<H', rom, off + (p * 16 + i) * 2)[0]) for i in range(16)] for p in range(8)]
    return tiles, m[:16], list(struct.unpack_from('<%dH' % (w * h), m, 16)), w, h, pals


def decode(rom):
    tiles, _, ent, w, h, pals = load(rom)
    img = Image.new('RGB', (w * 8, h * 8))
    px = img.load()
    for k, e in enumerate(ent):
        c, r, t, hf, vf, p = k % w, k // w, (e & 1023) - 1, e >> 10 & 1, e >> 11 & 1, e >> 12
        for y in range(8):
            for x in range(8):
                sx, sy = (7 - x) if hf else x, (7 - y) if vf else y
                v = tiles[t][sy * 4 + sx // 2] >> (4 * (sx & 1)) & 15 if t >= 0 else 0
                px[c * 8 + x, r * 8 + y] = pals[p][v]
    return img


def art(rom, fnt):
    img = decode(rom)
    px = img.load()
    x0, y0, bw, bh = BOX
    for y in range(y0, y0 + bh):
        for x in range(x0, x0 + bw):
            px[x, y] = WHITE
    rows = fnt.draw(TEXT)
    w = len(rows[0])
    assert w <= bw, (TEXT, w)
    left, top = x0 + (bw - w) // 2, y0 + 1   # dialogue-font ink sits in rows 2-14 of its 16
    for y, row in enumerate(rows):
        for x, v in enumerate(row):
            if v:
                px[left + x, top + y] = INK[v]
    return img


def encode(rom, img):
    """-> (tiles, map) for group 0 items 15/16; changed cells take whichever palette fits them best."""
    orig, hdr, ent, w, h, pals = load(rom)
    px, opx = img.load(), decode(rom).load()

    def dist(a, b):
        return sum((x - y) ** 2 for x, y in zip(a, b))

    def cell_of(p, r, c):
        return [p[c * 8 + x, r * 8 + y] for y in range(8) for x in range(8)]

    changed = [(r, c) for r in range(h) for c in range(w) if cell_of(px, r, c) != cell_of(opx, r, c)]
    # the block must not grow (a bigger one blanks the screen), so new tiles go where only changed cells pointed
    keep = {(e & 1023) - 1 for k, e in enumerate(ent) if (k // w, k % w) not in changed}
    free = [i for i in range(len(orig)) if i not in keep]
    tiles, index = list(orig), {bytes(t): i for i, t in enumerate(orig) if i in keep}
    for r, c in changed:
        cell = cell_of(px, r, c)
        best = None
        for p in range(8):
            idx = [min(range(16), key=lambda i: dist(pals[p][i], rgb)) for rgb in cell]
            err = sum(dist(pals[p][i], rgb) for i, rgb in zip(idx, cell))
            if best is None or err < best[0]:
                best = (err, p, idx)
        _, p, idx = best
        t = bytes(idx[i] | idx[i + 1] << 4 for i in range(0, 64, 2))
        if t not in index:
            assert free, 'corrupt-save screen needs more tiles than the Japanese line freed'
            index[t] = free.pop(0)
            tiles[index[t]] = t
        ent[r * w + c] = (index[t] + 1) | p << 12
    return b''.join(tiles), hdr + struct.pack('<%dH' % len(ent), *ent)


def build(rom, fnt):
    tiles, tmap = encode(rom, art(rom, fnt))
    return [(0, TILES, tiles), (0, MAP, tmap)]


if __name__ == '__main__':
    import render
    import textmap as tm
    rom = tm.rom()
    decode(rom).save(ROOT / 'work/savefail_jp.png')
    img = art(rom, render.Font(rom))
    img.save(ROOT / 'work/savefail_en.png')
    print('tiles', len(encode(rom, img)[0]) // 32)
