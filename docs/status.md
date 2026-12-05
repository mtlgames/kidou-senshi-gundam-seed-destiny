# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 9 - [v1.1 published on GitHub Releases](https://github.com/mtlgames/kidou-senshi-gundam-seed-destiny/releases/tag/v1.1) on 2026-12-03 AEDT (2026-12-02 23:13:06 UTC), tag commit `65d5232`, patched CRC32 `20971CD4`.
- **Done:** script translated + reviewed (514 lines, lint clean); build-time VWF; graphics: logo, copyright, ticker,
  pilot/MS/stage/shop names, CHALLENGE fragments (`docs/re/graphics.md`); staff roll (`tools/credits.py`), checked
  in-game from the arcade ending (god mode: `tools/lua/poke16.lua` POKE_ADDR=0x03000D04 POKE_VAL=10240; ending state
  `work/qa/ending/s008400.mss`, local). Repo follows fan-translation-template (README, rom.sha1, docs).
- **Issue #1 fixed and closed (2026-12-03):** user approved official English-site logo (D7); compiled into `assets/title_logo_en.png`. Corrected the title encoder/decoder's off-by-one tile index (archive includes tile 0). Final artwork uses 407/512 tile slots and original palettes. Source, provenance, approved mockup, and actual in-game screenshots: `assets/title-logo-review/`.
- **Validation:** 14 tests passed (including regressions that the combined title only rewrites the GSD logo box, long stage names stay inside the visible 120 px, and the TRAINING MENU bank replaces only the expected strips). Cold-boot title and MAIN MENU smoke passed. Issue #1 title tiles and all 600 map entries match captured VRAM; independent title visual QA passed; palette conversion is darker than the browser mockup. Evidence: `work/qa/issue-1/title-fixed/`, `menu-settled/`; routes: `tools/routes/title.txt`, `title-menu.txt`.
- **Issue #2 (open, nearly fixed 2026-12-05):**
  - Combined GSD + Battle Assault title: archive group 0 items 13 (tiles) / 14 (map), palettes 0.5/0.6; `tools/logo.py` `encode_combined` replaces the Japanese GSD logo at (8,14) 163x59 with the approved official English art at (8,15) 163x56, leaving the Battle Assault logo untouched. Preview: `work/qa/issue-2/built_combined.png`. In-game QA still needs a save with the shop's "US GUNDAM SEED" item.
  - Stage names: the 128px plate is placed at x=120, so only 120px are visible; `stage_plate` now squeezes names wider than 120px into the visible area. Longest names: "Onogoro Island(Night)" 126px, "North African Desert" 123px.
  - TRAINING MENU values: corrected. Label `STANCE` (was ARMORED); GUARD value `OFF` (the `する` option); HP/PS ARMOR use `RECOVER`/`NORMAL`; GRAB no longer shows two SOFT values; `NORMAL` is scaled in the 32px slot rather than tight. Options: CROUCH, JUMP, COM (GUARD/GRAB/NORMAL), USE, OFF, AUTO GUARD, COUNTER, SOFT, MID, HARD, NORMAL, GRAB. In-game: `work/qa/issue-2/menu12/`.
- **Current build:** `build/gsd_en.gba`, 16 MiB, rebuilt 2026-12-05 20:42:26 AEDT, SHA-1 `b361a11e0bcd7b8474b5b2f021eaee7ad5a80f39`, CRC32 `45B4BC7A`.
- **Next:** verify the combined title in-game; a save with the bonus game unlocked is still needed. The official USA Battle Assault ROM is at `rom/Mobile Suit Gundam Seed - Battle Assault (USA).gba`; its English menu bank is at 0x704004 (Le, 7008 bytes) and was used to confirm the menu wording, though the GSD menu uses its own Japanese bank layout.
- **Shop POINTS hunt (2026-12-05):** not found. Shop text object 0x03000CF8, string index at 0x03000D30; the "not enough points" string is index 14, written at 0x08031DC4. Purchase/message selection runs around 0x0804B5xx and 0x0804EC70; the shop help/item table is IWRAM 0x03000FA0. The total digit is OAM entry 67 (initial page) / 70 (US page), tile 828 for 0. Writing the 0x03000FA0 table and 0x03000C00-0x03000FFF did not change it. The EEPROM save is not stored raw in EWRAM/IWRAM.
- **Open bugs:** issue #2 combined-title asset is patched but not yet seen in-game; CHALLENGE missions 2-10 not seen in-game (locked until cleared); listed in the release README.
- **Waiting on the user:** a save with "US GUNDAM SEED" bought from the shop (or the shop points address) to QA the combined title screen. Nothing else.
- **v1.1 release verified:** `tools/release.py --version 1.1` passed 11 tests, all three cold-boot smoke routes, hash-bound visual QA, script-region Japanese scan, and BPS reapplication verification. ZIP contains only BPS + README. BPS SHA-1 `b81243c1a1ba913f9deee7cc975ba16338c306ee`; notes `docs/releases/v1.1.md`. Release captures match reviewed captures exactly. Downloaded both published assets and confirmed they are byte-identical to local artifacts. Existing CHALLENGE coverage limitation remains disclosed.
- **Next:** verify CHALLENGE missions 2-10; address new player reports.
- **Open bugs:** CHALLENGE missions 2-10 not seen in-game (locked until cleared); listed in the release README. GitHub #1 automatically closed when its fix reached main.
- **Waiting on the user:** nothing.
- Translation sources: `script/t*.json` (edit en there); `script/tm_norm.tsv` + `tools/tl_templates.py` regenerate them.
