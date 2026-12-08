# Graphics text survey

Sources found with `tools/dumpblocks.py` (every Le block -> work/blocks) + `vramfind.py`, catalogued with
`tools/strips.py GROUP OUT.png --sw W --sh H --pal <dump>.pal.bin --pal-index 16+objpal`. Rebuilt items go through
the archive override (asm ArcLookup + build.py OVERRIDE table); generator: `tools/gfx.py`, preview
`tools/gfx_preview.py`.

| # | Screen(s) | What | Source | Format / notes | Status |
|---|---|---|---|---|---|
| 1 | title | logo 機動戦士 ガンダム + ruby シード デスティニー | arc 2.13 tiles, 2.14 map (30x20), 2.15 pal | official English-site logo compiled by tools/logo_gen.py; tools/logo.py uses zero-based tile indices (2.13 includes blank tile 0, loads at 0x06008000); 407/512 tiles, original palettes | issue #1 fixed; official ruby approved D7; cold boot `work/qa/issue-1/title-fixed/` |
| 1b | title | ©創通エージェンシー・サンライズ・毎日放送 | arc 2.6 sprites, tiles 0x86-0xC1 | ink 1 / shadow 2 | done |
| 1c | combined title | GSD + Battle Assault logos | arc 0.13 tiles, 0.14 map (30x20), palettes 0.5 / 0.6 | GSD logo box (8,14,163,59); `tools/logo.py` `encode_combined` draws the approved official art at (8,15,163,56); Battle Assault logo untouched | issue #2, asset previewed, in-game QA pending |
| 2 | main menu | mode description ticker (9 lines) | arc 3.29 map + 3.28 tiles, 3.32 map + 3.31 tiles | tools/ticker.py | done |
| 3 | MS SELECT, COMMAND SELECT, VS, win quote, RESULT | pilot name plates (28) | arc 4.82-4.109 | 104x8 row; widths table x55 copies | done |
| 4 | MS SELECT, COMMAND SELECT, MS SETTING, VS, NEXT STAGE | MS names (30) | arc 7.20-7.49 | name = tiles 14-27; widths table x55 | done |
| 5 | NEXT STAGE | stage names (25) | arc 4.112-4.136 | 128x16, 4 sprites | done |
| 6 | SHOP | item names (62) | arc 20.12-20.73 | 96x16, 3 sprites, bg 5 | done |
| 7 | VS link | 接続中…… | script 0C7330 | dialogue engine | done |
| 9 | ending | staff roll (6 pages, katakana names) | arc 12.10-12.21 (tiles/map pairs, pal 12.9) | tools/credits.py, Western order, Hepburn | done |
| 8 | CHALLENGE pause | mission text (e.g. 3HITコンボを決めろ!) | sheet ROM 0x704A2C (Le, ref 0x027304; decoded into IWRAM 0x03001BB0, cannot grow) + frame bank table 0x0BB370 (56 sprite frames); composer 0x08027F48.., command lists per MS (Le, table 0x1792D0) advance x via jump table 0x0282E0 | tools/chal.py; all 10 missions checked JP / EN in game (`work/qa/issue-2/chal-missions/`, reporter's save with clears; MISSION SELECT + left/right on the pause menu) | done |
| 11 | corrupt save (cold boot, EEPROM check fails) | セーブデータが壊れました baked into the picture | arc 0.15 tiles (VRAM tile 1 up: map tile n = block tile n-1), 0.16 map (30x20, 16-byte header), 0.17 palettes (8) | tools/savefail.py: line painted white, English in the dialogue font; the tile block must not grow (474 tiles; +64 blanked the screen), new tiles reuse the ones the JP line freed | done, in game `work/qa/issue-2/savefail/` (save with one byte flipped) |
| 10 | TRAINING MENU | values (する / しゃがみ / ジャンプ / オートガード / カウンター / よわい / つよい / ふつう...) | standalone Le bank ROM 0x70648C (6016 bytes, continuous 32x8 word chunks) loaded to IWRAM 0x03001BB0 at frame 9516; labels and values are OBJ sprite frames, pointer table ROM 0x0C0EE0 (frame 0 labels, frames 3-21 values; obj = y, shape (0x4040 32x8, 0x0040 16x8, 0 8x8), tile, x): 立ち 91, しゃがみ 95, ジャンプ 99, COM よわい/ふつう/つよい/とてもつよい 103/111/119/127, しない 136, オートガード 140 (48px), オールガード 146 (48px), カウンター 152 (40px), なし 157, うしろ 161, まえ 165 (16px), ランダム 167, ふつう 171, かいふく 175, つうじょう 179 (40px), むげん 184 | tools/menu.py rewrites those windows (ACTION, GUARD, TECH = うけみ breakfall; tests/test_menu.py checks them against the frames) and rebuilds the bank; wording mostly from the official English bank 0x704004; pointer literal 0x25B28 patched; shots `work/qa/issue-2/menu12/` | done |

States: work/states/mainmenu.mss, shop.mss, winquote.mss, fight_start.mss; survey tours work/qa/survey/m1-m8
(cursor routes from mainmenu.mss, see tools/routes/). Challenge pause: work/qa/survey/m5/s001560.mss + START.
