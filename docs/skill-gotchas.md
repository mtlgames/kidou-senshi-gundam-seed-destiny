# Skill gotchas

- 2026-12-03, `references/emulator-qa.md`: this game's `tools/routes/boot.txt` ends in the attract battle, despite its title-screen comment. Use `tools/routes/title.txt` to exit the demo and inspect the title from cold boot.
- 2026-12-03, `references/platform-gba.md`: title archive 2.13 includes blank tile 0 and loads at BG1 VRAM 0x06008000, not tile 1. A cold-boot VRAM dump showed every tile at `0x8000 + index*32`; adding 1 in `tools/logo.py` scrambled replacement tiles. Verify each graphics bank's base independently; staff-roll assumptions are not evidence for the title.
- 2026-12-07, `references/emulator-qa.md`: a player's GBA EEPROM .sav (512 B) came in the other byte order from Mesen's: every 8-byte word reversed ("SEED" read "DEES"). Mesen booted it as a blank save without any error. Reverse each 8-byte block before `--sav`, and check that a known string in the save lines up.
- 2026-12-07, `references/graphics.md`: when pasting replacement art with transparency over a decoded original layer, clear the old logo's box first. Otherwise the old art shows through the gaps, and the preview hid that because nobody compared it in game.
