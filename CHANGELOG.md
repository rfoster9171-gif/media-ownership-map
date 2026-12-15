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
