# U.S. political media ownership map — database

Snapshot: December 2026. Scope approved by Roland Dec 14, 2026: Top 25 U.S. outlets discussing American government/politics by audience (bands A–D, no composite score) + 10-creator appendix measured separately. Built from Phase 1 audience research (research-1a/1b/1c) and Phase 2 ownership tracing (research-2a/2b/2c/2d) in `../../hidden_files/`. No figure, stake, or URL appears here that is not in those research files.

## Files and count checks

| File | Records | Check |
|---|---|---|
| outlets.json / outlets.csv | 25 | Bands A5 + B6 + C4 + D10 = 25 |
| creators.json / creators.csv | 10 | Bands A2 + B6 + C2 = 10 |
| links.json / links.csv | 241 | CONTROLS 56, FUNDS 74, HOLDS_SHARES 58, GOVERNS 31, LICENSES 16, EMPLOYS 6 (sum 241) |
| sources.md | 279 grouped URLs | Every outlet/creator has ≥1 source URL |

Link confidence: primary-verified 106, secondary 105, reported-unconfirmed 17, stale-flagged 13 (sum 241). CSV row counts match JSON (validated programmatically; audience_evidence is flattened to text in CSV, structured in JSON).

## Schema

**outlets**: `id, name, band, type, foreign_origin, ultimate_parent, controller, control_mechanism, audience_evidence[{metric,value,period,source}], notes`. Foreign-origin = BBC News, Reuters, The Guardian (kept on U.S. audience, labelled). Controller is a named person/family/trust where one exists, else an explicit form such as "none — widely held" or "none — member-governed nonprofit".

**creators**: `id, name, band, entity, owner_controller, independence_class (creator-controlled | founder-controlled with outside minority | hybrid), known_backers_deals, disclosure_level, audience_evidence, notes`. Independence: 7 creator-controlled, 3 founder-controlled with outside minority, 0 hybrid (hybrids flagged in notes/entity where applicable).

**links**: `from_entity, to_entity, relationship, stake_or_amount, as_of_date, source_name, source_url, confidence, notes`. Direction: CONTROLS/FUNDS/HOLDS_SHARES/GOVERNS/EMPLOYS run actor → entity; LICENSES runs licensor → licensee (creator entity → platform/distributor; the one outlet LICENSES link is Ofcom → BBC operating licence, which research labels GOVERNS/regulates — noted in the link).

## Method and thresholds

- Audience ranked in bands only. Survey reach (Pew regular use Mar 2025; Reuters Institute weekly reach Jan–Feb 2026, offline/online never added; YouGov May 2026) shown side by side with measured figures (Comscore desktop/mobile uniques, Nielsen, Similarweb visits, subscriptions, cume). Incompatible metrics are never averaged or converted.
- Ownership: legal owner, ultimate parent, controller, major shareholders (5%+ or top three), special control rights (dual-class, trusts, board appointment rights).
- Donors/funders only where disclosed and material: $1M+ latest reported year, 5%+ of revenue, founding backer, or governance/board link. For ordinary for-profit outlets donors are not meaningfully disclosed/applicable; investors/controlling owners are shown instead. Funding alone is not presented as proof of editorial influence; links are labelled controls / funds / merely holds shares.
- Confidence: `primary-verified` = checked in a primary filing/document; `secondary` = reputable secondary rendering/index; `reported-unconfirmed` = reported but not verified against primary; `stale-flagged` = superseded or currency unverified. Nothing research flagged unverified was upgraded.

## Discrepancies found — how resolved (never silently picked)

- **Skydance Gulf holders** (CNN/CBS parent): RESOLVED Dec 14, 2026 against EDGAR primary (424B7 accession 0001104659-26-132329; 10-Q accession 0002041610-26-000067). PIF 833,333,333 Class B = 16.62% of Class B (16.52% of all common); L'Imad SPV 708,333,333 = 14.13% (14.04%); QIA TMT 583,333,333 = 11.64% (11.56%); all non-voting, counts at 2026-11-04. The lower secondary figures (~15.1%/~12.8%/~10.6%) are the same share counts fully diluted incl. ~470.7m warrants issued 2026-10-13 (15.11%/12.84%/10.58%) — a denominator difference, not a conflict. The three duplicate conflicting links were merged into the three primary-verified records (245 → 242 links); audit trail in each record's notes.
- **Disney holders**: proxy vs 13F vs different Vanguard reporting entities — separate dated links, flagged do-not-sum.
- **Newsmax Conyers stake**: Feb 2026 proxy vs Sep 2026 Form 4 sales — Form 4 used as primary, earlier figure noted; further sales unverified.
- **Univision Series C leadership**: 20-F wording ("led by ForgeLight with SoftBank") used over press phrasing; noted.
- **LGC Holdco News Corp stake** 33.2% (Sep 2025) vs 34.8% (Aug 2026): same share count, denominator change — explained, not a conflict. Fox LGC 36.2%→38.76% likewise.
- **Lachlan Murdoch → LGC Holdco** (Dec 14, 2026): two primary-verified CONTROLS links stated the same voting-control fact (Fox FWP and the News Corp Sep 8, 2025 announcement). Merged into one record on the Fox FWP. The announcement URL and the 44% cap agreement PDF stay in the notes. 242 → 241 links; CONTROLS 57 → 56. Net confidence after this merge and the Apollo re-read: 101 primary-verified / 105 secondary / 17 reported-unconfirmed / 18 stale-flagged.
- **Apollo/USA TODAY Co.** 8.3% (Apr 2026 proxy) vs 9.4% (Nov 2026 13G/A): later figure used, superseded noted. On Dec 14, 2026 the edgar.tools index was replaced with the SEC Schedule 13G/A primary document (accession 0001104659-26-127307). 13,945,182 shares = 9.4%, and Apollo Credit Strategies Master Fund Ltd. 11,084,969 = 7.5%, were read in that filing. Confidence raised from secondary to primary-verified.
- **Stale shareholdings refresh** (Dec 15, 2026): 10 stale HOLDS_SHARES checked against latest Schedule 13G/13G/A primaries. Five refreshed to primary-verified: Vanguard Capital Management → NYT 7,722,718 = 4.79% at 2026-06-30 (below 5%; The Vanguard Group 0% after 2026-01-12 disaggregation realignment); T. Rowe Price IM → NYT 7,514,477 = 4.7% at 2026-09-30 (below 5%); The Vanguard Group → USA TODAY Co. and → Nexstar both 0% as reporting person (13G/A filed 2026-03-27, subsidiaries disaggregated each below 5% — old 5.8%/11.0% single-holder figures retired, reporting change not a sale); Naples → Newsmax 19,737,553 Class B = 22.2% confirmed latest 13G (event 2025-03-28; Newsmax proxy printed 18.0% irreconcilable, not used). Five have no newer 13G on file and stay stale-flagged with filing percentages corrected (BlackRock → Comcast 7.4% at 2023-12-31; BlackRock → NYT 8.6% filing % vs proxy 8.8%; BlackRock → USA TODAY Co. 7.2% filing % vs proxy 7.3%; Miller Trust → USA TODAY Co. 5.18% at 2022-12-31; SOF Ltd → News Corp 5.1% filing % vs 5.4% on Aug 2026 denominator). Net: 101/105/17/18 → 106/105/17/13; total unchanged at 241.
- **Gates Foundation → theguardian.org**: $4.3M committed vs $3.6M in theguardian.org database — both kept, flagged.
- **Dan/Farris Wilks → Daily Wire**: joint credit disputed; NewsGuard/company version used (Farris only, $4.7M 2015); Dan Wilks seed role `reported-unconfirmed`, explicitly not an owner.
- **Thomson Reuters Vanguard**: main research "<1% each" vs part-file aggregate >1% — part-file figures coded `reported-unconfirmed` with explanation. All four institutional holders there are 13F-aggregator only.
- **CPB→NPR settlement** >$35M vs ~$36M: rounding difference, noted. **PBS** 151 licensees vs >330 stations: definitions differ. **BBC** World Service £178M vs £221–223M and commercial totals: presentation/elimination differences, noted. **Woodbridge** ~70% vs 70.56%/67.91%: dated separate links.
- **Tucker Carlson ownership**: "solely owned" vs Carlson+Patel — mapped as Carlson+Patel, split undisclosed. **MeidasTouch** outside stake: class kept, minority/majority explicitly not assigned in notes. **Benny Johnson/Cumulus, Megyn Kelly/Red Seat, Theo Von/Shots, Crooked/SiriusXM**: superseded arrangements `stale-flagged`.
- **Audience providers conflict** (e.g. NY Post 84.1M Similarweb vs 40.88M Semrush visits; Daily Wire global visits 7.6M vs 4.23M): one provider series used for comparability, conflict noted in research; several Oct 2026 visit figures are secondary transcriptions of Press Gazette/Similarweb — re-pull originals before publication.

## Limitations / must not be published as verified

- No audience source measures Dec 2026 directly (Pew Mar 2025, Reuters Jan–Feb 2026, YouGov May 2026; measured data Oct–Nov 2026). Survey spines measure general news, not politics news specifically, from pre-selected brand lists — absence ≠ zero (e.g. MeidasTouch/Bulwark absent from spines).
- All 17 `reported-unconfirmed` and 18 `stale-flagged` links, plus secondary-only figures flagged in notes (Versant 13G holders, Ellison/RedBird economic splits, Televisa 20-F renderings, PBS Foundation aggregator extractions, NPR audited statements at media.npr.org whose PDF text was not re-extracted this pass, Bank of America 6.0% USA TODAY Co., Emerson Atlantic price, Highmount/Daily Wire talks, Spotify→Rogan $250M earnout, Tenet→Benny Johnson amount, Joan Kroc 2003 gift as current funding).
- Undisclosed by design: creator cap tables/deal values/investor stakes (modal finding), Daily Wire founder percentages and current majority after 2025–26 Form D sales, AP parent revenue/member count, BBC U.S. revenue and total News budget, PBS NewsHour underwriter amounts, NPR per-sponsor amounts, MacArthur/Google AP Fund for Journalism amounts, WaPo subscriber count (~2.0M unverified), Newsmax Nielsen total-day (127,000 unverified), Telemundo typical-month average (only World Cup-inflated week verified).
- Deliberate omissions: IBT Media→Newsweek (contested claimant), KKR/CPP→Axel Springer (exited Apr 2025), government→Politico subscriptions (customer revenue), Soros→Audacy and other no-exact-URL/no-deal items listed in research-2d.
