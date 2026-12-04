import sys
from pathlib import Path
import struct

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import logo
import textmap


def test_new_logo_tile_uses_its_actual_vram_index():
    """The title loads the archive at tile 0, without an extra blank tile."""
    rom = textmap.rom()
    art = Image.new('RGB', (240, 160))
    art.putpixel((0, 0), (248, 248, 248))
    tiles, tilemap = logo.encode(rom, art)
    entry = struct.unpack_from('<H', tilemap, 16)[0]
    tile = entry & 0x3ff
    assert tile * 32 + 32 <= len(tiles), 'map points past the tile archive'
    packed = tiles[tile * 32:(tile + 1) * 32]
    assert packed[0] & 15 != 0, 'visible pixel points to a blank tile'
    assert packed[0] >> 4 == 0 and packed[1:] == bytes(31)
    assert logo.palettes(rom)[entry >> 12][packed[0] & 15] == (248, 248, 248)


def test_combined_title_only_rewrites_the_gsd_logo():
    """The Battle Assault logo and every cell outside the GSD logo box stay untouched."""
    rom = textmap.rom()
    _, _, orig_ent, w, h = logo.combined_load(rom)
    tiles, tilemap = logo.encode_combined(rom, logo.combined_art(rom))
    ent = struct.unpack_from('<%dH' % (w * h), tilemap, 16)
    assert len(tiles) <= 512 * 32
    for i, (old, new) in enumerate(zip(orig_ent, ent)):
        if (i // w) * 8 >= logo.COMBINED_BOX[1] + logo.COMBINED_BOX[3]:
            assert old == new, 'cell %d below the GSD logo changed' % i
    assert any(old != new for old, new in zip(orig_ent, ent)), 'GSD logo was not rewritten'
