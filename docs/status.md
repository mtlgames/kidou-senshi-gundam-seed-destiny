# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 9 - [v1.3 published on GitHub Releases](https://github.com/mtlgames/kidou-senshi-gundam-seed-destiny/releases/tag/v1.3)
  on 2026-12-06 AEDT (2026-12-06 02:42:04 UTC), tag commit `9fcb7a9`, patched CRC32 `9E8F0CB9` (TRAINING MENU wording fix).
- **v1.3 (TRAINING MENU wording):** v1.2 mapped the values to the wrong JP words (USE for 立ち, COM (GUARD/GRAB/NORMAL)
  for COM よわい/ふつう/つよい, AUTO for オールガード, SOFT/GRAB/MID/HARD for うけみ なし/ランダム/まえ/うしろ, blank
  THRUSTER むげん). Fixed from the game's sprite frames (ROM 0x0C0EE0 table, frames 3-21): ACTION (STAND/CROUCH/JUMP/
  COM (WEAK/NORMAL/STRONG)), GUARD (OFF/AUTO GUARD/ALL GUARD/COUNTER), TECH = うけみ breakfall (NONE/RANDOM/NORMAL/
  FWD/BACK), HP/PS (NORMAL/RECOVER), THRUSTER (NORMAL/INF.). `tests/test_menu.py` checks regions against the frames.
  Wording ruling D10.
- **Done in v1.2:** stage-name plates squeeze names wider than the visible 120 px; combined GSD + Battle Assault title
  uses the approved English logo (`tools/logo.py` `encode_combined`, archive group 0 items 13/14, palettes 0.5/0.6).
- **Issue #2 follow-up (2026-12-07, unreleased):** reporter's bonus save = `work/states/issue2_bonus.sav` (their
  emulator's EEPROM order; `issue2_bonus_mesen.sav` = every 8-byte word reversed, what Mesen loads). Combined title
  now seen in game and fixed: the JP logo showed through the English art (box now cleared first) and palette 3 was
  read from item 6 half 0 instead of half 1 (wrong colours); logo cells use palette 3 only. Both cursor states
  checked JP | EN (`tools/routes/combined-title.txt`). CHALLENGE: 'line' rows moved 6 px right (ran into the
  "N/10" counter, reporter shot of missions 2/3), LEVEL label 3 px left (touched AIR). Mission 1 checked in game;
  missions 2-10 still unseen (this save has no clears; pinning 0x0200800A, the mission number, hangs the load).
  Needs a v1.4 release once the user says so.
- **Validation:** 15 tests passed. `tools/release.py --version 1.3` passed: cold-boot, title and title-menu smokes;
  visual-QA gate: `work/qa/v1.3/` (2 training sheets, every option JP | EN, both ok); the issue-1 and v1.2 manifests
  waived for this build (only `tools/menu.py` changed since v1.2); 0 Japanese runs; BPS made and re-verified.
- **Current build:** `build/gsd_en.gba`, 16 MiB, rebuilt 2026-12-06, SHA-1
  `36634e36814bfc81d2835b1eec72e143c83386fb`, CRC32 `9E8F0CB9`.
- **v1.3 release:** ZIP holds BPS + README only; BPS SHA-1 `e17e401b7492cdc69ef650853ac5bb3de408833f`; notes
  `docs/releases/v1.3.md`; patched hashes in `README.md`. Both published assets were downloaded back and are
  byte-identical to the local artifacts (BPS `e17e401b…`, ZIP `d00e053a…`).
- **v1.4 (2026-12-07):** the issue #2 follow-up above. Build SHA-1 `d713229e5880166e065ebe1247fdc0746bc0565b`,
  CRC32 `C70509EB`; BPS SHA-1 `8bb95007738a719e21e9a13dc4b0680ef2aca46d`; notes `docs/releases/v1.4.md`;
  visual QA `work/qa/v1.4/` (3 sheets ok), older manifests waived for this build. Published 2026-12-07 09:57:22 UTC
  (https://github.com/mtlgames/kidou-senshi-gundam-seed-destiny/releases/tag/v1.4); both assets downloaded back,
  byte-identical. Replied on issue #2 asking for a mission 2+ screenshot or a save with clears; issue left open.
  Pushing needs gh account `minhnhattonthat` active (`nathantonsoniq` gets 403).
- **Issue #2, 2nd follow-up (2026-12-08, unreleased):** reporter sent a save with every mission cleared
  (`work/states/issue2_v14clears.sav`; `_mesen.sav` = 8-byte words reversed, same as before) and a shot of the
  untranslated corrupt-save screen. All 10 CHALLENGE missions now seen JP | EN (`work/qa/issue-2/chal-missions/`);
  AIR label moved 2 px right (ran into BACK in mission 10, 1 px from LEVEL). "1 5-hit" (mission 8) is the game's
  own digit spacing, same in JP. Corrupt-save picture translated (`tools/savefail.py`, graphics.md #11), seen in game
  with `work/states/corrupt_mesen.sav` (one byte flipped). Build SHA-1 `51243539302fb4ce942a6e74f0a21d36b5e0528a`,
  16 tests, smoke ok.
- **v1.5 (2026-12-08):** the follow-up above. CRC32 `A520A8EF`; BPS SHA-1 `b7b81b05a3b45e13c5045cd0c848d10dcbdba561`;
  notes `docs/releases/v1.5.md`; visual QA `work/qa/v1.5/` (3 sheets ok), older manifests waived. Published
  (https://github.com/mtlgames/kidou-senshi-gundam-seed-destiny/releases/tag/v1.5); assets downloaded back,
  byte-identical. Replied on issue #2 (thanked reporter); issue left open.
- **Next:** QA flagged "BERSERK BACK" for バーサク後 (likely "after Berserk"); wording check.
- **Open bugs:** none known.
- **Shop POINTS hunt (2026-12-05):** not found. Shop text object 0x03000CF8, string index at 0x03000D30; the
  "not enough points" string is index 14, written at 0x08031DC4. Purchase/message selection runs around 0x0804B5xx
  and 0x0804EC70; the shop help/item table is IWRAM 0x03000FA0. The total digit is OAM entry 67 (initial page) / 70
  (US page), tile 828 for 0. Writing 0x03000FA0 and 0x03000C00-0x03000FFF did not change it; the EEPROM save is not
  stored raw in EWRAM/IWRAM.
- Translation sources: `script/t*.json` (edit en there); `script/tm_norm.tsv` + `tools/tl_templates.py` regenerate them.
