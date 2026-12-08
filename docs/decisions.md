# Decisions

The user's rulings on scope, style and trade-offs, newest last. Read before asking the user anything; if a later
decision replaces one, mark the old one "replaced by D<n>" instead of deleting it. Binding term spellings live in
`glossary.md`; this file holds the why.

| # | Date | Question | Options offered | Decision and reason |
|---|---|---|---|---|
| D1 | 2026-10-13 | Honorifics and name order | keep (-san), drop; JP or Western order | Drop honorifics, Western order. |
| D2 | 2026-10-13 | Romanization source for names | official English, Hepburn | Official English (Bandai/anime) spellings: Shinn Asuka, Athrun Zala, Saviour... |
| D3 | 2026-10-13 | Credits | stay Japanese, translate | English. |
| D4 | 2026-10-13 | Abbreviations | engine work first (default), abbreviate | Full names and terms; engine work before abbreviation, abbreviate only as a flagged last resort. |
| D5 | 2026-10-13 | Graphics text left in Japanese | none (default), list | None: all graphics text in scope, title logo included. |
| D6 | 2026-10-13 | Specs and plans | need approval, pre-approved | Pre-approved: keep going through phases, report at milestones; never publish without the user. |
| D7 | 2026-12-03 | Issue #1 title logo and review checkpoint | Reporter suggested retaining Japanese artwork; user requested the official translated franchise logo | User approved the displayed official English-site artwork and placement (4, 3), 232×80, before injection. Preserve its small Japanese ruby as shown: this is a narrow exception to D5. Integration and emulator QA are authorized; publication still requires the user. |
| D8 | 2026-12-03 | Publish the approved issue #1 fix | User explicitly requested push, release preparation, and publication | Push the fix and publish the next patch release (v1.1) to the existing GitHub repository after checks; distribute BPS and patch+README ZIP only. |
| D9 | 2026-12-06 | Publish the issue #2 fixes | User explicitly requested commit, release preparation, and publication | Push the fixes and publish v1.2 (TRAINING MENU, long stage names, combined title) after checks; same asset rules as D8. |
| D10 | 2026-12-06 | TRAINING MENU wording fix and v1.3 | Proposed ACTION / TECH (うけみ; official BREAKFALLS does not fit 32 px) / FWD (16 px slot) / INF. (INFINITE squeezed is unreadable); user asked to release v1.3 with them | Publish v1.3 with the corrected TRAINING MENU wording; same asset rules as D8. |
| D11 | 2026-12-07 | Publish the issue #2 follow-up as v1.4 | User asked to release v1.4 and reply on the issue | Publish v1.4 (combined title logo fix, CHALLENGE line spacing) after checks; same asset rules as D8. |
| D12 | 2026-12-08 | Publish the 2nd issue #2 follow-up as v1.5 | User approved release and issue reply, asked to thank the reporter for their dedication | Publish v1.5 (corrupt-save screen, CHALLENGE AIR spacing) after checks; same asset rules as D8. |
