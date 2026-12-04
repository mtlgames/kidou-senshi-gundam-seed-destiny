# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 9 - [v1.1 published on GitHub Releases](https://github.com/mtlgames/kidou-senshi-gundam-seed-destiny/releases/tag/v1.1) on 2026-12-03 AEDT (2026-12-02 23:13:06 UTC), tag commit `65d5232`, patched CRC32 `20971CD4`.
- **Done:** script translated + reviewed (514 lines, lint clean); build-time VWF; graphics: logo, copyright, ticker,
  pilot/MS/stage/shop names, CHALLENGE fragments (`docs/re/graphics.md`); staff roll (`tools/credits.py`), checked
  in-game from the arcade ending (god mode: `tools/lua/poke16.lua` POKE_ADDR=0x03000D04 POKE_VAL=10240; ending state
  `work/qa/ending/s008400.mss`, local). Repo follows fan-translation-template (README, rom.sha1, docs).
- **Issue #1 fixed and closed (2026-12-03):** user approved official English-site logo (D7); compiled into `assets/title_logo_en.png`. Corrected the title encoder/decoder's off-by-one tile index (archive includes tile 0). Final artwork uses 407/512 tile slots and original palettes. Source, provenance, approved mockup, and actual in-game screenshots: `assets/title-logo-review/`.
- **Validation:** 13 tests passed (including regressions that the combined title only rewrites the GSD logo box and that long stage names stay inside the visible 120 px). Cold-boot title and MAIN MENU smoke passed. Issue #1 title tiles and all 600 map entries match captured VRAM; independent title visual QA passed; palette conversion is darker than the browser mockup. Evidence: `work/qa/issue-1/title-fixed/`, `menu-settled/`; routes: `tools/routes/title.txt`, `title-menu.txt`.
- **Issue #2 (open, partly fixed 2026-12-05):**
  - Combined GSD + Battle Assault title: archive group 0 items 13 (tiles) / 14 (map), palettes 0.5/0.6; `tools/logo.py` `encode_combined` replaces the Japanese GSD logo at (8,14) 163x59 with the approved official English art at (8,15) 163x56, leaving the Battle Assault logo untouched. Preview: `work/qa/issue-2/built_combined.png`. In-game QA needs a save with the shop's "US GUNDAM SEED" item.
  - Stage names: the 128px plate is placed at x=120, so only 120px are visible; `stage_plate` now squeezes names wider than 120px into the visible area. Longest names: "Onogoro Island(Night)" 126px, "North African Desert" 123px.
  - Training menu values: still Japanese. The values are pre-rendered 32x8 strips in a standalone Le bank at ROM 0x70648C (6016 bytes, 47 rows), loaded to 0x03001BB0 and uploaded to BG/OBJ tiles. Row 34 is する; the menu's row table is not yet mapped. `docs/re/graphics.md` has the addresses and probes.
- **Current build:** `build/gsd_en.gba`, 16 MiB, rebuilt 2026-12-05 09:12:36 AEDT (2026-12-04 22:12:36 UTC), SHA-1 `81da6a3788e97d369dab75c8e05f79b30f1938d4`, CRC32 `297DED64`.
- **Next:** verify the combined title in-game (ask the user for a save with the bonus game unlocked), map the training menu row table, and re-check stage names in-game.
- **Open bugs:** issue #2 training menu values remain untranslated; the combined title asset is patched but not yet seen in-game. CHALLENGE missions 2-10 not seen in-game (locked until cleared); listed in the release README.
- **Waiting on the user:** a save with "US GUNDAM SEED" bought from the shop (or the unlock flag) to QA the combined title screen. Nothing else.
- **v1.1 release verified:** `tools/release.py --version 1.1` passed 11 tests, all three cold-boot smoke routes, hash-bound visual QA, script-region Japanese scan, and BPS reapplication verification. ZIP contains only BPS + README. BPS SHA-1 `b81243c1a1ba913f9deee7cc975ba16338c306ee`; notes `docs/releases/v1.1.md`. Release captures match reviewed captures exactly. Downloaded both published assets and confirmed they are byte-identical to local artifacts. Existing CHALLENGE coverage limitation remains disclosed.
- **Next:** verify CHALLENGE missions 2-10; address new player reports.
- **Open bugs:** CHALLENGE missions 2-10 not seen in-game (locked until cleared); listed in the release README. GitHub #1 automatically closed when its fix reached main.
- **Waiting on the user:** nothing.
- Translation sources: `script/t*.json` (edit en there); `script/tm_norm.tsv` + `tools/tl_templates.py` regenerate them.
