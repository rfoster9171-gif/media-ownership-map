# Design / UX review — Dec 15, 2026

Phone pass of both exports, as a first visit. Viewport 393×852 (dark, and the same layout in light). No page edits. No data or claim changes. Screenshots are in `reviews/ux/`.

The visual system should stay. Navy, gold rule, red accent, Atkinson Hyperlegible at 17px, Libre Franklin for the claims. Hero text contrast passes (gold and the pale blue lede are about 11:1 or better on navy; dark-mode muted text is about 8:1). Badges pass. Reduced motion is already honored. Close, copy-link, and the search button are 44px or larger. Do not add a color, a typeface, an illustration, or a new component style. The crowding is sequence and volume, not decoration.

Measured on the phone, top of page = 0:

| | Companion | Dense map |
|---|---|---|
| Page height | ~20,000px (~23 screens) | ~83,000px (~98 screens) |
| “8 of 25 / 3 owners” | On screen 1 | On screen 1 |
| ~$25.5B sentence | On screen 1, then a filing citation | On screen 1, inside the same sentence |
| The three names | Screen 2 (panel starts ~1,016px) | Screen 2 (panel starts ~1,573px) |
| Search | Just under the fold | ~10 screens down, inside the map filters |
| Money section | ~9 screens down | ~34 screens down |
| How we know | ~19 screens down | ~87 screens down |

## 1. High — the names lose to the citation

The claim “8 of the top 25 answer to 3 controlling owners” does land on screen 1 of both pages. The three names do not. On the companion, a 246px money paragraph (the $12.00 SEC sentence included) and the bands/plurality qualifier sit between the claim and Murdoch / Roberts / Ellison. On the dense map, three methodology paragraphs do the same job. See `reviews/ux/companion-phone-hero.png` and `reviews/ux/dense-phone-hero.png`.

**Proposal, companion hero.** Keep the byline, the one-line framing, the question, and the one-sentence claim. Under that, the three name rows that already exist in the Power panel (3 Murdoch, 3 Roberts, 2 Ellison). Then one money line: “~$25.5B, non-voting, behind CNN and CBS.” Move the SEC citation and the bands/plurality qualifier to the footnote under the money panel and to How we know, where that text already lives. Search can sit under the names; it does not need to sit above them.

**Proposal, dense hero.** Same first screen. The h1 currently drops “who funds”; the answer line already carries both pillars, so the h1 can match the companion (“who controls — and who funds”) without adding a paragraph. Move the three qualifier paragraphs into the existing “Power and money, traced separately” section. Do not delete the facts.

## 2. High — two different 8s, same size

The stat strip under the companion hero is 25 / **8** / **8**. The middle 8 is the hero claim (red). The bottom 8 is “no single controlling owner,” and on a phone it spans the full width under the other two, so it reads as the conclusion. Same numeral, same display size, different fact.

**Proposal.** Keep both numbers. Set the hero 8 as the only giant figure. Set the other as a sentence under it: “8 more have no single controlling owner.” Do not invent a third headline number.

## 3. High — nothing on screen 1 jumps, so Money and How we know are theoretical

The companion already has “Power” and “Follow the money” chips, but they sit in the hero legend, below the fold. The money section is nine screens down. How we know is nineteen. On the dense map those distances are 34 and 87 screens. A newcomer meets badges inside a drawer long before anyone explains them.

**Proposal.** One sticky text row, after the hero, same on both pages: Power · Money · Creators · Stations · How we know. Existing section anchors. No new chrome. Leave the full How we know essay where it is (it should not lead). Add one line under the claim, linking to it: “157 of 305 links were checked in a filing. The rest say so.” That is the current split. It makes the badges read as honesty instead of clutter, because the legend exists before the first drawer.

## 4. Medium — the drawer dies in the link pile

Fox News’s sheet is the right shape: short answer, then Power, then Money (`reviews/ux/companion-phone-drawer.png`). Then nine expanded “controls” cards of the Murdoch chain. The sheet’s body is about nine screens tall (about 5,900px of scrolling inside a 640px panel). The badges and source links are clear once you reach them. Attention dies around the third holdco.

**Proposal.** Leave the short answer expanded. Inside each trail, show the first link and a row: “8 more control links.” Same for funds and shareholdings. Do not drop links. Do not restyle the cards.

## 5. Medium — phone rows are too narrow to compare two outlets

Below 480px the companion “outside the big three” row is three columns: name, a 26px arrow, outlet. “Mathias Döpfner” wraps to a fragment. There is no way to hold two outlets open. Search is the compare tool, and it is under the fold.

**Proposal.** Under 480px, stack that row: owner, then the arrow, then the outlet, full width. Do not add a compare mode. On the dense map, the same job is the filter bar: six selects (band, type, relationship, confidence, sort, then ratings) before the first outlet (`reviews/ux/dense-phone-filters.png`). On a phone, keep search visible and put the other selects behind one “Filter” control that opens the existing fields. The outlet cards themselves are readable. Don’t redesign them.

## 6. Medium — local-chain tiles lead with a station count, not a person

The section is in the right place (after creators, before How we know) and the FCC figure stays off the tile. The tile’s loud line is “265 stations, 132 markets, ~80% of TV households.” The person is the quiet line (“run by Perry A. Sook”).

**Proposal.** Swap those two lines. Controller and name first, scale second. Same tile, no new badge.

## 7. Low — leave these alone

- Light-mode red `#b3232a` on navy `#0a1f44` is about 2.5:1. The hero and money kickers are already overridden to gold, and those pass. Do not set red type on a navy band. Red as the small rule and as the “Right” ratings pill (on white, about 6.6:1) is fine. Ratings stay off until asked.
- The ratings checkbox square is 22×22. The row around it should be the tap target (44px), not the square.
- Playfair is a third family, used on some outlet names. Not worth a change unless a later edit is already touching those names. Don’t add another.
- The dense money panel shortens 16.62 / 14.13 / 11.64 to 16.6 / 14.1 / 11.6. That is a precision choice, not a layout one. Leave it unless the owner wants the face to match the database. Do not change the dollars or the tildes.
- Companion document is about 3px wider than the screen. No element is actually sticking out. Ignore.

## What not to do

Do not restyle the tiles, the drawer, or the badges. Do not move How we know above the outlets. Do not add illustrations, gradients, or a second accent. Do not change the hero claim, the Gulf figures, the ratings, or any count. Muse implements only what the owner marks. This branch does not edit `pages/`.
