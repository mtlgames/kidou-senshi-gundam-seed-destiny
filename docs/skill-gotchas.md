# Skill gotchas

- 2026-12-03, `references/emulator-qa.md`: this game's `tools/routes/boot.txt` ends in the attract battle, despite its title-screen comment. Use `tools/routes/title.txt` to exit the demo and inspect the title from cold boot.
- 2026-12-03, `references/platform-gba.md`: title archive 2.13 includes blank tile 0 and loads at BG1 VRAM 0x06008000, not tile 1. A cold-boot VRAM dump showed every tile at `0x8000 + index*32`; adding 1 in `tools/logo.py` scrambled replacement tiles. Verify each graphics bank's base independently; staff-roll assumptions are not evidence for the title.
