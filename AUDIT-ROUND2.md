# Round 2 audit — Dec 15, 2026

Independent check of the handoff state (305 links, 9 local chains, both page exports). No data was changed. Spot-checks below are the records I re-read against a live source on Dec 15, 2026; everything else was reconciled inside the repo.

## What holds

- Counts reconcile. `links.json` and `links.csv` are field-identical: 305 links, CONTROLS 69, FUNDS 82, HOLDS_SHARES 70, GOVERNS 62, LICENSES 16, EMPLOYS 6. Confidence 160 primary-verified / 118 secondary / 16 reported-unconfirmed / 11 stale-flagged. 25 outlets (A5/B6/C4/D10), 10 creators (A2/B6/C2), 9 local chains. `sources.md` has 343 URL mentions (324 unique).
- Both page exports embed those 305 links in the same order as `links.json`. Companion `DATA.outlets` / `DATA.creators` / `DATA.local_chains` match the database except the note and FCC-wording drifts below. Methodology blocks on both pages state 305 and 160/118/16/11.
- Hero claim is unchanged and matches the outlet controller fields: Murdoch 3 (Fox News, WSJ, NY Post), Roberts 3 (NBC News, MS NOW, Telemundo), Ellison family 2 (CNN, CBS News) = 8 of 25. Gulf hook still reads ~$25.5B, PIF 16.62% / L'Imad 14.13% / QIA 11.64% of non-voting Class B, once each on both pages. Ground News is not back. The dropped “9 sole owners” claim is not back.
- The one repeated from/to/relationship key is intentional: two BlackRock → Disney HOLDS_SHARES records (proxy 6.9% vs later 13F ~8.12%), notes say do not sum.
- Named humans I re-checked are current and tiered the way the notes say:
  - Matt Brittin, BBC Director-General — current as of Dec 15, 2026 (BBC News and BBC Media Centre). Primary on the Nov 30, 2026 Parliament oral-evidence page is fair.
  - Juan Pablo Newman, TelevisaUnivision CEO effective Dec 10, 2026 — matches the company release the record cites. Bloomberg’s “voted out” line is a conflicting secondary; the database correctly follows the company release.
  - Tom Cox, Cox Media Group president/CEO effective Dec 9, 2026 — matches the company release. Steve Pruett is quoted there as executive chairman.
  - Jo Lambert, NPR board chair, reelected Nov 2026 — secondary reporting (Current, Inside Radio) agrees with the secondary tier. Katherine Maher as president/CEO since March 2024 is consistent with the same secondary coverage.
- Local-chain figures I re-checked against the cited filings or the company’s own release:
  - Nexstar: consolidated debt $11.409 billion and total net leverage 4.04x at Sept 30, 2026, trial July 6, 2027 — in the Nov 5, 2026 earnings exhibit. 265 stations / ~80% is in secondary writeups of that filing, not something I re-counted in the 10-Q myself.
  - Sinclair: Smith group 79.8% voting power at Nov 10, 2026, after the Nov 13, 2026 Schedule 13D/A (down from 80.6% in the May amendment). Matches the link.
  - Cox 71/29 is still labeled unverified against the FCC 2019 77/23 structure. Graham’s 70% is still “7 of 10 directors,” not 70% of votes. Allen’s ~$928 million is still pre-Gray, with proceeds not subtracted. Those caveats are doing the job.

## Findings

### High — database still calls Apollo USA TODAY’s top shareholder

`files/database/outlets.json` (and the CSV), USA Today `notes`:

> Apollo-managed funds are both top shareholder and senior lender (FUNDS). … Vanguard disaggregated Mar 2026 so 5.8% is not a current single-holder figure.

The links already contradict that sentence: Two Seas Capital 14,180,621 shares = 9.7% at 2026-04-07 (primary-verified); Apollo-managed funds 13,945,182 = 9.4% at 2026-09-30 (primary-verified). Both page exports were corrected and no longer say “top shareholder.” Companion notes also say The Vanguard Group reports 0 shares / 0% as reporting person. The database outlet note was not updated, so the source of truth and both pages disagree. The pages are the ones that match the links.

### Medium — The Hill note is three different sentences

Same Vanguard fact, three wordings:

- Companion outlet note: The Vanguard Group reports 0 shares / 0% as reporting person; subsidiaries each below 5%.
- `outlets.json` and the dense export: “Vanguard 11.0% is 2024, pre-disaggregation — not current single holder.”

The 0% HOLDS_SHARES link (13G/A filed 2026-03-27) is primary-verified. None of the three is a false number, but they are not the same sentence.

### Medium — Sinclair reach is paired with the wrong station count on the tiles

`local-chains.json` `sinclair` is careful: 178 stations / 79 markets at 2026-11-04; reach ~38% undiscounted / ~23% FCC at 2025-12-31, when the count was 179 stations / 81 markets.

The visible scale/money lines drop that split:

- Companion `CHAINS.sinclair.scale`: “178 stations, 79 markets, ~38% of TV households.”
- Dense `scale`: “178 stations, 79 markets, ~38% of TV households (~23% under the FCC discount).”

A longer note on both pages still says not to pair the Nov 2026 count with the Dec 2025 reach. The tile a reader sees first does it anyway.

### Medium — dense tiles put the FCC figure on the face; companion does not

Dec 15 convention: tile is “\<stations\> stations, \<markets\> markets, \<X\>% of TV households”; the FCC figure is drawer-only and labeled.

Companion tiles follow that (FCC stays in the money line). Every dense TV-chain `scale` string includes the FCC parenthetical on the face, including Nexstar’s 54.5% and Gray’s FY2025 ~25% (114 markets) next to the current 117-market count. Gray does label “at 114 markets,” so the number is not naked, but it is not drawer-only. The two pages do not follow one rule.

### Medium — Nexstar “largest holder BlackRock, 10.5%” has no date

Companion power line states it as current. The link is primary-verified at 3,207,431 shares = 10.5% as of 2025-03-31, via the April 2026 proxy citing the 13G/A filed April 3, 2025. I did not find a later 13G (a 13D/G index still shows that April 2025 amendment as the latest, and Vanguard’s March 2026 amendment to 0%). Sook’s 6.1% is as of April 20, 2026. 13F prints for 2026 show a different BlackRock share count; those are not a 13G and should not replace 10.5%. The tile should carry the 13G date so it is not read as a 2026 figure next to Sook’s 2026 figure.

### Medium — three Hearst links are primary-verified off a syndicator

Same pass marked Guardian and NPR titles secondary because the release was read on a syndicator, not the company’s site. These three are primary-verified anyway, source Editor & Publisher:

- Hearst Family Trust → Hearst, CONTROLS
- William R. Hearst III → Hearst, GOVERNS
- Michael J. Hayes → Hearst, GOVERNS

Steven R. Swartz → Hearst stays fine: the 2025 annual letter is on hearst.com. Cox and Axel Springer company releases on PR Newswire / Business Wire / GlobeNewswire are the company’s own wire copy; I am not asking to downgrade those.

### Low

- Cox and Gray tiles say “17 TV brands” and “117 markets” rather than the “N stations, M markets” template. That is more accurate than inventing a station count. Flag only as a convention deviation.
- Companion `DATA.local_chains` FCC wording differs from `local-chains.json` for Sinclair, Cox, and Graham (adds “UHF discount”; Sinclair says “U.S. households” instead of “TV households”). Percents are the same.
- `files/database/README.md` still says no figure appears that is not in the Phase 1–2 research files. The local-chain records are newer than those files.
- Dense creator `known_backers_deals` text is not byte-identical to `creators.json` (month names such as “June” vs “Jun”, and similar copy edits). I did not find a different stake or date in the samples I opened. Worth a mechanical diff before the next export, not a claim change.

## Not proposed

No change to the hero claim, the ~$25.5B hook, the Gulf percentages, the tildes, or the ratings layer. Cox 71/29, Graham’s board-election right, and Allen’s pre-closing debt should stay caveated exactly as they are.

## Proposed fixes (for Muse, after owner review of item 1)

1. Rewrite the USA Today outlet note so it matches the links and the pages: Two Seas 9.7% is the largest disclosed holder; Apollo-managed funds are a 9.4% holder and the senior lender; Vanguard reports 0% as reporting person. This changes a database sentence that previously called Apollo the top shareholder — owner call.
2. Use the companion Vanguard sentence on The Hill in `outlets.json` and on the dense export.
3. On the dense map, move FCC parentheticals off the scale/tile line onto the drawer, matching the companion and the Dec 15 convention. On both pages, put Sinclair’s date split on the visible scale line: 178 stations / 79 markets at Nov 4, 2026; ~38% / ~23% at Dec 31, 2025 (179 / 81).
4. Date the Nexstar BlackRock 10.5% line as the March 31, 2025 13G. Do not swap in a 13F count.
5. Move the three Hearst Editor & Publisher links from primary-verified to secondary unless a hearst.com page is read for the same fact. That changes the 160/118 split (160 → 157 primary, 118 → 121 secondary) and has to be reconciled on both pages and in the changelog. Owner call because it changes a published confidence count.
