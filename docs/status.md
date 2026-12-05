# Status

Updated at the end of every session. Keep it to what the next session needs; history is in git.

- **Phase:** 9 - [v1.2 published on GitHub Releases](https://github.com/mtlgames/kidou-senshi-gundam-seed-destiny/releases/tag/v1.2)
  on 2026-12-06 AEDT (2026-12-05 21:53:24 UTC), tag commit `e82597c`, patched CRC32 `45B4BC7A`.
- **Done since v1.1:** TRAINING MENU fully translated (`tools/menu.py`, bank ROM 0x70648C, wording from the official USA Battle
  Assault bank 0x704004): STANCE, GUARD (OFF/AUTO GUARD/COUNTER), GRAB (SOFT/MID/HARD/NORMAL), HP/PS ARMOR
  (RECOVER/NORMAL), USE, THRUSTER. Stage-name plates squeeze names wider than the visible 120 px (Onogoro
  Island(Night), North African Desert). Combined GSD + Battle Assault title uses the approved English logo
  (`tools/logo.py` `encode_combined`, archive group 0 items 13/14, palettes 0.5/0.6).
- **Issue #2 (open, waiting on the user):** all three reported symptoms are fixed in v1.2; the combined title still
  needs a save with "US GUNDAM SEED" bought from the shop before it can be seen in game.
- **Validation:** 14 tests passed. `tools/release.py --version 1.2` passed: cold-boot, title and title-menu smokes;
  visual-QA gate (7 sheets from this build, all ok, evidence in `work/qa/v1.2/`); the issue-1 manifest waived for this
  build (same title and MAIN MENU scenes re-toured in the v1.2 tour); 0 Japanese runs in the script region; BPS made
  and re-verified against the release build. The reviewer also booted the JP ROM to confirm the remaining Japanese
  menu labels are original.
- **Current build:** `build/gsd_en.gba`, 16 MiB, rebuilt 2026-12-06, SHA-1
  `b361a11e0bcd7b8474b5b2f021eaee7ad5a80f39`, CRC32 `45B4BC7A`.
- **v1.2 release:** ZIP holds BPS + README only; BPS SHA-1 `0903728992ea0eec87f9d9d0660f9a226743b686`; notes
  `docs/releases/v1.2.md`; patched hashes in `README.md`. Both published assets were downloaded back and are
  byte-identical to the local artifacts (BPS `09037289…`, ZIP `b23b8d42…`).
- **Next:** verify the combined title in game once a bonus-game save exists; verify CHALLENGE missions 2-10.
- **Open bugs:** issue #2 (combined title unseen in game); CHALLENGE missions 2-10 not seen in game (locked until
  cleared); both disclosed in the release README.
- **Waiting on the user:** a save with "US GUNDAM SEED" bought from the shop (or the shop points address).
- **Shop POINTS hunt (2026-12-05):** not found. Shop text object 0x03000CF8, string index at 0x03000D30; the
  "not enough points" string is index 14, written at 0x08031DC4. Purchase/message selection runs around 0x0804B5xx
  and 0x0804EC70; the shop help/item table is IWRAM 0x03000FA0. The total digit is OAM entry 67 (initial page) / 70
  (US page), tile 828 for 0. Writing 0x03000FA0 and 0x03000C00-0x03000FFF did not change it; the EEPROM save is not
  stored raw in EWRAM/IWRAM.
- Translation sources: `script/t*.json` (edit en there); `script/tm_norm.tsv` + `tools/tl_templates.py` regenerate them.
