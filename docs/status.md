# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 9 - v1.1 prepared and publication authorized (D8); v1.0 remains the published release until upload completes.
- **Done:** script translated + reviewed (514 lines, lint clean); build-time VWF; graphics: logo, copyright, ticker,
  pilot/MS/stage/shop names, CHALLENGE fragments (`docs/re/graphics.md`); staff roll (`tools/credits.py`), checked
  in-game from the arcade ending (god mode: `tools/lua/poke16.lua` POKE_ADDR=0x03000D04 POKE_VAL=10240; ending state
  `work/qa/ending/s008400.mss`, local). Repo follows fan-translation-template (README, rom.sha1, docs).
- **Issue #1 fixed locally (2026-12-03):** user approved official English-site logo (D7); compiled into `assets/title_logo_en.png`. Corrected the title encoder/decoder's off-by-one tile index (archive includes tile 0). Final artwork uses 407/512 tile slots and original palettes. Source, provenance, approved mockup, and actual in-game screenshots: `assets/title-logo-review/`.
- **Validation:** 11 tests passed (including regression that failed before the tile-index fix); cold-boot title and MAIN MENU smoke passed. Title tiles and all 600 map entries match captured VRAM. Independent title visual QA passed; palette conversion is darker than browser mockup. Evidence: `work/qa/issue-1/title-fixed/`, `menu-settled/`; routes: `tools/routes/title.txt`, `title-menu.txt`.
- **Current build:** `build/gsd_en.gba`, 16 MiB, rebuilt 2026-12-03 10:10:50 AEDT (2026-12-02 23:10:50 UTC), SHA-1 `799c9840a537e94afffb6573e94767b2c22cf08a`, CRC32 `20971CD4`.
- **v1.1 release prepared:** `tools/release.py --version 1.1` passed 11 tests, all three cold-boot smoke routes, hash-bound visual QA, script-region Japanese scan, and BPS reapplication verification. ZIP contains only BPS + README. BPS SHA-1 `b81243c1a1ba913f9deee7cc975ba16338c306ee`; notes `docs/releases/v1.1.md`. Release captures match reviewed captures exactly. Existing CHALLENGE coverage limitation remains disclosed.
- **Next:** finish authorized v1.1 publication; verify CHALLENGE missions 2-10.
- **Open bugs:** GitHub #1 remains open until this local fix is pushed/merged. CHALLENGE missions 2-10 not seen in-game (locked until cleared); listed in the release README.
- **Waiting on the user:** nothing; push and publication explicitly authorized.
- Translation sources: `script/t*.json` (edit en there); `script/tm_norm.tsv` + `tools/tl_templates.py` regenerate them.
