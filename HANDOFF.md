# Handoff — U.S. Political Media Ownership Map

Prepared Dec 14, 2026 for external review (Grok Build). Owner: Roland Foster.
Status: **not public yet** — owner wants more sources added and elements
tweaked before any public release. Do not publish or share.
Repo (private): https://github.com/rfoster9171-gif/media-ownership-map

## Purpose / framing (owner's words)

Trace the money and power behind the media in America. Power (who controls)
and Money (who funds) are equal pillars. Copy follows money/power to named
people, families, trusts, funds, and governments — not abstract "ownership
structures."

## What this is

- Top 25 U.S. outlets discussing American government/politics by audience
  (Dec 2026 snapshot, ranked in bands A5/B6/C4/D10, no composite score)
  plus a separate 10-creator/podcast appendix.
- Each outlet/creator traced to owners, controlling shareholders, and
  disclosed material funders/donors ($1M+ / 5% revenue / founding /
  governance link), from primary sources where possible.
- Hero claim: 8 of the top 25 answer to 3 controlling owners
  (Murdoch 3, Roberts 3, Ellison family 2).
- Money hook: ~$25.5B in non-voting Gulf sovereign stakes behind CNN/CBS
  (Saudi PIF $10.0B / 16.62%, Abu Dhabi L'Imad $8.5B / 14.13%,
  Qatar QIA $7.0B / 11.64% of non-voting Class B; verified against the
  primary SEC filing Dec 14, 2026; board/observer rights unverified).

## Repository layout

- `files/database/` — the documented database (source of truth):
  - `outlets.json/.csv` (25), `creators.json/.csv` (10),
    `links.json/.csv` (305 links), `local-chains.json/.csv` (9 chains, Tier 1 + Tier 2), `sources.md` (346 grouped source URLs),
    `allsides-adfontes-ratings.json/.md`, `README.md` (schema + counts).
  - Link types: CONTROLS 69, FUNDS 82, HOLDS_SHARES 70, GOVERNS 62,
    LICENSES 16, EMPLOYS 6.
  - Confidence tiers: 162 primary-verified / 121 secondary /
    11 reported-unconfirmed / 11 stale-flagged (Dec 16, 2026: five
    aggregator-only shareholdings verified in primary SEC filings). Reported-unconfirmed and
    stale links stay badged, never published as verified.
  - These layout counts are current as of the Dec 15, 2026 Local chains
    Tier 2 completion (Cox + Graham + Allen added; 285 → 305 links,
    147/112/16/10 → 160/118/16/11; 9 chains ranked by households
    reached, Alden last; Cox 71/29 split unverified vs FCC 77/23,
    Graham 70% is board-election right not voting power, Allen debt
    pre-Gray-closing), following the same day's Local chains
    Tier 1 completion (Gray + Scripps + Hearst + Alden/MediaNews added to
    the Nexstar/Sinclair sample; 256 → 285 links, 120/111/16/9 →
    147/112/16/10; 6 chains ranked by households reached, Alden last on a
    labeled newspaper metric; Sinclair → Scripps Class A corrected to
    limited-voting; separate section, hero claim untouched), following
    the same day's Local chains sample (Nexstar + Sinclair; 248 → 256
    links, 113/111/16/8 → 120/111/16/9), following
    the same day's missing
    named-humans pass (237 → 248 links, 107/106/16/8 → 113/111/16/8;
    GOVERNS 32 → 43 — Guardian Sunde/Bateson/Viner, Reuters
    Thomson/Hasker/Bascobert, NPR Maher/Lambert, plus AP Veerasingham,
    BBC Brittin, TelevisaUnivision Newman; hero claim unchanged),
    following the same day's Cohen/Chorus
    relabel (237 links, 107/106/16/8; CONTROLS 54, GOVERNS 32 — Cohen
    founder/president program leadership, primary-verified on Chorus's
    own site, legal-control caveat retained), following the same day's
    weak-control-links pass (237 links, 106/107/16/8), following the
    same day's
    stale creator-license refresh (237 links, 106/106/17/8; five of six
    stale licenses to secondary, Theo Von/Shots stays stale-flagged),
    following the same day's Bentkey/Daily Wire duplicate merge
    (241 → 237 links, 106/101/17/13;
    four duplicate pairs merged, secondary sources preserved in notes),
    following the same day's stale-shareholding refresh (106/105/17/13;
    five stale shareholdings refreshed to primary-verified, five
    confirmed no newer 13G on file and left stale-flagged). Audit-fixes branch state (Dec 14, 2026): One duplicate Lachlan Murdoch → LGC Holdco CONTROLS
    link was merged, and the Apollo/USA TODAY Schedule 13G/A was re-read
    in the SEC primary document and moved from secondary to
    primary-verified. The assignment list below still states the counts
    as handed off (242 links, CONTROLS 57, 101/106/17/18). Do not rewrite
    that assignment as if the audit started from 241.
- `files/influence-series/` — 5-image series (solid=controls, dashed=funds,
  dotted=licenses). Some photo/logo licenses unknown — see
  `credits-and-sources.md` before any commercial use.
- `GOAL.md`, `README.md`, `CHANGELOG.md` — brief and history.
- `pages/` — the two web pages built from this database, exported
  Dec 14, 2026 as self-contained HTML: `dense-research-map.html` (the
  research record) and `who-controls-the-news.html` (simple companion).
  These are built exports of the owner's Muse artifacts, not the
  artifacts' editable source; treat them as the rendered truth to audit
  against the database. Database changes must be reflected on both
  pages, and vice versa — page edits land through the owner/Muse, not
  by hand-editing the exports.
  Exception the owner accepted Dec 14, 2026: Gulf HOLDS_SHARES notes,
  as-of dates, and source names on both pages stay shorter than the
  database. Do not copy the longer database notes onto the pages.
- Limitation: this GitHub copy carries text files only. Binary assets
  (influence-series images and other .png/.jpg files) are not in the
  GitHub repo — the push route used cannot carry binaries. They remain
  in the owner's local repo; ask the owner if you need them.

## Ratings layer

AllSides bias + Ad Fontes reliability, sourced directly, never blended
into a composite. AllSides: 22 of 25 labels chart-direct (owner-supplied
chart screenshot Dec 14, 2026); PBS/Telemundo/Univision secondary (not on
chart); Newsmax Lean Right, meter withheld on conflicting secondary
values. Ad Fontes direct for 23/25 outlets, 7/10 creators. Ground News
was removed entirely Dec 14, 2026 — do not reintroduce.

## Conventions (binding)

- Accuracy: every number/date/name/URL re-checked against its source, not
  against earlier text; totals must add up; same fact stated the same way
  everywhere; never claim an inaccessible source was checked; unverified
  stated plainly. Errors corrected visibly in every copy.
- Version control: commit at every delivered milestone and data change;
  commit message + CHANGELOG entry state what changed and why, with
  reconciled counts. Never commit credentials.
- Wording: "controlling owner" (not "controller"); National Calling byline.
- Nothing posts or goes public without the owner's explicit go-ahead.

## Known open items

- Sources pass in progress: Skydance sovereign stakes done (primary-
  verified). Remaining weak links are mostly the money layer
  (shareholdings, funding, licenses); 2 weak control links, neither
  touching the big three.
- Board/observer rights for PIF/L'Imad/QIA unverified.
- Owner wants more sources and element tweaks before going public.
- Local chains Tier 1 + Tier 2 complete Dec 15, 2026 (9 chains). Smaller groups (Morgan Murphy, Lilly) excluded by scale cutoff. Private chains (Hearst/Alden/Cox/Allen) carry more secondary/company-reported badges.

## Owner decisions on the Dec 14 audit

Do not undo these without the owner:

- Plurality copy stays. "Labeled as one" on the companion and "plurality, not majority" in the database can both be true: Murdoch is counted as one controlling owner, and the News Corp bloc is still described as a plurality. No extra hero-card caveats.
- The published claim that 9 outlets have one single-outlet controlling owner is dropped. Do not put that count back. Newsweek is 50/50, Daily Wire percentages are undisclosed, and the Scott Trust has no individual controlling owner.
- Gulf page notes stay shorter than the database, as noted above.
- Do not add a $12.00-per-share citation on the three Gulf HOLDS_SHARES links unless the owner asks. $12.00 is the per-share syndication price behind the ~$25.5B hook (share count × $12), not a $12 transaction. Do not change the dollar figures or the tildes (~$25.5B, ~$10.0B).
- Ground News data files are deleted. Do not reintroduce Ground News as a rating. Historical notes that it was removed stay.

## Assignment for Grok Build (owner-approved Dec 14, 2026)

**Independent audit first. Element tweaks only after the audit.**
The most valuable thing a second agent can do before this goes public is
try to break it; a caught error before publication beats design opinions.

Audit scope:

1. Database integrity: counts reconcile — 242 links (CONTROLS 57,
   FUNDS 74, HOLDS_SHARES 58, GOVERNS 31, LICENSES 16, EMPLOYS 6);
   confidence 101 primary-verified / 106 secondary /
   17 reported-unconfirmed / 18 stale-flagged; 25 outlets (A5/B6/C4/D10),
   10 creators, 270 grouped source URLs. JSON and CSV identical; every
   link sourced; confidence tiers honest (nothing badged weaker than it
   is, nothing claimed stronger than its source).
2. Claims trace: the hero claim (8 of the top 25 answer to 3 controlling
   owners — Murdoch 3, Roberts 3, Ellison family 2) and the money hook
   (~$25.5B non-voting Gulf sovereign stakes: PIF 16.62%, L'Imad 14.13%,
   QIA 11.64% of Class B) must trace to primary-verified records, on both
   pages and in the database, stated identically everywhere.
3. Ratings layer: AllSides/Ad Fontes data matches its sources; gaps
   (PBS/Telemundo/Univision secondary, Newsmax meter withheld) badged,
   never filled in; no composite score anywhere.
4. Publication embarrassments: stale figures, unlabeled denominators,
   unsourced assertions, dead or wrong URLs, copy that overclaims what
   the records support.
5. Page/database drift: every figure on `pages/dense-research-map.html`
   and `pages/who-controls-the-news.html` matches the database exactly.

Report findings as a list with file/record references and severity.
Do not fix data silently — proposed fixes come back as a branch/PR (see
coordination below) with sources cited for every changed figure.

Only after the audit is reported (and any fixes merged) propose element
tweaks: layout, copy, structure. Tweaks are proposals for the owner,
not changes to published claims.

## Coordination (binding)

- Grok works on its own branch. **Never commit to main.**
- Changes return as a pull request or patch. Muse (the owner's agent)
  verifies counts and claims, reconciles database and both pages so
  they never drift, and commits with a CHANGELOG entry.
- The owner approves any change to a published claim (hero, money hook,
  ratings presentation) before it merges.
- Nothing goes public — no sharing, posting, or public link — without
  the owner's explicit word. This repo stays private.

## Round 2 assignment (Dec 15, 2026)

State at handoff: 305 links, confidence 160 primary-verified /
118 secondary / 16 reported-unconfirmed / 11 stale-flagged; 25 outlets +
10 creators + 9 local chains. Round 1 (PR #1) merged Dec 14, 2026.
Since then: stale shareholdings/licenses refreshed, Bentkey duplicates
merged, $12.00 Gulf price primary-cited, Cohen/Chorus relabeled,
"How we know" methodology added, named humans surfaced for all 35
outlets/creators, Local chains section built (Tier 1 + Tier 2),
verbiage/number conventions standardized.

Audit, in order:
1. Local chains records (Nexstar/TEGNA, Sinclair, Gray, Scripps, Hearst,
   Cox, Graham, Allen, Alden): control/voting %, reach basis labels
   (actual vs FCC discount), debt figures, named humans — trace to
   sources; flag any unlabeled denominator or stale station count.
2. Named-human additions (Guardian, Reuters, NPR, AP, BBC, Univision
   leadership): titles current, tiers honest (secondary where syndicated).
3. Counts reconcile everywhere: 305 links, 160/118/16/11, type splits;
   hero claim (8 of 25, 3 controlling owners) and ~$25.5B Gulf hook
   unchanged and primary-backed; page/database drift check on both
   exports in pages/.
4. Convention consistency: tile/drawer wording and number formats follow
   the Dec 15 standard ("<stations> stations, <markets> markets, <X>% of
   TV households"; FCC figure drawer-only, labeled).
5. Publication embarrassments: overclaims, stale figures, dead URLs.

Same coordination rules below: branch only, PR back, owner approves
claim changes, nothing public.

Round 2 outcome (Dec 15, 2026): PR #2 merged (AUDIT-ROUND2.md); all six
fixes applied with owner approval — USA Today note corrected (Two Seas
9.7% largest disclosed holder), The Hill Vanguard sentence unified,
Sinclair tile date split shown, dense-map FCC figures drawer-only,
Nexstar BlackRock 10.5% dated Mar 31, 2025 13G, three Hearst links
downgraded to secondary. Split then: 305 links, 157 primary-verified /
121 secondary / 16 reported-unconfirmed / 11 stale-flagged (superseded
Dec 16, 2026 — see layout counts above).

## Design/UX review assignment (Dec 15, 2026)

State at handoff: 305 links, 157 primary-verified / 121 secondary /
16 reported-unconfirmed / 11 stale-flagged; 25 outlets + 10 creators +
9 local chains. Data audited twice (PR #1, PR #2 merged). This round is
design and UX only — no data changes, no claim changes.

Review both pages (pages/who-controls-the-news.html companion,
pages/dense-research-map.html dense map) as a first-time visitor on a
phone would meet them:
1. Hierarchy: does the hero claim (8 of 25, 3 controlling owners) land
   in seconds? Is the money hook findable? What competes with them?
2. Scanning: tile grid readability, section order (outlets, creators,
   local chains, methodology), whether a visitor can compare two
   outlets quickly.
3. Drawers: readability at phone width, Power/Money structure, badge
   legibility, source links, length — where does attention die?
4. Cohesion: visual elements must stay cohesive and never crowd the
   field (owner's standing constraint). Flag anything that complicates;
   proposals should simplify or clarify, not decorate.
5. Accessibility: contrast, tap targets, text sizes, reduced motion.
6. Trust surface: methodology section placement and clarity; whether
   badges read as honesty or clutter to a newcomer.

Deliverable: DESIGN-UX-REVIEW.md on your branch, findings ranked by
impact with concrete proposals (what changes, where, why). Mockups or
screenshots welcome. Do not edit the pages themselves — proposals come
back for the owner to approve; Muse implements approved changes and
reconciles. Same coordination rules: branch only, PR back, nothing
public.
