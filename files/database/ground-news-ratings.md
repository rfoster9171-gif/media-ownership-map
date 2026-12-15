# Ground News bias & factuality ratings — Top 25 outlets + creators

Accessed 2026-12-14. Methodology: bias = average of AllSides, Ad Fontes Media, and Media Bias/Fact Check; factuality = average of Ad Fontes Media and Media Bias/Fact Check; publication-level ratings. Source: https://ground.news/rating-system

Null = not stated on an accessible Ground News profile/search text (factuality detail is Premium-paywalled on profile pages; values below are only those Ground News states in page/search text). Unverified profiles are flagged — do not publish those ratings as verified.

| Outlet | Ground News profile | Bias | Factuality | Verified profile |
|---|---|---|---|---|
| Fox News | Fox News | Right | Mixed | yes |
| ABC News | Abc News | Lean Left | Very High | yes |
| NBC News | NBC News | Lean Left | Very High | yes |
| CNN | CNN | Lean Left | High | yes |
| CBS News | CBS News | Center | High | yes |
| MS NOW | MS NOW | Left | Mixed | yes |
| Associated Press | Associated Press News | Lean Left | Very High | yes |
| PBS | PBS NewsHour | Lean Left | Very High | yes |
| BBC News | BBC News | Center | Very High | yes |
| NPR | Npr | Lean Left | Very High | yes |
| The New York Times | — | null | null | NO |
| USA Today | USA Today | Lean Left | null | yes |
| The Wall Street Journal | Wall Street Journal | Center | Very High | yes |
| The Washington Post | The Washington Post | Lean Left | High | yes |
| New York Post | New York Post | Lean Right | Mixed | yes |
| Politico | Politico | Lean Left | High | yes |
| Newsmax | Newsmax | Right | Mixed | yes |
| Reuters | Reuters | Center | Very High | yes |
| The Guardian | The Guardian | Lean Left | null | NO |
| Newsweek | Newsweek | Center | High | yes |
| Telemundo | Telemundo | Lean Left | null | yes |
| Univision | Univision | Center | null | yes |
| The Daily Wire | The Daily Wire | Right | Mixed | yes |
| The Hill | The Hill | Center | High | yes |
| The Atlantic | The Atlantic | Lean Left | null | NO |

## Creators

Only 1 of 10 creators has a Ground News source rating profile: MeidasTouch News — Left bias, Mixed factuality (https://ground.news/interest/meidasnewscom). The other nine have topic pages and/or podcast bias labels in mentions, but no Bias & Factuality Rating profile; recorded profile_exists=false in the JSON.

## Notes / mismatches

- **Fox News**: Profile page states: 'We rank Fox News as Mixed factuality.'
- **ABC News**: Profile name is rendered 'Abc News' by Ground News. Factuality from search text for this profile: 'We've assigned a rating of Very High factuality to Abc News'; opened page text showed bias breakdown but not the factuality intro sentence.
- **NBC News**: Distinct from separate 'NBC' profile (ground.news/interest/nbc), which was not used.
- **CBS News**: Profile URL uses a UUID slug rather than cbs-news.
- **MS NOW**: Ground News has updated the profile name to MS NOW, but the URL slug remains msnbc (former name MSNBC) and the listed website is still msnbc.com. Page states: 'We rank MS NOW as Mixed factuality.'
- **Associated Press**: Profiled as 'Associated Press News' (website apnews.com), not 'Associated Press' or 'AP'. Distinct from Australian Associated Press profile, which was not used.
- **PBS**: No plain 'PBS' Ground News profile found in searches (site:ground.news 'PBS Bias & Factuality Rating'; site:ground.news/interest PBS 'Average Bias Rating'; site:ground.news/interest/pbs 'PBS'). Closest/only national PBS profile is 'PBS NewsHour' (website pbs.org); ratings recorded are for PBS NewsHour specifically, not a general PBS profile — parent should decide whether to map to PBS or treat as null. Factuality from search text: 'We rank PBS NewsHour as Very High factuality'; opened page text showed bias breakdown but not the factuality intro sentence. Local profiles (Lakeland PBS, Arizona PBS) were not used.
- **BBC News**: Profile is 'BBC News' (website bbc.co.uk). Factuality from search text for this profile: 'BBC News's aggregated factuality score is Very High'; opened page text showed bias breakdown but not the factuality intro sentence.
- **NPR**: Profile page states: 'We've assigned a media bias rating of Lean Left to Npr' and 'We rank Npr as Very High factuality.' Profile name is rendered 'Npr' on Ground News.
- **The New York Times**: No Ground News profile/rating text found. Searched: site:ground.news "New York Times Bias & Factuality Rating"; "ground.news/interest" "New York Times"; site:ground.news "New York Times Opinion" Bias Factuality; "New York Times" "Average Bias Rating" ground.news; "The New York Times Bias & Factuality Rating" Ground; "New York Times's media bias is" Ground News; "assigned a media bias rating" "New York Times" ground.news; site:ground.news/interest nytimes Bias; "News from The New York Times" ground.news Lean Left; "Information about The New York Times" "Media Bias Ratings". None returned a Ground News NYT profile page with a rating. Direct browser.open of https://ground.news/interest/new-york-times returned no readable text. No separate NYT news vs opinion Ground News profiles were found in these searches. Ratings not borrowed from AllSides/Ad Fontes/MBFC or other sites.
- **USA Today**: Profile page states average bias Lean Left; per-rater breakdown shown in Ground News search-result text for this profile (opened page extract omitted the per-rater line). Neither opened page nor search text stated a factuality rating (factuality section is paywalled: 'Reveal Factuality Ratings by upgrading to a Premium account'), so factuality left null rather than inferred.
- **The Wall Street Journal**: Used the main 'Wall Street Journal' profile. Profile states bias Center and 'Wall Street Journal's factuality rating is Very High.' Search site:ground.news "Wall Street Journal Opinion" Bias returned only this same main profile; no separate WSJ opinion profile was found in that search.
- **The Washington Post**: Profile slug is the-washington-post (not washington-post). Page states bias Lean Left and 'we've assigned a High factuality rating.'
- **New York Post**: Opened slug profile shows average Lean Right and per-rater breakdown; Ground News search-result text for New York Post (also appearing under a UUID interest URL with identical ratings) states 'We rank New York Post as Mixed factuality.'
- **Politico**: Profile states bias Lean Left (all three raters leanLeft) and 'Politico's factuality rating is High.' Same profile also appears under a UUID interest URL in search results; slug URL opened and recorded.
- **Newsmax**: Opened slug profile shows average Right and per-rater breakdown; Ground News search-result text for Newsmax (also appearing under a UUID interest URL with identical ratings) states 'We rank Newsmax as Mixed factuality.'
- **Reuters**: Profile opened; page states Center bias and Very High factuality. Per-rater breakdown (all Center) from Ground News search-result text for the same profile; the opened page text omitted the breakdown lines. A duplicate UUID profile URL for Reuters also appears in search results with the same ratings.
- **The Guardian**: UNVERIFIED PROFILE: search for site:ground.news "The Guardian Bias & Factuality Rating" returned no Guardian profile (only Guardian Liberty Voice, UCSD Guardian, The Guardian Nigeria, etc.), and opening https://ground.news/interest/the-guardian timed out and was not retried. Bias Lean Left is taken only from Ground News article-page source tags in search results ("The Guardian / Lean Left", London, United Kingdom), not from an opened profile; no per-rater breakdown or factuality statement was found, so factuality=null. This is The Guardian, not a separate Guardian US profile (no Guardian US profile found in search). Parent should re-verify the profile directly before publishing.
- **Newsweek**: Profile opened; average Center with breakdown shown on page. Factuality High from Ground News search-result text for this profile ("we've assigned a High factuality rating" to Newsweek); the opened page itself paywalls the factuality section. A duplicate UUID profile URL also appears with identical ratings.
- **Telemundo**: Profile opened; average Lean Left, only AllSides and Ad Fontes shown (no Media Bias/Fact Check line). No factuality statement found on the opened page or in search text, so factuality=null (section is paywalled). Local Telemundo station profiles are separate and mostly unrated; not used.
- **Univision**: Profile opened (search did not surface it; opened via the slug URL). Average Center based solely on Ad Fontes Media Center; no AllSides or Media Bias/Fact Check line shown. No factuality statement found, so factuality=null. CAUTION: profile lists website tudn.com, and a Ground News article-page source tag in search results labels Univision Lean Left, which conflicts with this profile's Center average — possible duplicate Univision interest; parent should verify which profile Ground News applies to Univision news coverage before publishing.
- **The Daily Wire**: Profile name is exactly "The Daily Wire" (Nashville, dailywire.com); profile URL is a UUID slug, not the-daily-wire. Profile opened; average Right, all three raters Right. Factuality Mixed from Ground News search-result text for this profile ("aggregated factuality score is Mixed"); opened page paywalls the factuality section.
- **The Hill**: Profile opened; page states Center bias (all three raters Center) and "We rank The Hill as High factuality." A duplicate UUID profile URL also appears in search results with identical ratings.
- **The Atlantic**: UNVERIFIED PROFILE: search for site:ground.news "The Atlantic Bias & Factuality Rating" returned no Atlantic profile (only Atlas News / Atlantic Council), and opening https://ground.news/interest/the-atlantic timed out and was not retried. Bias Lean Left is taken only from a Ground News article-page source tag in search results ("The Atlantic / Lean Left", Washington, United States), not from an opened profile; no per-rater breakdown or factuality statement was found, so factuality=null. Atlantic Council (Lean Right/High) is a different outlet and was not used. Parent should re-verify the profile directly before publishing.
