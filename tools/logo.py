"""Title logo (BG1 on the title screen): tiles arc 2.13 (loaded at VRAM tile 0), map 2.14 (30x20, 16-byte
header, u16 entries tile|hflip<<10|vflip<<11|pal<<12), palettes 2.15 (raw 8x16 BGR555).

    decode(rom) -> PIL RGB image 240x160
    encode(rom, img) -> (tiles bytes, map bytes) for the archive override: each 8x8 cell takes the logo palette
    that matches it best, pixels snap to that palette, identical tiles are shared.
The English artwork lives in assets/title_logo_en.png (compiled from the approved official PNG by tools/logo_gen.py).
"""
import struct
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
import arc  # noqa: E402
import le  # noqa: E402

W, H = 30, 20


def bgr(v):
    return ((v & 31) << 3, (v >> 5 & 31) << 3, (v >> 10 & 31) << 3)


def palettes(rom):
    off = arc.item(rom, 2, 15)  # 8 raw BGR555 palettes (2.12 is the all-black fade palette)
    out = []
    for p in range(8):
        row = []
        for i in range(16):
            v = struct.unpack_from('<H', rom, off + (p * 16 + i) * 2)[0]
            row.append(bgr(v))
        out.append(row)
    return out


def load(rom):
    tiles = le.decompress(rom, arc.item(rom, 2, 13))[0]
    m = le.decompress(rom, arc.item(rom, 2, 14))[0]
    return tiles, m[:16], list(struct.unpack_from('<%dH' % (W * H), m, 16))


def decode(rom):
    tiles, _, ent = load(rom)
    pals = palettes(rom)
    img = Image.new('RGB', (W * 8, H * 8))
    px = img.load()
    for r in range(H):
        for c in range(W):
            e = ent[r * W + c]
            t, hf, vf, p = e & 1023, e >> 10 & 1, e >> 11 & 1, e >> 12
            for y in range(8):
                for x in range(8):
                    sx, sy = (7 - x) if hf else x, (7 - y) if vf else y
                    v = tiles[t * 32 + sy * 4 + sx // 2] >> (4 * (sx & 1)) & 15
                    px[c * 8 + x, r * 8 + y] = pals[p][v] if v else (0, 0, 0)
    return img


def used_palettes(rom):
    return sorted({e >> 12 for e in load(rom)[2]})


def encode(rom, img):
    orig_tiles, hdr, orig_ent = load(rom)
    pals = palettes(rom)
    cand = used_palettes(rom)
    px = img.convert('RGB').load()
    opx = decode(rom).load()
    tiles = [orig_tiles[i:i + 32] for i in range(0, len(orig_tiles), 32)]  # block tile k = VRAM tile k
    index, ent = {}, []

    def dist(a, b):
        return sum((x - y) ** 2 for x, y in zip(a, b))

    for r in range(H):
        for c in range(W):
            cell = [px[c * 8 + x, r * 8 + y] for y in range(8) for x in range(8)]
            if cell == [opx[c * 8 + x, r * 8 + y] for y in range(8) for x in range(8)]:
                ent.append(orig_ent[r * W + c])
                continue
            if not any(v != (0, 0, 0) for v in cell):
                ent.append(0)
                continue
            best = None
            for p in cand:
                idx, err = [], 0
                for rgb in cell:
                    if rgb == (0, 0, 0):
                        idx.append(0)
                        continue
                    k = min(range(1, 16), key=lambda i: dist(pals[p][i], rgb))
                    idx.append(k)
                    err += dist(pals[p][k], rgb)
                if best is None or err < best[0]:
                    best = (err, p, idx)
            _, p, idx = best
            t = bytes(idx[i] | idx[i + 1] << 4 for i in range(0, 64, 2))
            if t not in index:
                index[t] = len(tiles)
                tiles.append(t)
            ent.append(index[t] | p << 12)
    assert len(tiles) <= 0x200, 'logo needs %d tiles (BG1 char block holds 512)' % len(tiles)
    return b''.join(tiles), hdr + struct.pack('<%dH' % len(ent), *ent)


# --- Combined GSD + Battle Assault title (archive group 0: tiles 0.13, map 0.14)
# The boot menu shown when the shop's "US GUNDAM SEED" item unlocks the bonus game.
COMBINED = (13, 14)
# map palette -> (group 0 item, 16-colour half): item 6 = highlighted logo, item 5 = the same indices dimmed.
# Palette 3 is the GSD logo, palette 2 Battle Assault (checked against palette RAM in game, issue #2).
COMBINED_PALS = {2: (6, 0), 3: (6, 1)}
COMBINED_LOGO_PAL = 3
COMBINED_BOX = (8, 14, 163, 59)          # original GSD logo: x, y, w, h
COMBINED_ART = (8, 15, 163, 56)          # approved official art, same artwork as the main title


def group_palette(rom, item, which=0):
    off = arc.item(rom, 0, item)
    return [bgr(struct.unpack_from('<H', rom, off + which * 32 + i * 2)[0]) for i in range(16)]


def combined_palettes(rom):
    return {p: group_palette(rom, item, which) for p, (item, which) in COMBINED_PALS.items()}


def combined_load(rom):
    data = le.decompress(rom, arc.item(rom, 0, COMBINED[0]))[0]
    tiles = [data[i:i + 32] for i in range(0, len(data), 32)]
    m = le.decompress(rom, arc.item(rom, 0, COMBINED[1]))[0]
    w, h = struct.unpack_from('<II', m, 0)
    ent = list(struct.unpack_from('<%dH' % (w * h), m, 16))
    return tiles, m[:16], ent, w, h


def combined_decode(rom):
    tiles, _, ent, w, h = combined_load(rom)
    pals = combined_palettes(rom)
    img = Image.new('RGB', (w * 8, h * 8))
    px = img.load()
    for idx, e in enumerate(ent):
        c, r = idx % w, idx // w
        t, hf, vf, p = e & 1023, e >> 10 & 1, e >> 11 & 1, e >> 12
        for y in range(8):
            for x in range(8):
                sx, sy = (7 - x) if hf else x, (7 - y) if vf else y
                v = tiles[t][sy * 4 + sx // 2] >> (4 * (sx & 1)) & 15
                px[c * 8 + x, r * 8 + y] = pals[p][v] if v else (0, 0, 0)
    return img


def combined_art(rom):
    """The combined title layer with the approved official English logo over the original GSD logo box."""
    img = combined_decode(rom)
    with Image.open(ROOT / 'assets/title-logo-review/official-logo.png') as source:
        art = source.convert('RGBA').resize((COMBINED_ART[2], COMBINED_ART[3]), Image.Resampling.LANCZOS)
    px = img.load()
    x0, y0, bw, bh = COMBINED_BOX
    for y in range(y0, y0 + bh):  # drop the Japanese logo so it can't show through the art's transparent parts
        for x in range(x0, x0 + bw):
            px[x, y] = (0, 0, 0)
    for y in range(art.height):
        for x in range(art.width):
            r, g, b, a = art.getpixel((x, y))
            if a >= 128:
                # (1,1,1) keeps an opaque black pixel from becoming the transparent sentinel
                px[COMBINED_ART[0] + x, COMBINED_ART[1] + y] = (r, g, b) if (r, g, b) != (0, 0, 0) else (1, 1, 1)
    return img


def encode_combined(rom, img):
    """-> (tiles, map) for group 0, changing only 8x8 cells inside COMBINED_BOX."""
    orig_tiles, hdr, orig_ent, w, h = combined_load(rom)
    pals = combined_palettes(rom)
    px, opx = img.convert('RGB').load(), combined_decode(rom).load()
    tiles, index = list(orig_tiles), {bytes(t): i for i, t in enumerate(orig_tiles)}
    ent, x0, y0, bw, bh = list(orig_ent), *COMBINED_BOX

    def dist(a, b):
        return sum((x - y) ** 2 for x, y in zip(a, b))

    for r in range(h):
        for c in range(w):
            if c * 8 + 8 <= x0 or c * 8 >= x0 + bw or r * 8 + 8 <= y0 or r * 8 >= y0 + bh:
                continue
            cell = [px[c * 8 + x, r * 8 + y] for y in range(8) for x in range(8)]
            if cell == [opx[c * 8 + x, r * 8 + y] for y in range(8) for x in range(8)]:
                continue
            if not any(v != (0, 0, 0) for v in cell):
                ent[r * w + c] = 0
                continue
            p = COMBINED_LOGO_PAL  # one palette, so the logo dims and lights with the menu cursor as a whole
            idx = [0 if rgb == (0, 0, 0) else min(range(1, 16), key=lambda i: dist(pals[p][i], rgb)) for rgb in cell]
            t = bytes(idx[i] | idx[i + 1] << 4 for i in range(0, 64, 2))
            if t not in index:
                index[t] = len(tiles)
                tiles.append(t)
            ent[r * w + c] = index[t] | p << 12
    assert len(tiles) <= 0x200, 'combined logo needs %d tiles (512 max)' % len(tiles)
    return b''.join(tiles), hdr + struct.pack('<%dH' % len(ent), *ent)


if __name__ == '__main__':
    import textmap as tm
    decode(tm.rom()).save(ROOT / 'work/title_logo_jp.png')
    print('palettes', used_palettes(tm.rom()))
