# Changelog — U.S. political media ownership map

Purpose: trace the money and power behind the media in America.
Every data change gets an entry here and a git commit with the same explanation.
Counts must reconcile: outlets + creators + links + confidence split stated per entry.

## 2026-12-14 — Initial commit (project as built Dec 14, 2026)
- Top 25 outlets (bands A5/B6/C4/D10) + 10-creator appendix, approved by Roland.
- Database: 25 outlets, 10 creators, 242 links (101 primary-verified / 106 secondary /
  17 reported-unconfirmed / 18 stale-flagged), 270 grouped source URLs.
  - Note: links were 245 at first delivery; Skydance sovereign-stake verification
    against the primary SEC filing (Nov 27, 2026 prospectus supplement) merged
    3 duplicate records into single primary-verified ones: 245 -> 242.
    Gulf stakes: PIF 16.62% / L'Imad 14.13% / QIA 11.64% of non-voting Class B,
    ~$25.5B, zero votes; board/observer rights unverified.
- Ratings: AllSides bias + Ad Fontes reliability sourced directly (Ground News
  composite added then replaced same day). 22 AllSides labels chart-direct from
  Roland's chart screenshot; PBS/Telemundo/Univision secondary (not on chart);
  Newsmax Lean Right, meter withheld; meter/confidence secondary-flagged.
  Ad Fontes direct 23/25 outlets, 7/10 creators.
- Pages: dense research map (u-s-political-media-ownership-map, ratings on by
  default) + simple companion (who-controls-the-news, ratings off by default),
  matched style, "controlling owner" wording, National Calling byline,
  money/power framing (Power and Money pillars, grouped Money Trails).
- Static National Calling chart + 5-image influence series (see
  files/influence-series/credits-and-sources.md for photo/logo licenses).
- Nothing posted or shared publicly; not ready to go public yet (Roland).
- Version control adopted Dec 14, 2026 after the companion copy-link button
  was silently lost in an edit (restored same evening).

## 2026-12-14 — Handoff brief added

- HANDOFF.md prepared for external review (Grok Build): purpose, layout, counts (242 links; 101/106/17/18 confidence split), conventions, open items. No data changed.

## 2026-12-14 — Grok Build handoff setup

- Exported both pages into `pages/` as self-contained HTML (`dense-research-map.html`, `who-controls-the-news.html`) from the Muse artifacts.
- HANDOFF.md: added Grok Build assignment (independent audit first, tweaks after) and coordination rules (branch only, PR/patch back, Muse reconciles, owner approves claim changes, nothing public). Noted GitHub copy is text-only; binary images stay local.
- No data changed: 242 links, confidence 101 primary-verified / 106 secondary / 17 reported-unconfirmed / 18 stale-flagged (re-verified against links.json).

## 2026-12-14 — Pushed to private GitHub repo

- Text snapshot (76 files) pushed to private repo https://github.com/rfoster9171-gif/media-ownership-map for Grok Build review. 35 binary influence-series/chart images stay local (connector is text-only).
- No data changed: 242 links, confidence 101/106/17/18.

## 2026-12-14 — Audit fixes (branch audit-fixes, not merged)

Owner decisions after the independent audit. Not published.

- Merged two primary-verified CONTROLS links, Lachlan Murdoch → LGC Holdco, LLC, into one record on the Fox FWP (https://www.sec.gov/Archives/edgar/data/1754301/000119312525198381/d931996dfwp.htm). The News Corp Sep 8, 2025 announcement and the 44% cap-agreement PDF stay in the notes.
- Counts now: 25 outlets, 10 creators, 241 links (CONTROLS 56, FUNDS 74, HOLDS_SHARES 58, GOVERNS 31, LICENSES 16, EMPLOYS 6). Confidence: 101 primary-verified / 105 secondary / 17 reported-unconfirmed / 18 stale-flagged. Grouped source URLs still 270 (254 unique).
- Apollo/USA TODAY Schedule 13G/A: replaced the edgar.tools index with the SEC primary document (accession 0001104659-26-127307, https://www.sec.gov/Archives/edgar/data/1579684/000110465926127307/xslSCHEDULE_13G_X02/primary_doc.xml). 13,945,182 shares = 9.4% and Apollo Credit Strategies Master Fund Ltd. 11,084,969 = 7.5% were read in that filing. That one link moved secondary → primary-verified. The joint-filing exhibit at the old index does not state the share count, so it was not used.
- Other URL swaps, same document, confidence not raised: Comcast 2025 10-K to SEC EDGAR (still secondary; the filing does not say NBCUniversal is wholly owned); Newsmax FY2025 10-K and Grupo Televisa FY2025 20-F to SEC EDGAR (bodies not re-read); Guardian Modern Slavery Statement to uploads.guim.co.uk; NPR FY2025 audited PDF to media.npr.org (PDF text not re-extracted). Bentkey advocacy URLs and stackyear.com holder pages were left.
- Database wording aligned to "controlling owner" on the Guardian and Univision controller fields and on four link notes (Apollo lender, Guardian readers, Perry Sook, CPB). Pages already said this.
- Companion page: dropped the claim that 9 outlets have one single-outlet controlling owner. No new count was substituted. Chart captions that would republish that claim were changed. Plurality copy, hero caveats, Gulf page notes, and the ~$25.5B tildes were not changed. The $12.00 per-share price was not added as a citation.
- Deleted Ground News data files. They are not a ratings source. Historical mentions that Ground News was removed stay.


## 2026-12-14 — PR #1 merged and reconciled (Roland-approved)

- Grok Build audit PR #1 merged on GitHub (merge commit c19fb6e); local repo
  reconciled to the merged state. Counts verified locally: 241 links
  (CONTROLS 56, FUNDS 74, HOLDS_SHARES 58, GOVERNS 31, LICENSES 16,
  EMPLOYS 6); confidence 101 primary-verified / 105 secondary /
  17 reported-unconfirmed / 18 stale-flagged; links.json and links.csv
  identical on all fields.
- Nine-owner claim dropped; companion section renamed "Outside the big
  three"; no replacement count invented. Hero claim (8 of 25 under 3
  controlling owners) and ~$25.5B Gulf hook unchanged.
- Static National Calling chart regenerated from the corrected script
  (middle column now "OUTSIDE THE BIG THREE — 9 outlets, not nine sole
  owners").
- Both live pages updated to 241-link totals and new tier counts.
  Nothing published; repo stays private.

## 2026-12-15 — Stale shareholdings refresh (Roland-approved)

- 10 stale HOLDS_SHARES checked against latest Schedule 13G/13G/A primary
  filings on EDGAR. Five refreshed to primary-verified: Vanguard Capital
  Management → NYT 7,722,718 = 4.79% at 2026-06-30 (below 5%; The
  Vanguard Group 0% after 2026-01-12 disaggregation realignment);
  T. Rowe Price IM → NYT 7,514,477 = 4.7% at 2026-09-30 (below 5%);
  The Vanguard Group → USA TODAY Co. and → Nexstar 0 shares / 0% as
  reporting person (13G/A filed 2026-03-27; old 5.8%/11.0% single-holder
  figures retired — reporting change, not a sale); Naples → Newsmax
  19,737,553 Class B = 22.2% confirmed latest 13G (event 2025-03-28).
- Five have no newer 13G on file and stay stale-flagged, filing
  percentages/dates corrected and source URLs pointed at the primary
  filings: BlackRock → Comcast 7.4% at 2023-12-31; BlackRock → NYT 8.6%
  (proxy 8.8%); BlackRock → USA TODAY Co. 7.2% (proxy 7.3%); Miller
  Trust → USA TODAY Co. 5.18% at 2022-12-31; SOF Ltd → News Corp 5.1%
  (5.4% on Aug 2026 denominator).
- Counts: 241 links unchanged (CONTROLS 56, FUNDS 74, HOLDS_SHARES 58,
  GOVERNS 31, LICENSES 16, EMPLOYS 6); confidence 101/105/17/18 →
  106 primary-verified / 105 secondary / 17 reported-unconfirmed /
  13 stale-flagged. sources.md 270 → 279 grouped URLs. links.json and
  links.csv identical on all fields.
- Both live pages updated to match; page exports in pages/ refreshed.
  Chart image carries none of the affected figures — not regenerated.
  Hero claim and ~$25.5B Gulf hook unchanged. Nothing published.

## 2026-12-15 — Bentkey/Daily Wire duplicate merge

- Four duplicate pairs flagged in Grok's audit verified in links.json
  (same parties, amount/event) and merged, secondary sources preserved
  in the surviving records' notes: Bentkey Ventures → The Daily Wire
  CONTROLS (2 secondary records of the wholly-owned fact); Farris Wilks
  $4.7M 2015 FUNDS (recorded to both Bentkey and The Daily Wire); 2025
  Form D $30M and 2026 Form D $15M unnamed-investor placements, each
  recorded as both HOLDS_SHARES and FUNDS (kept HOLDS_SHARES; 2026
  record stays primary-verified on the SEC Form D). The two placements
  not merged with each other (same investor unverified); Wilks'
  HOLDS_SHARES named-owner record is distinct and stays.
- Counts: 241 → 237 links (CONTROLS 56 → 55, FUNDS 74 → 71,
  HOLDS_SHARES 58, GOVERNS 31, LICENSES 16, EMPLOYS 6); confidence
  106/105/17/13 → 106 primary-verified / 101 secondary /
  17 reported-unconfirmed / 13 stale-flagged. sources.md unchanged at
  279 grouped URLs (no URL removed). links.json/links.csv identical.
- Both live pages updated to match; page exports in pages/ refreshed.
  Chart image carries no link counts — not regenerated. Hero claim and
  ~$25.5B Gulf hook unchanged. Nothing published.

## 2026-12-15 — $12.00 Gulf PIPE price primary-cited

- Found and read the primary citation Grok's audit flagged as missing:
  Skydance closing release, Exhibit 99.1 to Form 8-K, Oct 6, 2026
  (EDGAR accession 0001104659-26-113913): "the transaction included
  $47 billion of new equity investment in Class B Common Stock, led by
  the Ellison Family, RedBird, Public Investment Fund (PIF), L'IMAD,
  Qatar Investment Authority (QIA) and LionTree, which was priced at
  $12.00 per share." Supporting: Apr 2026 Form 8-K (accession
  0001104659-26-040178) set the syndication price at 20-day VWAP with a
  $12.00 floor / $16.02 ceiling; final price landed at the floor.
- Citation appended to the notes of the three Gulf HOLDS_SHARES records
  (PIF, L'Imad, QIA → Skydance). Individual dollar figures
  ($10.0B/$8.5B/$7.0B, ~$25.5B total) remain calculated from the
  primary-verified share counts (424B7) × $12.00; no filing read states
  the individual dollar commitments directly. sources.md already listed
  the Exhibit 99.1 URL (279 grouped URLs, unchanged).
- Counts unchanged: 237 links; confidence 106 primary-verified /
  101 secondary / 17 reported-unconfirmed / 13 stale-flagged.
  links.json/links.csv identical. Both live pages' money-hook sourcing
  updated; page exports in pages/ refreshed. Hero claim unchanged.
  Nothing published.

## 2026-12-15 — Stale creator licenses refresh

- All 6 stale LICENSES links checked against current sources. Five moved
  stale-flagged → secondary: Tucker Carlson Network → Red Seat Ventures
  (active 2026-11-20, Cynopsis + Red Seat roster); Megyn Kelly → Red Seat
  (active Nov-Dec 2026 coexisting with Devil May Care in-house sales team,
  division/exclusivity undisclosed); Benny Show → Cumulus/Westwood One
  (still listed on Cumulus Podcast Network Dec 2026, exclusivity
  unverified vs Nov 2026 direct-sales pitch); Crooked Media → SiriusXM
  (historical/superseded by Audioboom exclusive effective 2026-02-03,
  exact SiriusXM termination undisclosed, residual distribution
  unverified); Ben Shapiro → Westwood One (historical/ended 2024-12-31,
  no successor terrestrial deal found through May 2026 trade coverage).
- One stays stale-flagged: This Past Weekend → Shots Podcast Network —
  latest evidence PrizePicks Jan 2026 sponsorship inclusion; Podium
  (Night) handling brand partnerships late 2026; SHOTS/Podium division
  and SHOTS currency unverified.
- Counts: 237 links unchanged; confidence 106/101/17/13 →
  106 primary-verified / 106 secondary / 17 reported-unconfirmed /
  8 stale-flagged. links.json/links.csv identical. sources.md
  279 → 290 grouped URLs. Both live pages updated to match; page
  exports in pages/ refreshed. Chart image carries none of the
  affected figures — not regenerated. Hero claim and ~$25.5B Gulf
  hook unchanged. Nothing published.

## 2026-12-15 — Weak control links pass

- The Dec 14 audit's 2 weak CONTROLS links checked against primary
  sources. Brian Tyler Cohen → Chorus Creator Incubator upgraded
  reported-unconfirmed → secondary: Chorus's own site names Cohen
  founder/President and sole listed Leadership, but House Oversight
  Mar 20, 2026 (citing D.C. records) names Graham Wilson legal founder
  of Creator Collective with directors Speed/Rogers/Ming; Cohen not a
  director. Record states program leadership vs legal control.
- Shapiro/Boreing/Robinson collectively → Bentkey Ventures stays
  reported-unconfirmed: undated company majority statement quoted
  secondhand; Florida Apr 8, 2026 report lists all three as managers;
  Nov 12, 2026 Form D lists Richards CEO, Robinson/Shapiro among 6
  directors, Boreing absent; collective majority after 2025 $30M /
  2026 $15M placements unverified.
- Counts: 237 links unchanged; confidence 106/106/17/8 →
  106 primary-verified / 107 secondary / 16 reported-unconfirmed /
  8 stale-flagged. links.json/links.csv identical. sources.md
  290 → 294 grouped URLs. Both live pages updated to match; page
  exports in pages/ refreshed. Hero claim and ~$25.5B Gulf hook
  unchanged. Nothing published.

## 2026-12-15 — Cohen/Chorus relabel: CONTROLS → GOVERNS, primary-verified
- At Roland's direction, Brian Tyler Cohen → Chorus Creator Incubator
  relabeled from CONTROLS to GOVERNS (founder/president program
  leadership; GOVERNS is the schema's person→entity leadership type) and
  upgraded secondary → primary-verified on Chorus's own site
  (wearechorus.com/about, read Dec 15, 2026).
- Legal-control caveat retained in notes: Graham Wilson is legal founder
  of Creator Collective (Chorus trade name), Cohen not a director
  (House Oversight Mar 20, 2026, citing D.C. records).
- Counts: 237 links unchanged; CONTROLS 55 → 54, GOVERNS 31 → 32
  (FUNDS 71, HOLDS_SHARES 58, LICENSES 16, EMPLOYS 6); confidence
  106/107/16/8 → 107 primary-verified / 106 secondary /
  16 reported-unconfirmed / 8 stale-flagged. links.json/links.csv
  identical. sources.md unchanged at 294 grouped URLs.
- Both live pages updated to match (dense map embedded links equal
  links.json exactly; companion Cohen record verbatim + methodology
  counts 107/106/16/8); page exports in pages/ refreshed. Hero claim
  and ~$25.5B Gulf hook unchanged; no claim presents Cohen as a
  controller of Chorus. Chart carries neither record — not regenerated.
  Nothing published.

## 2026-12-15 — "How we know" methodology/trust section added to both pages
- At Roland's direction, a visible "How we know" section added to the
  companion page (who-controls-the-news) before its footer method
  details, and mirrored on the dense map
  (u-s-political-media-ownership-map) before "How this was built".
  Covers scope/bands and material-funder thresholds, primary-sources-
  first discipline, confidence badges in plain words, unblended
  AllSides/Ad Fontes ratings with gaps shown, calculated figures
  labeled (Gulf ~$25.5B at the $12.00 SEC-filed price), dated-snapshot
  visible-corrections policy, and no editorial-influence claims beyond
  documented links. Existing method text and Copy link button retained.
- No data change: 237 links; confidence 107 primary-verified /
  106 secondary / 16 reported-unconfirmed / 8 stale-flagged, verified
  against links.json and on both pages. Hero claim and Gulf hook
  unchanged. Page exports in pages/ refreshed. Database README count
  lines corrected to match (294 grouped source URLs; 107/106/16/8).
  Nothing published; repo stays private.

## 2026-12-15 — Buried named humans surfaced in drawer Power lines; Apollo wording corrected
- Surfaced 8 buried named humans in existing drawer Power lines on
  both pages (no new visual components): USA Today — Michael E. Reed
  (chair and CEO), largest holder Two Seas Capital 9.7%; ABC News —
  Debra OConnell; The Hill — Perry A. Sook, with BlackRock 10.5%
  (tile named too); Univision — Alfonso de Angoitia Noriega; AP —
  Gracia C. Martore; PBS — Paula Kerger; BBC — Samir Shah; NYT —
  A.G. Sulzberger and Meredith Kopit Levien.
- Apollo correction: Apollo-managed funds are a 9.4% holder and
  senior lender, not the largest holder — Two Seas Capital at 9.7%
  is. No "largest shareholder"/"top shareholder" claim for Apollo
  remains on either page; the 7.5% largest-component line (Apollo
  Credit Strategies Master Fund Ltd.) stays.
- No data change: 237 links; confidence 107 primary-verified /
  106 secondary / 16 reported-unconfirmed / 8 stale-flagged.
  Page exports in pages/ refreshed. Nothing published; repo
  stays private.

## 2026-12-15 — Missing named humans researched and added (Guardian, Reuters, NPR + 3 secondary gaps)
- Added 11 GOVERNS person→entity records for the named-human audit's
  3 MISSING outlets, surfaced text-only inside existing Power lines /
  RUNS_BY on both pages (no new visual components):
  - The Guardian: Ole Jacob Sunde, Scott Trust chair; Anna Bateson,
    Guardian Media Group chief executive; Katharine Viner,
    editor-in-chief — all secondary (titles read in syndicated Scott
    Trust / GMG 2025/26 accounts releases; Companies House officers
    registers confirm active directorships, not titles).
  - Reuters: David Thomson, Woodbridge + Thomson Reuters chairman;
    Steve Hasker, Thomson Reuters president/CEO; Paul Bascobert,
    Reuters president — primary-verified on Thomson Reuters official
    board/executive pages (read Dec 15, 2026).
  - NPR: Katherine Maher, president/CEO; Jo Lambert, board chair —
    secondary (Nov 2026 board-meeting reporting; NPR release read on
    syndicator).
  - Secondary gaps filled from primary/official sources: Daisy
    Veerasingham, AP president/CEO (AP official page); Matt Brittin,
    BBC Director-General (UK Parliament oral evidence Nov 30, 2026);
    Juan Pablo Newman, TelevisaUnivision CEO since Dec 10, 2026
    (company release) — all primary-verified.
- Counts: 237 → 248 links; GOVERNS 32 → 43 (CONTROLS 54, FUNDS 71,
  HOLDS_SHARES 58, LICENSES 16, EMPLOYS 6 unchanged); confidence
  107/106/16/8 → 113 primary-verified / 111 secondary /
  16 reported-unconfirmed / 8 stale-flagged. links.csv regenerated
  identical to links.json; sources.md 294 → 305 grouped URLs.
  Methodology/badge counts updated on both pages; embedded link data
  replaced with the 248-record database.
- Hero claim unchanged (8 of 25 under 3 controlling owners); no
  individual controlling owner added for Guardian/NPR/AP/BBC.
  Nothing published; repo stays private.

## 2026-12-15 — Local chains sample: Nexstar + Sinclair

- Owner-approved sample for a separate "Local chains" section (creators
  kept; hero claim and top-25 bands untouched). Nexstar and Sinclair
  built from primary filings read Dec 15, 2026; draft section added to
  both pages after creators, before "How we know", reusing existing
  tile/card + drawer patterns, labeled in-progress/sample, ranked by
  TV households reached with reach basis labeled.
- Nexstar: TEGNA wholly owned since 2026-03-19 ($6.2B transaction value
  incl. net debt/fees; equity price $3.657B), court-ordered
  hold-separate, injunction scope affirmed Dec 11, 2026, trial
  2027-07-06; 265 stations/132 markets, ~80% households undiscounted /
  54.5% FCC-discounted at 2026-09-30; debt $11,409M, 4.04x; Bank of
  America admin agent/Term B-7 lender. The Hill/CW/NewsNation
  cross-referenced, not duplicated.
- Sinclair: Smith brothers 79.8% voting at 2026-11-10 (80.6% at Mar
  2026 proxy); David D. Smith executive chairman, Christopher S.
  Ripley CEO; 178 stations/79 markets Nov 2026, reach ~38%
  undiscounted / ~23% FCC at 2025-12-31 (dates kept separate); debt
  $4,035M, 5.1x; GAMCO 10.9% of Class A (1.8% voting), BlackRock 5.9%
  of Class A; Sinclair → Scripps 9.9% Class A stale-flagged
  (share count 2025-09-30, filed 2026-01-16; voting description
  corrected later Dec 15, 2026 — limited-voting, elects 3 of 12).
- Counts: 248 → 256 links; CONTROLS 54 → 56, FUNDS 71 → 72,
  HOLDS_SHARES 58 → 61, GOVERNS 43 → 45 (LICENSES 16, EMPLOYS 6
  unchanged); confidence 113/111/16/8 → 120 primary-verified /
  111 secondary / 16 reported-unconfirmed / 9 stale-flagged.
  links.csv regenerated identical to links.json; sources.md 305 → 311
  grouped URLs; new local-chains.json/.csv (2 sample chains).
  Embedded page data replaced with the 256-record database; page
  exports refreshed. Nothing published; repo stays private.

## 2026-12-15 — Local chains Tier 1 complete: Gray, Scripps, Hearst, Alden

- Remaining Tier 1 chains integrated from verified research; sample/
  in-progress labeling removed from both pages and the database.
  Rank order: Nexstar, Sinclair, Gray, Scripps, Hearst, Alden
  (households reached; Alden last, newspaper metric labeled not
  comparable to TV-household %). Hero claim and top-25 bands untouched.
  Scope line added: Tier 2 Cox/Graham/Allen held for a second pass;
  smaller groups (Morgan Murphy, Lilly) excluded by scale cutoff;
  private chains (Hearst/Alden) carry more secondary/company-reported
  badges, stated honestly in the methodology.
- Gray Media: Howell-Robinson family >48.5% combined voting power at
  2026-03-06 (Class A 10 votes/share; individual lines overlap, do not
  sum); Hilton H. Howell Jr. executive chairman/CEO, Pat LaPlatney
  president/co-CEO; 117 markets, ~37% of TV households pre-UHF-discount
  at 2026-09-30, no official station count (FCC ~25% is FY2025 10-K at
  114 markets, not updated); debt principal $5,822M, net leverage
  5.70x; Wells Fargo admin agent Term Loan G $675M due 2030; $600M
  Series A preferred 8%/8.5% PIK, holder unnamed (secondary);
  Miller Value Partners 8.07% of common at 2026-05-13.
- E.W. Scripps: Family Agreement signatories 93.3% of Common Voting
  (elects 9 of 12) and 14.8% of Class A; Adam P. Symson CEO, Kim
  Williams independent chair; about 60 stations/40 markets; reach
  ~25% Local Media only (basis unlabeled in 10-K) vs ~38%
  FCC-discounted whole-company incl. ION — not a matched pair; debt
  $2.5B at 2026-09-30 plus $150M paydown 2026-11-30;
  Berkshire/Columbia $600M preferred 9% compounding, $166M unpaid
  dividends, warrant 23.1M Class A at $13; JPMorgan admin agent;
  Schwab IM 6.1% and GAMCO 5.7% of Class A. Sinclair → Scripps 9.9%
  corrected in every copy: Class A is limited-voting (elects 3 of
  12), not non-voting; stays stale-flagged, share count 2025-09-30
  filed 2026-01-16, no newer Sinclair 13D/A found.
- Hearst: Family Trust sole common shareholder, 13 trustees elect
  26-member board (Hearst release, private/unaudited); William R.
  Hearst III chairman, Steven R. Swartz president/CEO, Michael J.
  Hayes Hearst Television president; 35 stations/27 markets, 19.3%
  actual / 13.6% FCC coverage (BIA via TVNewsCheck Aug 2025);
  newspapers 30 dailies + 50 weeklies company-reported; no net debt,
  2025 revenue $13.5B; ESPN 18%, A+E 100% since 2026-09-30 (~$1.3B
  closing, announced ~$1.2B), Fitch Group 100% since 2018 and biggest
  profit source (share undisclosed).
- Alden/MediaNews: Alden funds majority voting interest in MNG
  Enterprises (exact % undisclosed); Heath Freeman Alden president,
  R. Joseph Fuchs MNG chairman, Guy Gilmore MNG COO, Randall D. Smith
  role stale-flagged (primary only to 2021); 77 daily + 150+ weekly
  company-claimed undated — counts conflict (Medill 170 total 2024;
  235+ publications Dec 2026 boilerplate), weekly definition
  irreconcilable, flagged; Tribune Publishing taken private
  2021-05-24 at $17.25/share; $218M Cerberus first lien matured
  2026-05-24 (refinancing unverified) + $60M MNG related-party loan
  at 13%; MNG holds 9.9% of DallasNews.
- Counts: 256 → 285 links; CONTROLS 56 → 61, FUNDS 72 → 78,
  HOLDS_SHARES 61 → 68, GOVERNS 45 → 56 (LICENSES 16, EMPLOYS 6
  unchanged); confidence 120/111/16/9 → 147 primary-verified /
  112 secondary / 16 reported-unconfirmed / 10 stale-flagged.
  links.csv regenerated identical to links.json; sources.md 311 → 329
  grouped URLs; local-chains.json/.csv 2 → 6 records. Embedded page
  data replaced with the 285-record database; page exports refreshed.
  Nothing published; repo stays private.

## 2026-12-15 — Local chains Tier 2 complete: Cox, Graham, Allen

Owner-approved. Tier 2 chains added to the Local chains section, ranked by
households reached between Hearst and Alden: Cox 10.8% BIA actual / 5.4% FCC,
Graham 7.2% / 4.0%, Allen 2.7% / 1.8%; Alden last, newspaper metric labeled.
Methodology updated: Tier 2 included; Morgan Murphy/Lilly excluded by scale
cutoff; private chains carry more secondary/company-reported badges.
- Cox Media Group: Apollo-managed funds majority owner, exact % not
  primary-verified (71/29 widely reported, unverified, unreconciled with FCC
  2019 77/23 structure); Cox Enterprises minority; Tom Cox president/CEO
  from 2026-12-09, Steve Pruett executive chairman; 17 TV brands/9 markets +
  45 radio/9 markets; 2024 debt exchanges (notes primary-verified, term loan
  secondary, S&P Selective Default); reported ~$4B sale exploration
  unconfirmed. Apollo cross-referenced to USA TODAY holder/lender records.
- Graham Media: Katharine Graham descendants/trusts majority of Class A
  electing 7 of 10 directors — 70% of board, not 70% of total voting power;
  Catherine Badalamente, Timothy J. O'Shaughnessy, Anne M. Mulcahy named;
  7 stations/6 markets; net cash only counting securities; BlackRock 11.7%
  Class B stale-flagged (Apr 2025 13G/A); Slate cross-reference.
- Allen Media Group: Byron Allen founder/chairman/CEO, controlling owner
  (current % secondary; 100% company-stated 2018-19 only); 13 stations/11
  markets post-Gray (station-count bases conflict, flagged); $171M Gray sale
  primary-verified; ~$928M S&P debt Feb 2026 pre-closing, Gray-proceeds
  application undocumented; Weather Channel owner; BuzzFeed ~51% via Allen
  Family Digital cross-referenced, Starz stake sold.
- Counts: 285 -> 305 links; CONTROLS 61 -> 69, FUNDS 78 -> 82,
  HOLDS_SHARES 68 -> 70, GOVERNS 56 -> 62 (LICENSES 16, EMPLOYS 6
  unchanged); confidence 147/112/16/10 -> 160 primary-verified /
  118 secondary / 16 reported-unconfirmed / 11 stale-flagged.
  links.csv regenerated identical to links.json; sources.md 329 -> 343
  grouped URLs; local-chains.json/.csv 6 -> 9 records. Embedded page data
  replaced with the 305-record database; page exports refreshed. Both pages
  had still been at the 2-chain sample stage — Gray/Scripps/Hearst/Alden
  brought in alongside Tier 2 to match the database. Nothing published;
  repo stays private.

## 2026-12-15 — Verbiage/number conventions standardized

- Roland flagged inconsistent Local chains tile wording. Convention adopted
  across all tiles/cards/drawer headlines on both pages: local tiles
  "<stations> stations, <markets> markets, <X>% of TV households"
  (actual/undiscounted basis; FCC figure in drawer only, "(<X>% under the
  FCC discount)"); "~" only where source is approximate; money $X.XB /
  whole $XXXM in summary copy; stake % one decimal or whole per source;
  dates "Dec 9, 2026" style; "No single controlling owner" for widely held.
  Examples: Sinclair "~38% of the country" -> "~38% of TV households";
  Hearst "19.3% actual coverage" -> "19.3% of TV households"; Scripps
  "About 60 stations... ~25% Local Media reach" -> "~60 stations, 40
  markets, ~25% of TV households (Local Media)"; Alden -> "77 daily +
  150+ weekly newspapers (company-claimed; counts conflict)".
- Wording/formatting only: no figure contradicted links.json; summary-copy
  roundings to convention (e.g. $573.9M -> $574M, $4.7M -> $5M, 38.76% ->
  38.8%); database records keep exact figures. local-chains.json/.csv
  reach/rank_basis wording standardized to match.
- Counts unchanged: 305 links; confidence 160 primary-verified /
  118 secondary / 16 reported-unconfirmed / 11 stale-flagged. Page
  exports refreshed; mobile overflow 0. Nothing published; repo private.

## 2026-12-15 — Grok round-2 assignment

- HANDOFF.md: round-2 audit assignment added (local chains, named humans, counts 305 links 160/118/16/11, conventions). No data change.

## 2026-12-15 — Grok round-2 audit merged, six fixes applied

- PR #2 merged on GitHub (AUDIT-ROUND2.md); owner approved all six fixes
  including claim/count changes.
- Fix 1: outlets.json/.csv USA Today note — Two Seas Capital 9.7% largest
  disclosed holder; Apollo-managed funds 9.4% holder + senior lender;
  Vanguard 0% reporting person (was "Apollo top shareholder").
- Fix 2: The Hill Vanguard sentence unified to companion wording in
  database + dense page.
- Fix 3: Sinclair tile date split shown (178/79 Nov 4, 2026; ~38% reach
  Dec 31, 2025) on both pages.
- Fix 4: dense-map FCC-discount figures moved from tile face to drawer.
- Fix 5: Nexstar BlackRock 10.5% dated Mar 31, 2025 13G everywhere.
- Fix 6: three Hearst links (Family Trust, W.R. Hearst III, M.J. Hayes)
  downgraded primary-verified → secondary (Editor & Publisher syndication).
- Counts: 305 links unchanged; confidence 160/118/16/11 →
  157 primary-verified / 121 secondary / 16 reported-unconfirmed /
  11 stale-flagged, reconciled in database, both pages, README, HANDOFF.

## 2026-12-15 — Grok design/UX assignment

- HANDOFF.md: design/UX review assignment added (hierarchy, scanning, drawers, cohesion, accessibility, trust surface; proposals only). Lobbying/PAC line explored and held by Roland same day. No data change (305 links, 157/121/16/11).

## 2026-12-15 — Grok design/UX review implemented (PR #3 merged)

- PR #3 merged on GitHub (827ca6f); DESIGN-UX-REVIEW.md added locally. Roland approved implementing all proposals.
- Both pages: hero claim → trust line ("157 of 305 links were checked in a filing. The rest say so.") → three name rows → one money line → search; SEC citation/qualifiers moved to money footnote + How we know; second 8 demoted to sentence; sticky text jump row (Power · Money · Creators · Stations · How we know); drawer trails collapsed behind "N more … links" expand rows, no links dropped; phone rows stack full-width; dense filters behind one Filter control; local tiles lead with controller/name; ratings row 44px target; no red type on navy; dense h1 adds "— and who funds".
- No data/claim/count change: 305 links, 157/121/16/11. Exports refreshed; mobile overflow 0 both pages; copy-link retained.

## 2026-12-15 — Hero trust line removed

- Roland directed removing "157 of 305 links were checked in a filing. The rest say so." from both pages; methodology ("How we know") already carries the sourcing picture. Confirmed intact on both pages: 305 links, 157 primary-verified / 121 secondary / 16 reported-unconfirmed / 11 stale-flagged, with badge meanings.
- Hero now claim → three name rows → money line → search on both pages; sticky jump row and copy-link retained. No data/count change (305 links, 157/121/16/11). Exports refreshed; mobile overflow 0 both pages.

## 2026-12-15 — Grok PR #4 closed; fresh page exports synced

- PR #4 ("Phone cover: claim, names, one money line", grok/ux-cover)
  closed unmerged at Roland's direction, with comment: it duplicates the
  design/UX implementation already live on both pages (PR #3 implemented
  in full) and re-adds the hero trust line Roland directed removed.
- Both live artifacts re-exported (who-controls-the-news,
  u-s-political-media-ownership-map) into pages/ and verified against the
  live pages: hero claim → three name rows → one money line → search,
  sticky jump row present, no trust line, "How we know" counts intact
  (305 links, 157 primary-verified / 121 secondary /
  16 reported-unconfirmed / 11 stale-flagged). Fresh exports were
  byte-identical to the exports already in pages/ — no drift found.
- No data/claim/count change. Nothing public; repo private.

## 2026-12-15 — Versant/Roberts corrections

- Roberts → Versant CONTROLS link updated to the 2026 proxy: 377,745
  Class B beneficially owned (of 377,775 outstanding), Versant DEF 14A
  filed Apr 23, 2026, record date Apr 14, 2026; Class A holding <1%
  (was "unquantified/unverified"). MS NOW control_mechanism updated to
  match. Database JSON+CSV and both pages; exports refreshed.
- Hero Roberts row both pages now reads "NBC News · Telemundo
  (Comcast) · MS NOW (Versant)" — the three outlets sit in two
  companies; hero claim unchanged (8 of 25, Murdoch 3 / Roberts 3 /
  Ellison 2).
- Counts unchanged: 305 links, 157 primary-verified / 121 secondary /
  16 reported-unconfirmed / 11 stale-flagged. Mobile overflow 0.

## 2026-12-15 — Controlling-owner standard defined in methodology

- Roland chose amending the methodology wording over relabeling blocs.
  The old sentence ("a plurality (the largest bloc, under 50%) is labeled
  as one") appeared on both pages but only Murdoch's 34.8% News Corp bloc
  carried the "(plurality, not majority)" label; Fox 38.76% and Roberts'
  33 1/3% Comcast/Versant blocs did not.
- "How we know" on both pages (plus companion footer method list and
  dense hero note) now defines the standard: "“Controls” means voting
  control. A controlling owner need not hold a majority: the standard is
  the largest voting bloc, plus blocking or separate approval rights
  where they exist. The voting percentage is stated for each such bloc,
  and a bloc under 50% is never presented as a majority. Among the big
  three, only the Ellison family holds majority voting control; the
  Murdoch and Roberts blocs are each under 50%."
- No bloc relabeled; no data/claim/count change: 305 links, 157
  primary-verified / 121 secondary / 16 reported-unconfirmed /
  11 stale-flagged. Exports refreshed.

## 2026-12-16 — Five aggregator-only shareholdings verified in primary SEC filings

- Roland approved verifying all five reported-unconfirmed HOLDS_SHARES
  links whose figures were aggregator-only. All five read in the primary
  filings on EDGAR and upgraded reported-unconfirmed → primary-verified:
  - Bank of America → USA TODAY Co.: 8,821,725 shares = 6.0%
    beneficially owned (Schedule 13G filed Oct 28, 2026, accession
    0000070858-26-000539; shared voting 8,821,338, shared dispositive
    all, no sole power). 13F aggregator figure 8,449,815 is a narrower
    investment-discretion scope; difference unattributed.
  - Invesco → Thomson Reuters: 10,254,324 shares = 2.37% (Q3 2026
    13F-HR filed Nov 12, 2026, accession 0000914208-26-000462).
  - FMR → Thomson Reuters: 4,304,476 = 0.99% (13F-HR filed Nov 10,
    2026, accession 0000315066-26-002964).
  - Vanguard entities → Thomson Reuters: 5,916,457 across 7 entities
    = 1.36%, largest Vanguard Capital Management 3,718,330 = 0.86%
    (per-entity 13F-HR tables filed Nov 13-16, 2026; aggregate is a
    derived sum; Vanguard Portfolio Management/Advisers/Marketing
    reported none). Resolves the <1% vs aggregate discrepancy.
  - BlackRock → Thomson Reuters: 1,173,102 = 0.27% (13F-HR filed
    Nov 13, 2026, accession 0002012383-26-003985; settles a 205-share
    aggregator discrepancy).
  Thomson Reuters percentages computed on 433,458,865 shares
  outstanding at Oct 31, 2026; 13F figures are quarter-end (Sep 30,
  2026) investment-discretion snapshots, labeled as such.
- USA Today outlet note updated to match (BofA 6.0% verified in 13G).
- Counts: 305 links, 157/121/16/11 → 162 primary-verified /
  121 secondary / 11 reported-unconfirmed / 11 stale-flagged.
  sources.md 343 → 346 grouped URLs (aggregator URLs replaced with
  EDGAR primaries). Database, both pages, exports, README, HANDOFF
  reconciled. Hero claim untouched. Nothing public.
