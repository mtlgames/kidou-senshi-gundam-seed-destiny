# Issue #1 logo review

Prepared 2026-12-03 for [issue #1](https://github.com/mtlgames/kidou-senshi-gundam-seed-destiny/issues/1).
Approved by the user on 2026-12-03 (D7). `tools/logo_gen.py` compiles the official source into `assets/title_logo_en.png`, which the build consumes.

- Source page: https://en.gundam-official.com/seed/destiny/
- Original PNG: https://en.gundam-official.com/seed/destiny/img/common/logo/logo.png
- `official-logo.png`: unchanged downloaded artwork, 378×130 RGBA.
- Source SHA-256: `ef68c0cbb425bdf844d8d0c487e23f1f26a5cb4491e1444f7decef1955a63f1c`.
- This official English-site design uses English GUNDAM lettering and retains Japanese ruby above DESTINY, as approved in the preview.
- `background.png`: existing local BG0 capture from `work/qa/title2/bg0.png`.
- `current.png`: reporter's v1.0 screenshot, GitHub attachment `e611906b-43d4-4339-854d-6f78d4506fc8`.
- `index.html`: browser review with original source, before/after at 2× and native resolution.
- `mockup-240x160.png`: canvas export. Official logo placed at (4, 3), sized 232×80; the lower 68 rows come from the reporter's screenshot to preserve the prompt and copyright.
- `review.png`: browser screenshot of the review page.

The original review mockup uses browser resampling and transparency, without generated or retyped lettering.
It remains a historical pre-injection mockup. `in-game.png` and `in-game-3x.png` show the actual approved integration after palette conversion.

Integration preserves placement, uses alpha >= 128 for the GBA's binary transparency, and maps colors to the original title palettes. The resulting colors are darker than the full-color browser mockup. Encoded graphics use 407 of 512 tile slots, including the archive's existing blank tile.

Issue #1 also exposed an existing off-by-one bug in `tools/logo.py`: the archive loads at tile 0, but new tilemap entries added 1. The decoder had the same incorrect assumption. Both now use zero-based indices. `tests/test_logo.py` catches a map pointing past its new tile and failed before the correction. Cold-boot VRAM matched every generated tile byte and all 600 map entries afterward.

QA evidence: `work/qa/issue-1/title-before`, `title-original`, and `title-fixed`; each uses `tools/routes/title.txt` from cold boot. Automated checks: `python -X utf8 tools/check.py` (11 passed). Title smoke passed; independent visual review passed with the expected GBA palette/tiny-lettering limitations.

`tools/routes/title-menu.txt` also passed cold-boot smoke through the G.U.N.D.A.M. M.O.S. splash to MAIN MENU (`work/qa/issue-1/menu-settled/final.png`). Final ROM: `build/gsd_en.gba`, 16 MiB, built 2026-12-02 23:03:25 UTC, SHA-1 `799c9840a537e94afffb6573e94767b2c22cf08a`.
