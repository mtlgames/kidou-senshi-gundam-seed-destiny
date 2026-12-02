# Fonts

Every font or glyph sheet the build reads ends up inside the released patch, so its licence must allow that. One row
per file; a font with no known licence doesn't go into a release.

| File | Source (URL, version) | Licence | Redistributable in a patch | Used for | Changes made |
|---|---|---|---|---|---|
| `tools/font.py` (built from the ROM) | the game's own Latin and symbol glyph banks (archive 6.10, 6.13) | the game's | yes, as a diff against the user's own dump | dialogue, ticker, staff roll | re-aligned into a proportional font; digits/punctuation added in the same colours |
| `tools/pixfont.py` | drawn for this project | MIT, same as repo | yes | pilot/MS/stage/shop name strips, CHALLENGE text | - |
| `assets/title_logo_en.png` | [official English SEED Destiny logo](https://en.gundam-official.com/seed/destiny/img/common/logo/logo.png); source and hash in `assets/title-logo-review/README.md` | Official franchise artwork; no open licence asserted | no standalone redistribution grant asserted; original source retained for provenance | complete title logo; replaces the v1.0 Windows Impact lettering | resized to 232×80, binary transparency, original GBA palettes; no font dependency |
