# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 9 - [v1.1 published on GitHub Releases](https://github.com/mtlgames/kidou-senshi-gundam-seed-destiny/releases/tag/v1.1) on 2026-12-03 AEDT (2026-12-02 23:13:06 UTC), tag commit `65d5232`, patched CRC32 `20971CD4`.
- **Done:** script translated + reviewed (514 lines, lint clean); build-time VWF; graphics: logo, copyright, ticker,
  pilot/MS/stage/shop names, CHALLENGE fragments (`docs/re/graphics.md`); staff roll (`tools/credits.py`), checked
  in-game from the arcade ending (god mode: `tools/lua/poke16.lua` POKE_ADDR=0x03000D04 POKE_VAL=10240; ending state
  `work/qa/ending/s008400.mss`, local). Repo follows fan-translation-template (README, rom.sha1, docs).
- **Issue #1 fixed and closed (2026-12-03):** user approved official English-site logo (D7); compiled into `assets/title_logo_en.png`. Corrected the title encoder/decoder's off-by-one tile index (archive includes tile 0). Final artwork uses 407/512 tile slots and original palettes. Source, provenance, approved mockup, and actual in-game screenshots: `assets/title-logo-review/`.
- **Validation:** 11 tests passed (including regression that failed before the tile-index fix); cold-boot title and MAIN MENU smoke passed. Title tiles and all 600 map entries match captured VRAM. Independent title visual QA passed; palette conversion is darker than browser mockup. Evidence: `work/qa/issue-1/title-fixed/`, `menu-settled/`; routes: `tools/routes/title.txt`, `title-menu.txt`.
- **Current build:** `build/gsd_en.gba`, 16 MiB, rebuilt 2026-12-03 10:10:50 AEDT (2026-12-02 23:10:50 UTC), SHA-1 `799c9840a537e94afffb6573e94767b2c22cf08a`, CRC32 `20971CD4`.
- **v1.1 release verified:** `tools/release.py --version 1.1` passed 11 tests, all three cold-boot smoke routes, hash-bound visual QA, script-region Japanese scan, and BPS reapplication verification. ZIP contains only BPS + README. BPS SHA-1 `b81243c1a1ba913f9deee7cc975ba16338c306ee`; notes `docs/releases/v1.1.md`. Release captures match reviewed captures exactly. Downloaded both published assets and confirmed they are byte-identical to local artifacts. Existing CHALLENGE coverage limitation remains disclosed.
- **Next:** verify CHALLENGE missions 2-10; address new player reports.
- **Open bugs:** CHALLENGE missions 2-10 not seen in-game (locked until cleared); listed in the release README. GitHub #1 automatically closed when its fix reached main.
- **Waiting on the user:** nothing.
- Translation sources: `script/t*.json` (edit en there); `script/tm_norm.tsv` + `tools/tl_templates.py` regenerate them.
