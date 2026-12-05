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
