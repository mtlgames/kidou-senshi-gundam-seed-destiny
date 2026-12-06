import struct
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import le
import menu
import textmap


def test_menu_bank_replaces_the_japanese_value_strips():
    rom = textmap.rom()
    old = le.decompress(rom, menu.BANK)[0]
    blob, patches = menu.build(rom, 0x900000)
    new = le.decompress(blob, 0)[0]
    expected = bytearray(old)
    for off, text, tiles, tight in menu.REGIONS:
        want = menu.strip(text, tiles, tight)
        assert len(want) == tiles * 32
        expected[off * 32:(off + tiles) * 32] = want
    assert new == bytes(expected)
    assert new != old
    assert patches == [(menu.LITERAL, struct.pack('<I', 0x08900000))]


def test_regions_are_the_value_frames_and_do_not_overlap():
    rom = textmap.rom()
    frames = {}  # first tile -> width in tiles, from the value sprite frames 3..21 (pointer table 0x0C0EE0)
    for i in range(3, 22):
        a = struct.unpack_from('<I', rom, 0x0C0EE0 + 4 * i)[0] - 0x08000000
        objs = [struct.unpack_from('<4H', rom, a + 2 + 8 * k) for k in range(struct.unpack_from('<H', rom, a)[0])]
        frames[objs[0][2]] = sum({0x4040: 4, 0x0040: 2, 0: 1}[shape] for _, shape, _, _ in objs)
    values = {off: tiles for off, _, tiles, _ in menu.REGIONS if off >= 91}
    assert values == frames
    spans = sorted((off, off + tiles) for off, _, tiles, _ in menu.REGIONS)
    assert all(a[1] <= b[0] for a, b in zip(spans, spans[1:]))
